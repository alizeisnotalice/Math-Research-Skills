#!/usr/bin/env python3
"""Check one canonical geometric harmonic filter from T2 rounds 63--68.

The input fixes nonnegative ``h``, ``real_even_zeros`` and
``two_adic_even_zeros``.  The checker constructs the primitive integral
coefficient vector, evaluates its rational harmonic output exactly, and
reports the two-place data used by the source proof.  It is a finite
certificate checker.  Its Binet bounds describe the specified family and
do not prove irrationality of Euler's constant.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import factorial, gcd, isqrt
from pathlib import Path
import sys
from typing import Any

Q = Fraction


def text(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, list):
        return [text(item) for item in value]
    if isinstance(value, dict):
        return {key: text(item) for key, item in value.items()}
    return value


def require_integer(value: Any, label: str, lower: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < lower:
        raise ValueError(f"{label} must be an integer at least {lower}")
    return value


def v2(value: int | Q) -> int:
    if isinstance(value, Q):
        return v2(value.numerator) - v2(value.denominator)
    if not value:
        raise ValueError("the 2-adic order of zero is not finite")
    absolute = abs(value)
    return (absolute & -absolute).bit_length() - 1


def multiply_linear(coefficients: list[int], constant: int, slope: int) -> list[int]:
    result = [0] * (len(coefficients) + 1)
    for index, value in enumerate(coefficients):
        result[index] += constant * value
        result[index + 1] += slope * value
    return result


def evaluate(coefficients: list[int], x: int | Q) -> int | Q:
    result: int | Q = 0
    for coefficient in reversed(coefficients):
        result = result * x + coefficient
    return result


def canonical_filter(h: int, s: int, k: int) -> tuple[list[int], int]:
    """Return the primitive R64 coefficient vector and its gcd saving."""
    base = [-1, 2]
    for index in range(1, s + 1):
        base = multiply_linear(base, -1, 4**index)
    for index in range(1, k + 1):
        base = multiply_linear(base, -(4**index), 1)
    endpoint = sum(base)
    derivative = sum(index * value for index, value in enumerate(base))
    saving = gcd(endpoint, derivative)
    slope = (h * endpoint + derivative) // saving
    result = multiply_linear(base, endpoint // saving + slope, -slope)
    if gcd(*result) != 1 or sum(result) != endpoint * endpoint // saving:
        raise ArithmeticError("canonical primitive normalization failed")
    roots = [Q(1, 2)] + [Q(1, 4**index) for index in range(1, s + 1)] + [4**index for index in range(1, k + 1)]
    if any(evaluate(result, root) for root in roots):
        raise ArithmeticError("a prescribed root did not vanish")
    if sum((h + index) * value for index, value in enumerate(result)):
        raise ArithmeticError("the logarithmic row did not vanish")
    return result, saving


def harmonic_values(indices: list[int]) -> dict[int, Q]:
    """Return exact harmonic numbers only at the requested increasing indices."""
    requested = sorted(set(indices))
    if not requested or requested[0] < 0:
        raise ValueError("harmonic checkpoints must be nonnegative")
    values: dict[int, Q] = {}
    current = Q()
    next_index = 0
    if requested[0] == 0:
        values[0] = current
        next_index = 1
    for index in range(1, requested[-1] + 1):
        current += Q(1, index)
        if next_index < len(requested) and index == requested[next_index]:
            values[index] = current
            next_index += 1
    return values


def primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    marked = bytearray(b"\x01") * (limit + 1)
    marked[:2] = b"\x00\x00"
    for candidate in range(2, isqrt(limit) + 1):
        if marked[candidate]:
            marked[candidate * candidate : limit + 1 : candidate] = b"\x00" * (((limit - candidate * candidate) // candidate) + 1)
    return [candidate for candidate in range(2, limit + 1) if marked[candidate]]


def report(record: dict[str, Any]) -> dict[str, Any]:
    h = require_integer(record.get("h"), "h", 1)
    s = require_integer(record.get("real_even_zeros"), "real_even_zeros", 0)
    k = require_integer(record.get("two_adic_even_zeros"), "two_adic_even_zeros", 0)
    coefficients, saving = canonical_filter(h, s, k)
    largest_index = 2 ** (h + len(coefficients) - 1)
    checkpoints = [2 ** (h + index) - 1 for index in range(len(coefficients))]
    harmonics = harmonic_values(checkpoints)
    harmonic = sum((Q(value) * harmonics[index] for value, index in zip(coefficients, checkpoints)), Q())
    endpoint = sum(coefficients)
    if not endpoint or not harmonic:
        raise ArithmeticError("the claimed nonzero canonical output vanished")
    first_two_adic_mode = k + 1
    predicted_order = 2 * first_two_adic_mode * (h + 1) - 1 - v2(first_two_adic_mode) + v2(evaluate(coefficients, 4**first_two_adic_mode))
    actual_order = v2(harmonic)
    real_exponent = (s + 1) * h + s * (s + 1) // 2
    binet_lower = Q(1, 2**30 * 4**real_exponent)
    binet_upper = Q(5 * (h + s + 4) * factorial(2 * s + 1), 4**real_exponent)
    reduced_approximant = harmonic / endpoint
    primitive_denominator = reduced_approximant.denominator
    top_band = [prime for prime in primes(largest_index - 1) if 2 * prime > largest_index]
    retained = [prime for prime in top_band if harmonic.denominator % prime == 0]
    return {
        "h": h,
        "real_even_zeros": s,
        "two_adic_even_zeros": k,
        "max_geometric_index": largest_index,
        "coefficients": coefficients,
        "primitive": gcd(*coefficients) == 1,
        "endpoint": endpoint,
        "gcd_saving": saving,
        "harmonic_output": harmonic,
        "reduced_denominator_bits": harmonic.denominator.bit_length(),
        "primitive_approximant_denominator": str(primitive_denominator),
        "primitive_approximant_denominator_bits": primitive_denominator.bit_length(),
        "first_two_adic_mode": first_two_adic_mode,
        "predicted_harmonic_2adic_order": predicted_order,
        "actual_harmonic_2adic_order": actual_order,
        "two_adic_order_matches": predicted_order == actual_order,
        "beyond_real_error_exponent": real_exponent,
        "beyond_real_error_lower_bound": binet_lower,
        "beyond_real_error_upper_bound": binet_upper,
        "primitive_integer_error_lower_bound": primitive_denominator * binet_lower,
        "primitive_integer_error_upper_bound": primitive_denominator * binet_upper,
        "top_prime_band_total": len(top_band),
        "top_prime_band_retained": len(retained),
        "top_prime_band_lost": [prime for prime in top_band if prime not in retained],
        "scope": "finite exact data for the R63--R68 canonical filter family",
    }


def main() -> None:
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, help="JSON object with h, real_even_zeros, two_adic_even_zeros")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        cases = [
            {"h": 4, "real_even_zeros": 0, "two_adic_even_zeros": 1},
            {"h": 5, "real_even_zeros": 1, "two_adic_even_zeros": 1},
        ]
        result = [report(case) for case in cases]
        assert result[0]["actual_harmonic_2adic_order"] == 22
        assert result[1]["actual_harmonic_2adic_order"] == 24
    else:
        if args.input is None:
            parser.error("input is required unless --self-test is used")
        data = json.loads(args.input.read_text())
        if not isinstance(data, dict):
            raise ValueError("input must be a JSON object")
        result = report(data)
    print(json.dumps(text(result), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
