#!/usr/bin/env python3
"""Certify a finite Hasse--Jacobi shift block using exact rational arithmetic.

The input gives C(y)=y^a(1-y)^b W(y).  For every requested shift y^k C,
the program reconstructs the ordinary polynomial V_k(X), checks the prime
log rows for the M=2,d=0 Hasse identity, and checks the adjacent harmonic
identities.  A finite certificate is returned only when the exact root count
of W on each open half interval supplies the required nonvanishing witness.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from math import comb, gcd, lcm
from pathlib import Path
from typing import Any

Q = Fraction


def trim(values: list[Q]) -> list[Q]:
    while values and values[-1] == 0:
        values.pop()
    return values or [Q(0)]


def add(left: list[Q], right: list[Q]) -> list[Q]:
    answer = [Q(0)] * max(len(left), len(right))
    for index, value in enumerate(left):
        answer[index] += value
    for index, value in enumerate(right):
        answer[index] += value
    return trim(answer)


def sub(left: list[Q], right: list[Q]) -> list[Q]:
    return add(left, [-value for value in right])


def mul(left: list[Q], right: list[Q]) -> list[Q]:
    answer = [Q(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i + j] += x * y
    return trim(answer)


def sign(value: Q) -> int:
    return (value > 0) - (value < 0)


def descartes_upper(values: list[int], left: int, right: int) -> int:
    """Exact Descartes bound after (right+left*u)/(1+u), u>0."""
    degree = len(values) - 1
    transformed = [0] * (degree + 1)
    for index, coefficient in enumerate(values):
        for first in range(index + 1):
            for second in range(degree - index + 1):
                transformed[first + second] += (coefficient * comb(index, first) * right**(index - first)
                                                * left**first
                                                * comb(degree - index, second))
    signs = [sign(Q(value)) for value in transformed if value]
    return sum(first != second for first, second in zip(signs, signs[1:]))


def factors(number: int) -> list[int]:
    answer: list[int] = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            answer.append(divisor)
            number //= divisor
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        answer.append(number)
    return answer


def harmonic(number: int) -> Q:
    return sum((Q(1, index) for index in range(1, number + 1)), Q(0))


def coordinate_column(degree: int) -> list[Q]:
    return [Q(2 * (degree + 1) * (-1)**power * comb(degree, power),
              (degree + power + 2) * comb(degree + power + 1, degree))
            for power in range(degree + 1)]


def ordinary_from_coordinate(coordinate: list[Q]) -> list[Q]:
    """Invert C_{X^j}(y) exactly, using its triangular nonzero diagonal."""
    ordinary = [Q(0)] * len(coordinate)
    residual = coordinate[:]
    for degree in range(len(coordinate) - 1, -1, -1):
        column = coordinate_column(degree)
        ordinary[degree] = residual[degree] / column[degree]
        full_column = coordinate_column(degree)
        for power, value in enumerate(full_column):
            residual[power] -= ordinary[degree] * value
    if any(residual):
        raise AssertionError("Jacobi coordinate inversion left a residual")
    return trim(ordinary)


def coordinate(a: int, b: int, residual: list[int], shift: int) -> list[Q]:
    values: list[Q] = [Q(1)]
    for _ in range(a + shift):
        values = mul(values, [Q(0), Q(1)])
    for _ in range(b):
        values = mul(values, [Q(1), Q(-1)])
    return mul(values, [Q(value) for value in residual])


def string_fraction(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def require_input(path: Path) -> tuple[int, int, int, list[int]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    required = {"endpoint_powers", "shift_count", "residual"}
    if not isinstance(raw, dict) or set(raw) != required:
        raise ValueError("input must contain exactly endpoint_powers, shift_count, and residual")
    powers, shift_count, residual = raw["endpoint_powers"], raw["shift_count"], raw["residual"]
    if (not isinstance(powers, list) or len(powers) != 2 or
            any(isinstance(value, bool) or not isinstance(value, int) or value < 0 for value in powers)):
        raise ValueError("endpoint_powers must be two nonnegative integers")
    if isinstance(shift_count, bool) or not isinstance(shift_count, int) or shift_count < 2:
        raise ValueError("shift_count must be an integer at least two")
    if (not isinstance(residual, list) or not residual or
            any(isinstance(value, bool) or not isinstance(value, int) for value in residual)):
        raise ValueError("residual must be a nonempty integer list")
    if not any(residual):
        raise ValueError("residual must be nonzero")
    return powers[0], powers[1], shift_count, residual


def certificate(path: Path) -> dict[str, Any]:
    a, b, shift_count, residual = require_input(path)
    blocks: list[dict[str, Any]] = []
    for shift in range(shift_count):
        current_coordinate = coordinate(a, b, residual, shift)
        ordinary = ordinary_from_coordinate(current_coordinate)
        logs: dict[int, Q] = {}
        for index, coefficient in enumerate(ordinary):
            for prime in factors(index + 2):
                logs[prime] = logs.get(prime, Q(0)) + coefficient
        if any(logs.values()):
            raise ValueError(f"shift {shift} has a nonzero prime-log row")
        endpoint = sum(ordinary, Q(0))
        harmonic_value = sum((coefficient * harmonic(index + 1)
                              for index, coefficient in enumerate(ordinary)), Q(0))
        blocks.append({"shift": shift, "ordinary_degree": len(ordinary) - 1,
                       "B": string_fraction(endpoint), "A": string_fraction(harmonic_value)})
    B = Q(blocks[0]["B"])
    A = Q(blocks[0]["A"])
    for block in blocks:
        expected = -1 if block["shift"] % 2 else 1
        if Q(block["B"]) != expected * B or Q(block["A"]) != expected * A:
            raise ValueError("the shifts fail the exact alternating endpoint and harmonic identities")
    roots_negative = descartes_upper(residual, -1, 0)
    roots_positive = descartes_upper(residual, 0, 1)
    required = shift_count - 1
    if roots_negative != required or roots_positive != required:
        raise ValueError("the Descartes bounds do not close the two required root counts")
    if B == 0:
        raise ValueError("B=C(-1) vanishes, so this input does not give the stated gamma form")
    common_scale = lcm(B.denominator, A.denominator)
    coefficient_norm = sum(abs(value) for value in residual)
    if a + b:
        endpoint_peak = Q(a, a + b)**a * Q(b, a + b)**b
    else:
        endpoint_peak = Q(1)
    return {
        "certificate": "finite-hasse-jacobi-shift-block",
        "input": path.name,
        "endpoint_powers": [a, b],
        "shift_count": shift_count,
        "residual_degree_bound": len(residual) - 1,
        "actual_residual_degree": max(index for index, value in enumerate(residual) if value),
        "root_counts_certified_by_moment_lower_bound_and_descartes": {
            "negative_open_half": roots_negative, "positive_open_half": roots_positive},
        "required_root_count_each_half": required,
        "blocks": blocks,
        "common_integral_scale": str(common_scale),
        "scaled_unshifted_pair": {"gamma_coefficient": str(common_scale * B),
                                    "constant_term": str(common_scale * A)},
        "strict_remainder_upper_bound": string_fraction(endpoint_peak * coefficient_norm / 2),
        "conclusion": (
            "The exact finite Hasse--Jacobi identities and the two half-interval root counts "
            "certify B gamma - A is nonzero for the unshifted block."
        ),
        "scope": (
            "The displayed strict remainder bound uses the positive Hasse measure with total mass below one half. "
            "This is a finite certificate for this input. It does not prove a uniform smallness bound, "
            "a growing sequence of blocks, a reduced-denominator bound, or irrationality of Euler's constant."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(args.input), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
