#!/usr/bin/env python3
"""Verify bounded common harmonic-pole relations at Sondow half-prime centers."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys

MODE = "sondow_prime_tower_common_pole"
MAX_RESOURCE_LIMIT = 20_000
MAX_TOTAL_CENTERS = 100_000


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor <= isqrt(value):
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    if not value:
        raise ValueError("valuation is undefined at zero")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def parse_fraction(raw: object, label: str) -> Fraction:
    if type(raw) not in (str, int):
        raise ValueError(f"{label} must be an exact rational literal")
    try:
        return Fraction(str(raw))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} must be an exact rational literal") from error


def parse(raw: object):
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required = {"mode", "p", "h", "shifts", "resource_limit"}
    allowed = required | {"verify_complete_prefixes", "coefficients", "expected"}
    if not required <= raw.keys() <= allowed or raw.get("mode") != MODE:
        raise ValueError(f"input requires mode={MODE}, p, h, shifts, and resource_limit")
    p, h, resource_limit = raw["p"], raw["h"], raw["resource_limit"]
    if any(type(value) is not int for value in (p, h, resource_limit)):
        raise ValueError("p, h, and resource_limit must be integers")
    if not 1 <= resource_limit <= MAX_RESOURCE_LIMIT:
        raise ValueError(f"resource_limit must lie in [1,{MAX_RESOURCE_LIMIT}]")
    if h < 1:
        raise ValueError("h must be positive")
    maximum_modulus = 2 * resource_limit - 1
    if p > maximum_modulus or h >= maximum_modulus.bit_length():
        raise ValueError("prime or height exceeds the resource_limit")
    if p < 3 or not is_prime(p):
        raise ValueError("p must be an odd prime")
    shifts = raw["shifts"]
    if not isinstance(shifts, list) or not shifts:
        raise ValueError("shifts must be a nonempty list")
    if any(type(s) is not int or s < 1 for s in shifts) or len(set(shifts)) != len(shifts):
        raise ValueError("shifts must be distinct positive integers")
    if any(2 * s - 1 >= p for s in shifts):
        raise ValueError("each shift s must satisfy 2*s-1 < p")
    base_center = (p**h - 1) // 2
    if base_center + max(shifts) > resource_limit:
        raise ValueError("resource_limit is below the largest requested center")
    if len(shifts) * base_center + sum(shifts) > MAX_TOTAL_CENTERS:
        raise ValueError("the combined center budget is exhausted")
    profile = raw.get("verify_complete_prefixes", True)
    if type(profile) is not bool:
        raise ValueError("verify_complete_prefixes must be Boolean")
    raw_coefficients = raw.get("coefficients")
    coefficients = None
    if raw_coefficients is not None:
        if not isinstance(raw_coefficients, dict) or not raw_coefficients:
            raise ValueError("coefficients must be a nonempty object when supplied")
        if set(raw_coefficients) != {str(s) for s in shifts}:
            raise ValueError("coefficients must be keyed by exactly the requested shifts")
        coefficients = {s: parse_fraction(raw_coefficients[str(s)], f"coefficients[{s}]") for s in shifts}
        if any(
            c.numerator and valuation(c.numerator, p) < valuation(c.denominator, p)
            for c in coefficients.values()
        ):
            raise ValueError("every supplied coefficient must be p-integral")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return p, h, sorted(shifts), resource_limit, profile, coefficients, expected


def binomial_squares_mod(n: int, prime: int, modulus: int) -> list[int]:
    unit, p_order = 1, 0
    max_order = valuation(modulus, prime)
    result = [1]
    for index in range(1, n + 1):
        numerator, denominator = n - index + 1, index
        a, b = valuation(numerator, prime), valuation(denominator, prime)
        unit = unit * (numerator // prime**a) % modulus
        unit = unit * pow(denominator // prime**b, -1, modulus) % modulus
        p_order += a - b
        if p_order < 0:
            raise ArithmeticError("binomial recurrence produced a negative p-adic order")
        result.append(
            unit * unit * prime**(2 * p_order) % modulus
            if 2 * p_order < max_order
            else 0
        )
    return result


def harmonic_scaled_mod(maximum: int, prime: int, height: int, modulus: int) -> list[int]:
    values = [0]
    for index in range(1, maximum + 1):
        power = valuation(index, prime)
        if power > height:
            raise ArithmeticError("harmonic index has p-adic order above height")
        unit = index // prime**power
        values.append((values[-1] + prime**(height - power) * pow(unit, -1, modulus)) % modulus)
    return values


def u_constant(shift: int) -> Fraction:
    radius = 2 * shift - 1
    half = Fraction(radius, 2)
    coefficient = Fraction(1)
    total = coefficient * coefficient
    for index in range(1, radius + 1):
        coefficient *= (half - index + 1) / index
        total += coefficient * coefficient
    return total


def universal_kernel(prime: int, height: int, modulus: int) -> int:
    n = (prime**height - 1) // 2
    weights = binomial_squares_mod(n, prime, modulus)
    total = 1
    for layer in range(1, height):
        period, step = prime**layer, prime**(height - layer)
        layer_sum = sum(
            weights[b * step] * pow(period - b, -1, modulus)
            for b in range(1, period // 2 + 1)
            if b % prime
        )
        total = (total + period * layer_sum) % modulus
    if total % prime == 0:
        raise ArithmeticError("computed common kernel is not a p-adic unit")
    return total


def direct_residue(shift: int, prime: int, height: int, modulus: int) -> tuple[int, int]:
    center = (prime**height + 2 * shift - 1) // 2
    weights = binomial_squares_mod(center, prime, modulus)
    harmonics = harmonic_scaled_mod(2 * center, prime, height, modulus)
    return center, sum(weight * harmonics[2 * center - i] for i, weight in enumerate(weights)) % modulus


def prefix_profile(center: int, prime: int, height: int, modulus: int) -> int:
    prefix = [0]
    for weight in binomial_squares_mod(center, prime, modulus):
        prefix.append((prefix[-1] + weight) % modulus)
    checks = 0
    for depth in range(1, height + 1):
        step, divisor = prime**depth, prime**min(height, 2 * depth)
        for endpoint in range(step, center + 1, step):
            if prefix[endpoint] % divisor:
                raise ArithmeticError("a complete binomial-square prefix missed its p-adic divisibility")
            checks += 1
    return checks


def mod_fraction(value: Fraction, modulus: int) -> int:
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def certificate(raw: object) -> dict[str, object]:
    p, h, shifts, resource_limit, profile, coefficients, expected = parse(raw)
    modulus = p**h
    kernel = universal_kernel(p, h, modulus)
    entries, residues = [], {}
    profile_checks = 0
    for shift in shifts:
        center, actual = direct_residue(shift, p, h, modulus)
        u_value = u_constant(shift)
        predicted = mod_fraction(u_value, modulus) * kernel % modulus
        if actual != predicted:
            raise ArithmeticError("direct harmonic residue disagrees with the common-pole formula")
        if profile:
            profile_checks += prefix_profile(center, p, h, modulus)
        residues[shift] = actual
        entries.append({
            "shift": shift,
            "center": center,
            "U_s": str(u_value),
            "p_to_h_A_residue": actual,
            "common_kernel_times_U_s": predicted,
        })
    if coefficients is None:
        relation = {"status": "not_requested", "all_height_integrality_certified": False}
    else:
        exact_sum = sum((coefficients[s] * u_constant(s) for s in shifts), Fraction())
        finite_residue = sum(mod_fraction(coefficients[s], modulus) * residues[s] for s in shifts) % modulus
        relation = {
            "status": "common_pole_cancelled" if exact_sum == 0 else "common_pole_not_cancelled",
            "all_height_integrality_certified": exact_sum == 0,
            "exact_sum_coefficient_times_U_s": str(exact_sum),
            "p_to_h_weighted_A_residue": finite_residue,
            "coefficients": {str(s): str(coefficients[s]) for s in shifts},
        }
        if exact_sum != 0:
            relation["reason"] = "The supplied fixed weights do not cancel the common harmonic-pole coefficient."
        if exact_sum == 0 and finite_residue:
            raise ArithmeticError("a zero exact common-pole relation had nonzero finite residue")
    result = {
        "status": "finite_common_harmonic_pole_certified",
        "prime": p,
        "height": h,
        "modulus": modulus,
        "resource_limit": resource_limit,
        "largest_center": max(entry["center"] for entry in entries),
        "common_kernel_K_p_h": kernel,
        "kernel_is_p_adic_unit": True,
        "shifts": entries,
        "complete_prefix_checks": profile_checks,
        "relation": relation,
        "scope": (
            "Exact bounded p-adic certificate for supplied prime-power centers and fixed shifts. "
            "It does not control the Sondow logarithm, real remainder, or an infinite nonzero subsequence."
        ),
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if key not in result or result[key] != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
