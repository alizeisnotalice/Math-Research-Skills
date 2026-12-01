#!/usr/bin/env python3
"""Certify an exact Walsh Fourier sum-of-squares lower bound on (Z/2)^n.

The input supplies rational Fourier coefficients for f and a weighted-square
factorization f - L = sum_i w_i q_i^2.  Every q_i is a sparse Walsh
polynomial.  The checker reconstructs every Fourier coefficient by XOR
convolution and evaluates the identity at every group point with Fraction
arithmetic.  Hence it does not promote an SDP float or a numerical PSD claim.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any


def serialise(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def exact_rational(value: object, label: str) -> Fraction:
    if isinstance(value, (bool, float)) or value is None:
        raise ValueError(f"{label} must be an exact rational string or integer")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} must be an exact rational string or integer") from exc


def nonnegative_integer(value: object, label: str) -> int:
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a nonnegative integer")
    try:
        result = int(str(value))
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must be a nonnegative integer") from exc
    if str(result) != str(value) or result < 0:
        raise ValueError(f"{label} must be a nonnegative integer")
    return result


def character_index(value: object, label: str, order: int) -> int:
    index = nonnegative_integer(value, label)
    if index >= order:
        raise ValueError(f"{label} is not a character index in this Walsh group")
    return index


def parse_polynomial(raw: object, label: str, order: int) -> dict[int, Fraction]:
    if not isinstance(raw, dict):
        raise ValueError(f"{label} must be an object mapping Walsh-character indices to coefficients")
    result: dict[int, Fraction] = {}
    for key, value in raw.items():
        index = character_index(key, f"{label}[{key!r}]", order)
        coefficient = exact_rational(value, f"{label}[{key!r}]")
        if coefficient:
            result[index] = coefficient
    return result


def walsh_square(polynomial: dict[int, Fraction]) -> dict[int, Fraction]:
    result: defaultdict[int, Fraction] = defaultdict(Fraction)
    for left, left_value in polynomial.items():
        for right, right_value in polynomial.items():
            result[left ^ right] += left_value * right_value
    return {index: value for index, value in result.items() if value}


def evaluate(polynomial: dict[int, Fraction], point: int) -> Fraction:
    return sum(
        coefficient * (-1 if (point & character).bit_count() % 2 else 1)
        for character, coefficient in polynomial.items()
    )


def verify(payload: dict[str, object]) -> dict[str, Any]:
    dimension = nonnegative_integer(payload.get("dimension"), "dimension")
    order = 1 << dimension
    function = parse_polynomial(payload.get("fourier_coefficients"), "fourier_coefficients", order)
    if not function:
        raise ValueError("fourier_coefficients must contain a nonzero coefficient")
    lower_bound = exact_rational(payload.get("lower_bound"), "lower_bound")
    raw_terms = payload.get("weighted_squares")
    if not isinstance(raw_terms, list) or not raw_terms:
        raise ValueError("weighted_squares must be a nonempty array")

    reconstructed: defaultdict[int, Fraction] = defaultdict(Fraction)
    reconstructed[0] += lower_bound
    squares: list[tuple[Fraction, dict[int, Fraction]]] = []
    for position, raw_term in enumerate(raw_terms):
        if not isinstance(raw_term, dict):
            raise ValueError(f"weighted_squares[{position}] must be an object")
        weight = exact_rational(raw_term.get("weight"), f"weighted_squares[{position}].weight")
        if weight <= 0:
            raise ValueError(f"weighted_squares[{position}].weight must be strictly positive")
        polynomial = parse_polynomial(raw_term.get("coefficients"), f"weighted_squares[{position}].coefficients", order)
        if not polynomial:
            raise ValueError(f"weighted_squares[{position}].coefficients must contain a nonzero coefficient")
        squares.append((weight, polynomial))
        for character, coefficient in walsh_square(polynomial).items():
            reconstructed[character] += weight * coefficient
    reconstructed = defaultdict(Fraction, {key: value for key, value in reconstructed.items() if value})

    mismatches = [
        {
            "character_index": index,
            "supplied": serialise(function.get(index, Fraction())),
            "reconstructed": serialise(reconstructed.get(index, Fraction())),
        }
        for index in range(order)
        if function.get(index, Fraction()) != reconstructed.get(index, Fraction())
    ]
    values = [evaluate(function, point) for point in range(order)]
    residuals = [
        values[point] - lower_bound - sum(weight * evaluate(polynomial, point) ** 2 for weight, polynomial in squares)
        for point in range(order)
    ]
    minimum = min(values)
    exact_identity = not mismatches and not any(residuals)
    status = "verified-walsh-fourier-sos" if exact_identity else "rejected-walsh-fourier-sos"
    return {
        "status": status,
        "group": "(Z/2)^dimension",
        "dimension": dimension,
        "group_order": order,
        "lower_bound": serialise(lower_bound),
        "fourier_coefficient_check": {
            "checked_characters": order,
            "mismatches": mismatches,
            "passed": not mismatches,
        },
        "weighted_square_witness": {
            "terms": len(squares),
            "weights": [serialise(weight) for weight, _ in squares],
            "psd_justification": "Each positive weight times a real Walsh square is nonnegative; equivalently its Gram contribution is w*a*a^T.",
        },
        "pointwise_check": {
            "checked_group_points": order,
            "identity_residuals_zero": not any(residuals),
            "minimum_function_value": serialise(minimum),
            "minimum_points": [point for point, value in enumerate(values) if value == minimum],
        },
        "certifies": "f(x) >= lower_bound for every x in (Z/2)^dimension" if exact_identity else None,
        "scope": "An exact finite Walsh certificate only. It does not solve an SDP, round a numerical Gram matrix, optimize the lower bound, or cover non-binary finite abelian groups.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON exact Walsh weighted-square certificate")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = verify(payload)
        print(json.dumps(result, sort_keys=True))
        return 0 if result["status"] == "verified-walsh-fourier-sos" else 1
    except (OSError, ValueError, json.JSONDecodeError, ZeroDivisionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
