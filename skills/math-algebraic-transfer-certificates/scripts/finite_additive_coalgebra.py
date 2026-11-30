#!/usr/bin/env python3
"""Exact finite prime-field instance of the additive evaluation step in Proposition 3.2."""

from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path
from typing import Any


def _prime(value: int) -> bool:
    return value >= 2 and all(value % divisor for divisor in range(2, int(value**0.5) + 1))


def _power_of(value: int, base: int) -> bool:
    while value > 1 and value % base == 0:
        value //= base
    return value == 1


def _rank(matrix: list[list[int]], prime: int) -> int:
    work = [[entry % prime for entry in row] for row in matrix]
    pivot_row = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column], -1, prime)
        work[pivot_row] = [(inverse * entry) % prime for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                factor = work[row][column]
                work[row] = [(entry - factor * base) % prime for entry, base in zip(work[row], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def _vanishing_polynomial(points: list[int], prime: int) -> list[int]:
    coefficients = [1]
    for point in points:
        next_coefficients = [0] * (len(coefficients) + 1)
        for exponent, coefficient in enumerate(coefficients):
            next_coefficients[exponent] = (next_coefficients[exponent] - point * coefficient) % prime
            next_coefficients[exponent + 1] = (next_coefficients[exponent + 1] + coefficient) % prime
        coefficients = next_coefficients
    return coefficients


def _evaluate(coefficients: list[int], value: int, prime: int) -> int:
    answer = 0
    for coefficient in reversed(coefficients):
        answer = (answer * value + coefficient) % prime
    return answer


def certify(data: dict[str, Any]) -> dict[str, Any]:
    prime = data.get("prime")
    support = data.get("support")
    if not isinstance(prime, int) or not _prime(prime):
        raise ValueError("prime must be a prime integer")
    if not isinstance(support, list) or not support or any(not isinstance(x, int) for x in support):
        raise ValueError("support must be a nonempty list of integers")
    points = [x % prime for x in support]
    if len(set(points)) != len(points):
        raise ValueError("support points must be distinct modulo prime")
    point_set = set(points)
    if 0 not in point_set or any((left + right) % prime not in point_set for left in points for right in points):
        raise ValueError("support is not an additive subgroup of the prime field")
    degree_bound = len(points)
    if not _power_of(degree_bound, prime):
        raise ValueError("the additive support size must be a power of the characteristic")
    evaluation = [[pow(point, degree, prime) for degree in range(degree_bound)] for point in points]
    if _rank(evaluation, prime) != degree_bound:
        raise AssertionError("evaluation matrix was unexpectedly singular")
    checked = 0
    for degree in range(degree_bound):
        for left in points:
            for right in points:
                expansion = sum(comb(degree, exponent) * pow(left, exponent, prime) * pow(right, degree - exponent, prime) for exponent in range(degree + 1)) % prime
                if expansion != pow((left + right) % prime, degree, prime):
                    raise AssertionError("additive coalgebra identity failed")
                checked += 1
    vanishing = _vanishing_polynomial(points, prime)
    if any(_evaluate(vanishing, point, prime) for point in points):
        raise AssertionError("computed vanishing polynomial does not vanish on support")
    return {
        "kind": "finite-additive-evaluation-coalgebra",
        "prime": prime,
        "support_size": degree_bound,
        "evaluation_rank": degree_bound,
        "coalgebra_value_checks": checked,
        "vanishing_polynomial_low_to_high": vanishing,
        "certified": True,
    }


def self_test() -> dict[str, Any]:
    positive = certify({"prime": 5, "support": [0, 1, 2, 3, 4]})
    try:
        certify({"prime": 5, "support": [0, 1]})
    except ValueError:
        return {"positive": positive, "negative_case_rejected": True}
    raise AssertionError("non-subgroup support was accepted")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group(required=True)
    choices.add_argument("--input", type=Path)
    choices.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    result = self_test() if args.self_test else certify(json.loads(args.input.read_text(encoding="utf-8")))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
