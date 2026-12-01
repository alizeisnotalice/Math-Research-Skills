#!/usr/bin/env python3
"""Certify a finite Wolfs--Van Assche adjacent x=1 crossing exactly.

The remainders here are the *unscaled* quantities
``F1_n(1) - gamma F2_n(1)``.  The calculation is finite in n; the output
does not assert an analytic continuation in n, an asymptotic crossing count,
or an irrationality result.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import cache
import json
from math import comb, factorial
from pathlib import Path
import sys


# This is deliberately a one-way dependency.  The common routine returns a
# rigorous Fraction enclosure and knows nothing about Laguerre approximants.
_COMMON_SCRIPTS = (
    Path(__file__).resolve().parents[2]
    / "math-l03-rational-and-interval-certificates"
    / "scripts"
)
if str(_COMMON_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_COMMON_SCRIPTS))
from gamma_euler_maclaurin_enclosure import gamma_euler_maclaurin_interval


def display(value: Fraction | int) -> str:
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def outward(lower: Fraction, upper: Fraction, bits: int) -> tuple[Fraction, Fraction]:
    """Outward binary grid rounding, retaining exact rational endpoints."""
    if bits < 1:
        raise ValueError("rounding_bits must be positive")
    scale = 1 << bits
    lower_scaled = lower.numerator * scale // lower.denominator
    upper_scaled = -((-upper.numerator * scale) // upper.denominator)
    return Fraction(lower_scaled, scale), Fraction(upper_scaled, scale)


@cache
def harmonic(index: int) -> Fraction:
    if index < 0:
        raise ValueError("harmonic index must be nonnegative")
    return sum((Fraction(1, term) for term in range(1, index + 1)), Fraction())


@cache
def unscaled_pair(index: int) -> tuple[Fraction, Fraction]:
    """Return the direct finite sums ``F1_n(1), F2_n(1)`` exactly.

    This is the x=1 specialization of the type-I mixed Laguerre formula in
    Wolfs--Van Assche, not its n!-scaled or reduced form.
    """
    if index < 0:
        raise ValueError("n must be nonnegative")
    first = Fraction()
    second = Fraction()
    for degree in range(index + 1):
        base = Fraction(comb(index, degree) ** 2, factorial(degree))
        middle = comb(index + degree, degree)
        correction = sum(
            (Fraction((-1) ** ell * comb(index + degree, index - ell), ell)
             for ell in range(1, index + 1)),
            Fraction(),
        )
        second += base * middle
        first += base * (
            middle * (3 * harmonic(degree) - 2 * harmonic(index - degree))
            + correction
        )
    return first, second


def interval_remainder(pair: tuple[Fraction, Fraction], gamma_lower: Fraction,
                       gamma_upper: Fraction) -> tuple[Fraction, Fraction]:
    first, second = pair
    if second <= 0:
        raise ArithmeticError("the finite F2 coefficient must be positive")
    return first - gamma_upper * second, first - gamma_lower * second


def sign_name(lower: Fraction, upper: Fraction) -> str:
    if lower > 0:
        return "positive"
    if upper < 0:
        return "negative"
    return "undetermined"


def parse(raw: object) -> tuple[int, int, dict[str, object]]:
    if not isinstance(raw, dict) or not {"index", "rounding_bits"} <= raw.keys() <= {
        "index", "rounding_bits", "expected"
    }:
        raise ValueError("input fields are index, rounding_bits, and optional expected")
    index, bits = raw["index"], raw["rounding_bits"]
    if isinstance(index, bool) or not isinstance(index, int) or index < 0:
        raise ValueError("index must be a nonnegative integer")
    if isinstance(bits, bool) or not isinstance(bits, int) or bits < 8:
        raise ValueError("rounding_bits must be an integer at least eight")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return index, bits, expected


def certificate(raw: object) -> dict[str, object]:
    index, bits, expected = parse(raw)
    gamma_lower, gamma_upper = gamma_euler_maclaurin_interval(bits)
    left_pair, right_pair = unscaled_pair(index), unscaled_pair(index + 1)
    left_interval = interval_remainder(left_pair, gamma_lower, gamma_upper)
    right_interval = interval_remainder(right_pair, gamma_lower, gamma_upper)
    left_sign, right_sign = sign_name(*left_interval), sign_name(*right_interval)
    if "undetermined" in (left_sign, right_sign):
        raise ValueError("gamma enclosure does not certify both remainder signs")
    if left_sign == right_sign:
        raise ValueError("adjacent unscaled remainders have the same certified sign")

    # At the two gamma endpoints, solve the affine interpolation equation in
    # t: (1-t)R_n + t R_{n+1}=0.  The two endpoint values bracket every
    # possibility because no remainder interval contains zero.
    interpolation_values = []
    for gamma in (gamma_lower, gamma_upper):
        left = left_pair[0] - gamma * left_pair[1]
        right = right_pair[0] - gamma * right_pair[1]
        interpolation_values.append(left / (left - right))
    crossing_lower, crossing_upper = outward(min(interpolation_values), max(interpolation_values), bits)
    if not (Fraction() < crossing_lower <= crossing_upper < Fraction(1)):
        raise ArithmeticError("the finite interpolation zero is not in the open edge")
    nearest_integer_distance = min(crossing_lower, 1 - crossing_upper)
    billion = 10**9
    distance_floor = (nearest_integer_distance.numerator * billion) // nearest_integer_distance.denominator
    distance_ceil = -((-nearest_integer_distance.numerator * billion) // nearest_integer_distance.denominator)
    result: dict[str, object] = {
        "status": "finite-unscaled-wolfs-crossing",
        "scope": (
            "Exact finite x=1 sign and linear-interpolation certificate only; it makes no "
            "claim about a continuous index, asymptotic crossing count, or gamma irrationality."
        ),
        "normalization": "F1_n(1) - gamma*F2_n(1), with no n! scaling and no reduced-error normalization",
        "index": index,
        "right_index": index + 1,
        "gamma_interval": [display(gamma_lower), display(gamma_upper)],
        "unscaled_remainders": {
            "left": [display(left_interval[0]), display(left_interval[1])],
            "right": [display(right_interval[0]), display(right_interval[1])],
        },
        "unscaled_remainder_signs": {"left": left_sign, "right": right_sign},
        "finite_linear_zero_offset_from_index": [display(crossing_lower), display(crossing_upper)],
        "nearest_integer_distance_times_billion": [distance_floor, distance_ceil],
        "uses_gamma_digits": False,
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, object]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive = certificate(json.loads((examples / "wolfs-crossing-25-26.json").read_text(encoding="utf-8")))
    try:
        certificate(json.loads((examples / "wolfs-crossing-same-sign-rejected.json").read_text(encoding="utf-8")))
    except ValueError as error:
        if "same certified sign" not in str(error):
            raise
    else:
        raise AssertionError("same-sign fixture was accepted")
    return {"status": "self-test", "positive": positive["status"], "same_sign_rejected": True}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="JSON fixture; omit to run the self-test")
    args = parser.parse_args()
    if args.input is None:
        result = self_test()
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    try:
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
