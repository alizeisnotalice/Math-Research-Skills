#!/usr/bin/env python3
"""Certify a strict rank-one instance of the lattice-Gaussian theta ratio.

All interval computations use exact fractions.  The finite sum uses rational
enclosures for exp(-q), and the unlisted Gaussian terms use a geometric tail
majorant.  The JSON presentation is compact.  The routine is deliberately
limited to L = Z.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import factorial
from pathlib import Path


def fraction(value: object) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("Boolean values are not rational inputs")
    return Fraction(str(value))


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def diagnostic(value: Fraction) -> dict[str, object]:
    """Expose a compact display while preserving that comparisons were exact."""
    return {
        "decimal": format(float(value), ".16g"),
        "numerator_bits": value.numerator.bit_length(),
        "denominator_bits": value.denominator.bit_length(),
    }


def reduce_shift(value: Fraction) -> Fraction:
    """Return the unique representative in [-1/2, 1/2)."""
    return value - ((value.numerator * 2 + value.denominator) // (value.denominator * 2))


def exp_neg_interval(q: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Return exact lower and upper bounds for exp(-q), q >= 0."""
    if q < 0:
        raise ValueError("the exponent magnitude must be nonnegative")
    if terms < 0 or Fraction(terms + 2) <= q:
        raise ValueError("exp_terms must satisfy exp_terms + 2 > every exponent magnitude")
    partial = sum((q ** index) / factorial(index) for index in range(terms + 1))
    first_tail = q ** (terms + 1) / factorial(terms + 1)
    tail = first_tail / (1 - q / (terms + 2))
    return Fraction(1, 1) / (partial + tail), Fraction(1, 1) / partial


def theta_interval(precision: Fraction, shift: Fraction, tail_start: int, terms: int) -> tuple[Fraction, Fraction]:
    if precision <= 0:
        raise ValueError("precision must be positive")
    if tail_start < 1:
        raise ValueError("tail_start must be positive")
    a = reduce_shift(shift)
    alpha = precision / 2
    central_lower = Fraction()
    central_upper = Fraction()
    for integer in range(-tail_start + 1, tail_start):
        q = alpha * (integer + a) ** 2
        lower, upper = exp_neg_interval(q, terms)
        central_lower += lower
        central_upper += upper
    q_tail = alpha * (Fraction(tail_start) - Fraction(1, 2)) ** 2
    delta = alpha * (2 * tail_start - 1)
    _, tail_upper = exp_neg_interval(q_tail, terms)
    ratio_lower, _ = exp_neg_interval(delta, terms)
    tail = 2 * tail_upper / (1 - ratio_lower)
    return central_lower, central_upper + tail


def product(values: tuple[Fraction, ...]) -> Fraction:
    answer = Fraction(1)
    for value in values:
        answer *= value
    return answer


def certify(payload: dict[str, object]) -> dict[str, object]:
    precision = fraction(payload["precision"])
    x = fraction(payload["x"])
    y = fraction(payload["y"])
    tail_start = int(payload["tail_start"])
    terms = int(payload["exp_terms"])
    shifts = {"zero": Fraction(), "x": x, "y": y, "x_plus_y": x + y, "x_minus_y": x - y}
    intervals = {name: theta_interval(precision, shift, tail_start, terms) for name, shift in shifts.items()}
    lhs_lower = product((intervals["zero"][0], intervals["zero"][0], intervals["x_plus_y"][0], intervals["x_minus_y"][0]))
    rhs_upper = product((intervals["x"][1], intervals["x"][1], intervals["y"][1], intervals["y"][1]))
    margin = lhs_lower - rhs_upper
    result = {
        "accepted": margin > 0,
        "precision": display(precision),
        "reduced_shifts": {name: display(reduce_shift(value)) for name, value in shifts.items()},
        "endpoint_representation": "exact Fraction arithmetic, reported as decimal diagnostics",
        "theta_intervals": {name: [diagnostic(lower), diagnostic(upper)] for name, (lower, upper) in intervals.items()},
        "lhs_lower": diagnostic(lhs_lower),
        "rhs_upper": diagnostic(rhs_upper),
        "strict_margin_lower": diagnostic(margin),
        "scope": "Rank-one L=Z rational-tail certificate for a supplied strict instance of Lemma 2.1 only.",
    }
    if not result["accepted"]:
        result["reason"] = "the supplied truncation and rational tail bounds do not prove a strict theta-ratio margin"
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = certify(json.loads(args.input.read_text()))
    except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    raise SystemExit(0 if result["accepted"] else 2)


if __name__ == "__main__":
    main()
