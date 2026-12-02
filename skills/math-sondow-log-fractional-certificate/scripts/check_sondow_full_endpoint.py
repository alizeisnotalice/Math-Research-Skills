#!/usr/bin/env python3
"""Certify compressed full-endpoint Sondow residues at odd prime powers.

The checker works only at the endpoint p**k-1.  It is deliberately separate
from the Andersen half-prefix checker, whose endpoint is (p**h-1)/2.
"""
from __future__ import annotations

import argparse
import json
from math import isqrt
from pathlib import Path
import sys


MODE = "sondow_full_endpoint_compression"
ENDPOINT = "p^k-1"
MAX_RESOURCE_LIMIT = 1_000_000
MAX_DIGITS = 64
MAX_MODULUS_BITS = 4096


def is_prime(value: int) -> bool:
    """Deterministic trial division, called only after resource guards."""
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


def capped_power(base: int, exponent: int, cap: int, label: str) -> int:
    """Compute base**exponent only while the result remains within cap."""
    value = 1
    for _ in range(exponent):
        if value > cap // base:
            raise ValueError(f"{label} exceeds the resource_limit")
        value *= base
    return value


def strip_prime(value: int, prime: int) -> tuple[int, int]:
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return value, order


def binomial_step(
    unit: int, order: int, numerator: int, denominator: int, prime: int, modulus: int
) -> tuple[int, int]:
    numerator_unit, numerator_order = strip_prime(numerator, prime)
    denominator_unit, denominator_order = strip_prime(denominator, prime)
    return (
        unit * numerator_unit * pow(denominator_unit, -1, modulus) % modulus,
        order + numerator_order - denominator_order,
    )


def harmonic_unit(prime: int) -> int:
    """Return the canonical residue H_(p-1)/p**2 modulo p**2."""
    modulus = prime**4
    harmonic = sum(pow(j, -1, modulus) for j in range(1, prime)) % modulus
    if harmonic % (prime * prime):
        raise ArithmeticError("H_(p-1) was unexpectedly not divisible by p**2")
    return harmonic // (prime * prime)


def full_cubic(prime: int, height: int, digits: int) -> int:
    """Return D_h=p**h G_(p**h-1) modulo p**digits from the full cubic sum."""
    if height == 0:
        return 1
    power = prime**height
    modulus = prime**digits
    work_modulus = power * modulus
    central_unit = 1
    central_order = 0
    prefix = 0
    for index in range(power):
        term = pow(central_unit, 3, work_modulus) * pow(prime, 3 * central_order, work_modulus)
        prefix = (prefix + (21 * index + 8) * term) % work_modulus
        central_unit, central_order = binomial_step(
            central_unit, central_order, 4 * index + 2, index + 1, prime, work_modulus
        )
        if central_order < 0:
            raise ArithmeticError("central-binomial recurrence produced a negative p-adic order")
    if central_order != 0 or prefix % power:
        raise ArithmeticError("the full cubic endpoint did not have the expected p-adic normalization")
    return (prefix // power) * pow(2 * central_unit * central_unit, -1, modulus) % modulus


def weights_mod(index: int, prime: int, digits: int) -> list[int]:
    modulus = prime**digits
    unit = 1
    order = 0
    weights = [1]
    for offset in range(1, index + 1):
        numerator, numerator_order = strip_prime(index - offset + 1, prime)
        denominator, denominator_order = strip_prime(offset, prime)
        unit = unit * numerator * pow(denominator, -1, modulus) % modulus
        order += numerator_order - denominator_order
        if order < 0:
            raise ArithmeticError("binomial weight recurrence produced a negative p-adic order")
        weights.append(unit * unit * pow(prime, 2 * order, modulus) % modulus if 2 * order < digits else 0)
    return weights


def direct_scaled_harmonic_center(prime: int, digits: int) -> int:
    """Independently sum p**k A_(p**k-1) in its p-adic residue ring."""
    power = prime**digits
    modulus = power
    harmonics = [0]
    for value in range(1, 2 * power):
        unit, order = strip_prime(value, prime)
        if order > digits:
            raise ArithmeticError("unexpected p-adic order in the harmonic summand")
        harmonics.append((harmonics[-1] + pow(prime, digits - order, modulus) * pow(unit, -1, modulus)) % modulus)
    weights = weights_mod(power - 1, prime, digits)
    return sum(weight * harmonics[power - 1 + offset] for offset, weight in enumerate(weights)) % modulus


def parse(raw: object) -> tuple[int, int, int, int, bool, bool, dict[str, object]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required = {"mode", "endpoint", "p", "k", "resource_limit"}
    allowed = required | {"verify_next_depth", "direct_harmonic_check", "expected"}
    if not required <= raw.keys() <= allowed or raw.get("mode") != MODE:
        raise ValueError(f"input requires mode={MODE}, endpoint, p, k, and resource_limit")
    if raw.get("endpoint") != ENDPOINT:
        raise ValueError("this checker accepts only the full endpoint p^k-1, not a half-prefix or another cutoff")
    prime, digits, resource_limit = raw["p"], raw["k"], raw["resource_limit"]
    if any(type(value) is not int for value in (prime, digits, resource_limit)):
        raise ValueError("p, k, and resource_limit must be integers")
    if not 1 <= resource_limit <= MAX_RESOURCE_LIMIT:
        raise ValueError(f"resource_limit must lie in [1,{MAX_RESOURCE_LIMIT}]")
    if not 1 <= digits <= MAX_DIGITS:
        raise ValueError(f"k must lie in [1,{MAX_DIGITS}]")
    verify_next_depth = raw.get("verify_next_depth", False)
    direct_harmonic_check = raw.get("direct_harmonic_check", False)
    if type(verify_next_depth) is not bool or type(direct_harmonic_check) is not bool:
        raise ValueError("verify_next_depth and direct_harmonic_check must be booleans")

    # Cheap bounds occur before primality testing and before any p-adic exponentiation.
    if prime < 7 or prime % 2 == 0:
        raise ValueError("p must be an odd prime at least 7")
    if prime > resource_limit:
        raise ValueError("p exceeds the resource_limit")
    if digits * prime.bit_length() > MAX_MODULUS_BITS:
        raise ValueError("p**k exceeds the modulus bit budget")
    depth = max(0, (digits - 3) // 3)
    source_terms = capped_power(prime, depth, resource_limit, "compressed full-sum length")
    if verify_next_depth:
        capped_power(prime, depth + 1, resource_limit, "next-depth crosscheck length")
    if direct_harmonic_check:
        capped_power(prime, digits, resource_limit // 2, "direct harmonic-check length")
    if not is_prime(prime):
        raise ValueError("p must be prime")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return prime, digits, resource_limit, source_terms, verify_next_depth, direct_harmonic_check, expected


def certificate(raw: object) -> dict[str, object]:
    prime, digits, resource_limit, source_terms, verify_next_depth, direct_harmonic_check, expected = parse(raw)
    depth = max(0, (digits - 3) // 3)
    modulus = prime**digits
    base_residue = full_cubic(prime, depth, digits)
    correction = (-10 * harmonic_unit(prime) * prime ** (3 * (depth + 1))) % modulus
    endpoint_residue = (base_residue + correction) % modulus
    scaled_center = (-endpoint_residue) % modulus
    result: dict[str, object] = {
        "status": "finite_full_endpoint_compression_certified",
        "prime": prime,
        "digits_k": digits,
        "endpoint": ENDPOINT,
        "modulus_p_to_k": modulus,
        "resource_limit": resource_limit,
        "compression_depth": depth,
        "source_terms": source_terms,
        "harmonic_unit_H_p_minus_1_over_p_squared_mod_p_squared": harmonic_unit(prime),
        "D_depth_from_full_cubic_mod_p_to_k": base_residue,
        "cubic_depth_correction_mod_p_to_k": correction,
        "D_limit_mod_p_to_k": endpoint_residue,
        "scaled_harmonic_center_p_to_k_A_p_to_k_minus_1_mod_p_to_k": scaled_center,
        "crosscheck": {"requested": verify_next_depth, "passed": False, "terms": None},
        "direct_harmonic_check": {"requested": direct_harmonic_check, "passed": False, "value": None},
        "scope": (
            "Exact finite full-endpoint congruence for p^k A_(p^k-1) modulo p^k. "
            "It neither evaluates a rounded logarithm nor proves an infinite subsequence or gamma irrationality."
        ),
        "irrationality_claim": False,
    }
    if verify_next_depth:
        next_depth_residue = full_cubic(prime, depth + 1, digits)
        if next_depth_residue != endpoint_residue:
            raise ArithmeticError("the next full-cubic depth did not match the compressed residue")
        result["crosscheck"] = {"requested": True, "passed": True, "terms": prime ** (depth + 1)}
    if direct_harmonic_check:
        direct_value = direct_scaled_harmonic_center(prime, digits)
        if direct_value != scaled_center:
            raise ArithmeticError("the direct harmonic center disagreed with the compressed full endpoint")
        result["direct_harmonic_check"] = {"requested": True, "passed": True, "value": direct_value}
    for key, value in expected.items():
        if key not in result or result[key] != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(certificate(raw), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
