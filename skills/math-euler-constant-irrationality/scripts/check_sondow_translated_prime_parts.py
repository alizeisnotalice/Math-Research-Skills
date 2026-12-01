#!/usr/bin/env python3
"""Certify finite small-prime denominator parts on R75 translated grids."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import comb, factorial, isqrt, prod
from pathlib import Path
import sys
from typing import Any


Q = Fraction
sys.set_int_max_str_digits(0)


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for value in range(2, isqrt(limit) + 1):
        if sieve[value]:
            sieve[value * value : limit + 1 : value] = b"\x00" * (((limit - value * value) // value) + 1)
    return [value for value in range(2, limit + 1) if sieve[value]]


def factor(value: int) -> dict[int, int]:
    result: dict[int, int] = {}
    for prime in primes_through(isqrt(value)):
        while value % prime == 0:
            result[prime] = result.get(prime, 0) + 1
            value //= prime
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


def harmonic(index: int) -> Q:
    return sum((Q(1, value) for value in range(1, index + 1)), Q())


def anchor_root(center: int) -> int:
    return (1 + isqrt(4 * center)) // 2


def centered_weights(center: int) -> dict[int, int]:
    """The R74 log-free telescope at an arbitrary translated centre."""
    m = anchor_root(center)
    if m < 2:
        raise ValueError("translated centre is too small")
    h = (m - 1).bit_length()
    weights: Counter[int] = Counter({m * m: 1})
    for k in range(m, 2 * m):
        multiplier = (4 * center + 2 * k + 1) // (4 * k + 2)
        coefficient = -2 * h + 2 * (k < 2**h)
        weights[(k + 1) * multiplier] += coefficient
        weights[k * multiplier] -= coefficient
    result = {index: weight for index, weight in sorted(weights.items()) if weight}
    if sum(result.values()) != 1:
        raise ArithmeticError("the telescope endpoint coefficient is not one")
    return result


def check_log_rows(weights: dict[int, int]) -> dict[str, str]:
    rows: Counter[int] = Counter()
    for index, weight in weights.items():
        for prime, exponent in factor(index).items():
            rows[prime] += weight * exponent
    if any(rows.values()):
        raise ArithmeticError("a prime logarithm row did not cancel")
    return {str(prime): str(rows[prime]) for prime in sorted(rows)}


def grid_start(index: int, weight: int, first: int) -> int:
    return first if (weight > 0) == ((index - first) % 2 == 0) else first + 1


def gregory(degree: int) -> list[Q]:
    coefficients = [Q(1)]
    for j in range(1, degree + 1):
        coefficients.append(-sum((Q((-1) ** i, i + 1) * coefficients[j - i]
                                  for i in range(1, j + 1)), Q()))
    return coefficients


def interpolant(degree: int, weights: dict[int, int], first: int) -> Q:
    coefficients = gregory(degree)
    common = 1
    for coefficient in coefficients:
        common = common * coefficient.denominator // __import__("math").gcd(common, coefficient.denominator)
    numerators = [int(common * coefficient) for coefficient in coefficients]
    total = Q()
    for start in (first, first + 1):
        group = [(index - start, weight) for index, weight in weights.items()
                 if grid_start(index, weight, first) == start]
        if not group:
            continue
        if any(shift < 0 or shift >= degree for shift, _ in group):
            raise ArithmeticError("a selected cell lies outside its translated grid")
        total += sum(weight for _, weight in group) * harmonic(start - 1)
        shifts = [sum(weight * comb(shift, order) for shift, weight in group if shift >= order)
                  for order in range(1 + max(shift for shift, _ in group))]
        for order in range(1, degree + 1):
            moment = sum(shifts[i] * numerators[order - i]
                         for i in range(min(order + 1, len(shifts))))
            total += Q((-1) ** (order - 1) * moment,
                       common * order * comb(start + order - 1, order))
    return total


def positive_bounds(degree: int, weights: dict[int, int], first: int) -> tuple[Q, Q]:
    lower = Q()
    upper = Q()
    for index, weight in weights.items():
        start = grid_start(index, weight, first)
        left, right = index - start, start + degree - index - 1
        if min(left, right) < 0:
            raise ArithmeticError("a selected cell has no full interpolation interval")
        scale = Q(abs(weight) * factorial(left) * factorial(right),
                  6 * prod(range(start, start + degree + 1)))
        lower += scale * min(left + 1, right + 1) / (index + 1)
        upper += scale * 3 * max(left + 1, right + 1) / index * Q(start + degree, degree)
    if not Q() < lower < upper:
        raise ArithmeticError("positive nodal error bounds are not strictly ordered")
    return lower, upper


def valuation(value: int, prime: int) -> int:
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def floor_log2(value: Q) -> int:
    if value <= 0:
        raise ValueError("a positive value is required")
    numerator, denominator = value.numerator, value.denominator
    candidate = numerator.bit_length() - denominator.bit_length()
    if candidate >= 0:
        return candidate if numerator >= denominator << candidate else candidate - 1
    return candidate if (numerator << -candidate) >= denominator else candidate - 1


def factor_denominator(denominator: int, limit: int) -> dict[str, Any]:
    remaining = denominator
    powers: dict[str, str] = {}
    for prime in primes_through(limit):
        exponent = valuation(remaining, prime)
        if exponent:
            powers[str(prime)] = str(exponent)
            remaining //= prime**exponent
    if remaining != 1:
        raise ArithmeticError("a denominator prime lies outside the grid bound")
    return {
        "value": str(denominator),
        "bit_length": denominator.bit_length(),
        "prime_exponents": powers,
        "factorization_complete_through_grid": True,
    }


def smooth_part(denominator: int, cutoff: int) -> tuple[int, dict[str, str]]:
    selected = 1
    factors: dict[str, str] = {}
    for prime in primes_through(cutoff):
        exponent = valuation(denominator, prime)
        if exponent:
            selected *= prime**exponent
            factors[str(prime)] = str(exponent)
    return selected, factors


def require_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    allowed = {
        "weight_norm": result["weight_norm"],
        "small_prime_error_log2_floors": result["small_prime_part"]["scaled_error_log2_floors"],
        "first_prime_with_lower_ge_one": result["first_prime_with_lower_ge_one"],
    }
    if set(expected) - set(allowed):
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if allowed[key] != value:
            raise AssertionError(f"expected {key}={value!r}, observed {allowed[key]!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict) or set(raw) - {"mode", "degree", "start", "prime_cutoff", "expected"}:
        raise ValueError("input may contain only mode, degree, start, prime_cutoff, and expected")
    if raw.get("mode") != "translated_prime_parts":
        raise ValueError("mode must be translated_prime_parts")
    degree, start, cutoff = raw.get("degree"), raw.get("start"), raw.get("prime_cutoff")
    if type(degree) is not int or not 40 <= degree <= 480:
        raise ValueError("degree must be an integer in 40..480")
    if type(start) is not int or start < degree:
        raise ValueError("start must be an integer at least degree")
    if type(cutoff) is not int or not 2 <= cutoff <= degree // 40:
        raise ValueError("prime_cutoff must be in 2..floor(degree/40)")
    weights = centered_weights(start + degree // 2)
    rows = check_log_rows(weights)
    approximation = interpolant(degree, weights, start)
    lower, upper = positive_bounds(degree, weights, start)
    denominator = approximation.denominator
    small_part, small_powers = smooth_part(denominator, cutoff)
    all_primes = primes_through(start + degree + 1)
    running = 1
    first_upper = first_lower = None
    for prime in all_primes:
        power, _ = smooth_part(denominator, prime)
        # The preceding call is a prefix only for this increasing prime list.
        running = power
        if first_upper is None and running * upper >= 1:
            first_upper = prime
        if running * lower >= 1:
            first_lower = prime
            break
    if first_lower is None:
        running = denominator
    result = {
        "status": "translated_prime_part_certified",
        "claim_scope": (
            "Exact finite R75 translated-grid certificate.  It clears the full reduced-denominator "
            "prime powers through the stated cutoff and bounds only the resulting finite scaled remainder. "
            "It does not bound the remaining prime factors or prove gamma irrationality."
        ),
        "degree_L": degree,
        "grid_start": start,
        "prime_log_cancellation": True,
        "prime_log_exponents": rows,
        "weight_count": len(weights),
        "weight_norm": str(sum(abs(weight) for weight in weights.values())),
        "support": [min(weights), max(weights)],
        "approximant": text(approximation),
        "raw_remainder": {"object": "gamma-A", "strict_lower": text(lower), "strict_upper": text(upper),
                          "log2_floors": [floor_log2(lower), floor_log2(upper)]},
        "small_prime_part": {
            "cutoff": cutoff,
            "value": str(small_part),
            "bit_length": small_part.bit_length(),
            "prime_exponents": small_powers,
            "scaled_error_log2_floors": [floor_log2(small_part * lower), floor_log2(small_part * upper)],
        },
        "first_prime_without_upper_lt_one": first_upper,
        "first_prime_with_lower_ge_one": first_lower,
        "full_reduced_denominator": factor_denominator(denominator, start + degree + 1),
        "full_scaled_error_log2_floors": [floor_log2(denominator * lower), floor_log2(denominator * upper)],
        "asymptotic_scope": {
            "source_result": "For b=floor(L^2/20), D_{<=floor(L/40)}(A_L)(gamma-A_L)<exp(-L/2) for sufficiently large L.",
            "finite_limit": "The checker makes no claim that a supplied finite L is beyond the source's eventual threshold.",
            "open_arithmetic_gate": "Primes above the cutoff remain in the full reduced denominator and can make the scaled remainder exceed one.",
        },
    }
    require_expected(raw.get("expected"), result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(certificate(json.loads(args.input.read_text(encoding="utf-8"))), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError, ValueError) as error:
        print(f"certificate rejected: {error}", file=sys.stderr)
        raise SystemExit(2)
