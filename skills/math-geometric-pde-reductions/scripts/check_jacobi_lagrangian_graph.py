#!/usr/bin/env python3
"""Certify the finite Jacobi-Lagrangian graph determinant identity.

The input supplies rational graph matrices A(x), A(y) and the positive
derivative forms A'(x), A'(y).  It checks the squared form of Equation (3.6)
and the block Schur determinant factorisation in (3.8).  It does not produce
Jacobi fields, periodicity, polar coordinates, or a Blaschke conclusion.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, label: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or exact rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not an exact rational") from error


def matrix(value: object, name: str) -> list[list[Fraction]]:
    if not isinstance(value, list) or not value or not all(isinstance(row, list) for row in value):
        raise ValueError(f"{name} must be a nonempty square matrix")
    size = len(value)
    if any(len(row) != size for row in value):
        raise ValueError(f"{name} must be square")
    return [[rational(entry, f"{name}[{i},{j}]") for j, entry in enumerate(row)]
            for i, row in enumerate(value)]


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def det(a: list[list[Fraction]]) -> Fraction:
    work = [row[:] for row in a]
    answer = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction()
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]
        answer *= pivot_value
        for row in range(column + 1, len(work)):
            factor = work[row][column] / pivot_value
            for index in range(column + 1, len(work)):
                work[row][index] -= factor * work[column][index]
    return answer


def symmetric(a: list[list[Fraction]], name: str) -> None:
    if any(a[i][j] != a[j][i] for i in range(len(a)) for j in range(len(a))):
        raise ValueError(f"{name} must be symmetric")


def positive_definite(a: list[list[Fraction]], name: str) -> list[Fraction]:
    symmetric(a, name)
    minors = [det([row[:size] for row in a[:size]]) for size in range(1, len(a) + 1)]
    if any(value <= 0 for value in minors):
        raise ValueError(f"{name} must be positive definite by Sylvester's criterion")
    return minors


def submatrix(a: list[list[Fraction]], rows: range, columns: range) -> list[list[Fraction]]:
    return [[a[i][j] for j in columns] for i in rows]


def inverse(a: list[list[Fraction]]) -> list[list[Fraction]]:
    size = len(a)
    columns: list[list[Fraction]] = []
    for target in range(size):
        work = [row[:] + [Fraction(i == target)] for i, row in enumerate(a)]
        for column in range(size):
            pivot = next(row for row in range(column, size) if work[row][column])
            work[column], work[pivot] = work[pivot], work[column]
            scale = work[column][column]
            work[column] = [entry / scale for entry in work[column]]
            for row in range(size):
                if row == column:
                    continue
                scale = work[row][column]
                work[row] = [entry - scale * base for entry, base in zip(work[row], work[column])]
        columns.append([work[row][-1] for row in range(size)])
    return [[columns[column][row] for column in range(size)] for row in range(size)]


def multiply(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction()) for j in range(len(b[0]))]
            for i in range(len(a))]


def subtract(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[left - right for left, right in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def schur_data(derivative: list[list[Fraction]], split: int, label: str) -> dict[str, object]:
    size = len(derivative)
    h = submatrix(derivative, range(split, size), range(split, size))
    c = submatrix(derivative, range(0, split), range(split, size))
    v = submatrix(derivative, range(0, split), range(0, split))
    h_minors = positive_definite(h, f"{label}.H")
    h_inverse = inverse(h)
    correction = multiply(multiply(c, h_inverse), [[entry for entry in row] for row in zip(*c)])
    schur = subtract(v, correction)
    schur_minors = positive_definite(schur, f"{label}.S")
    if det(derivative) != det(h) * det(schur):
        raise ArithmeticError("Schur determinant factorization failed")
    return {"H_leading_principal_minors": [show(value) for value in h_minors],
            "S_leading_principal_minors": [show(value) for value in schur_minors],
            "det_H": show(det(h)), "det_S": show(det(schur)),
            "det_derivative": show(det(derivative))}


def check(payload: object) -> dict[str, object]:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    expected = {"A_x", "A_y", "A_prime_x", "A_prime_y", "exceptional_dimension", "claimed_normalized_square"}
    if set(payload) != expected:
        raise ValueError(f"expected exactly {sorted(expected)}")
    a_x = matrix(payload["A_x"], "A_x")
    a_y = matrix(payload["A_y"], "A_y")
    d_x = matrix(payload["A_prime_x"], "A_prime_x")
    d_y = matrix(payload["A_prime_y"], "A_prime_y")
    size = len(a_x)
    if any(len(item) != size for item in (a_y, d_x, d_y)):
        raise ValueError("all four matrices must have the same size")
    split = payload["exceptional_dimension"]
    if isinstance(split, bool) or not isinstance(split, int) or not 1 <= split < size:
        raise ValueError("exceptional_dimension must be between 1 and dimension-1")
    for item, name in ((a_x, "A_x"), (a_y, "A_y")):
        symmetric(item, name)
    d_x_minors = positive_definite(d_x, "A_prime_x")
    d_y_minors = positive_definite(d_y, "A_prime_y")
    difference = subtract(a_y, a_x)
    numerator = det(difference) ** 2
    denominator = det(d_x) * det(d_y)
    normalized_square = numerator / denominator
    claimed = rational(payload["claimed_normalized_square"], "claimed_normalized_square")
    accepted = claimed == normalized_square
    return {"status": "accepted" if accepted else "rejected", "dimension": size,
            "exceptional_dimension": split, "pairing_determinant": show(det(difference)),
            "jacobi_determinant_square": show(numerator),
            "metric_determinant_product": show(denominator),
            "normalized_pairing_square": show(normalized_square),
            "claimed_normalized_square": show(claimed), "claim_verified": accepted,
            "A_prime_x_leading_principal_minors": [show(value) for value in d_x_minors],
            "A_prime_y_leading_principal_minors": [show(value) for value in d_y_minors],
            "block_x": schur_data(d_x, split, "A_prime_x"),
            "block_y": schur_data(d_y, split, "A_prime_y"),
            "scope": "Exact supplied-matrix verification of Equations (3.6) and (3.8) only. It does not construct Jacobi fields, prove periodicity or cut-locus hypotheses, or establish the metric Blaschke theorem."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text()))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    raise SystemExit(0 if result["claim_verified"] else 1)


if __name__ == "__main__":
    main()
