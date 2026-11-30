#!/usr/bin/env python3
"""Certify the finite projection transport used before a common corner."""
from __future__ import annotations

from fractions import Fraction
import json
from itertools import combinations
import sys


def rational(value):
    return Fraction(str(value))


def matrix(value, label):
    if not isinstance(value, list) or not value or any(not isinstance(row, list) for row in value):
        raise ValueError(f"{label} must be a nonempty square matrix")
    size = len(value)
    if any(len(row) != size for row in value):
        raise ValueError(f"{label} must be square")
    return [[rational(entry) for entry in row] for row in value]


def zero(size):
    return [[Fraction() for _ in range(size)] for _ in range(size)]


def identity(size):
    result = zero(size)
    for index in range(size):
        result[index][index] = 1
    return result


def transpose(left):
    return [list(row) for row in zip(*left)]


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left))] for i in range(len(left))]


def subtract(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left))] for i in range(len(left))]


def multiply(left, right):
    size = len(left)
    return [[sum((left[i][k] * right[k][j] for k in range(size)), Fraction())
             for j in range(size)] for i in range(size)]


def scale(number, value):
    return [[number * entry for entry in row] for row in value]


def determinant(value):
    work = [row[:] for row in value]
    sign = Fraction(1)
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction()
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign = -sign
        leading = work[column][column]
        result *= leading
        for row in range(column + 1, len(work)):
            if not work[row][column]:
                continue
            multiplier = work[row][column] / leading
            for entry in range(column, len(work)):
                work[row][entry] -= multiplier * work[column][entry]
    return sign * result


def rank(value):
    work = [row[:] for row in value]
    pivot_row = 0
    for column in range(len(work[0])):
        candidate = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if candidate is None:
            continue
        work[pivot_row], work[candidate] = work[candidate], work[pivot_row]
        leading = work[pivot_row][column]
        work[pivot_row] = [entry / leading for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                multiplier = work[row][column]
                work[row] = [work[row][entry] - multiplier * work[pivot_row][entry]
                             for entry in range(len(work[0]))]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def principal(value, indices):
    return [[value[i][j] for j in indices] for i in indices]


def positive_semidefinite(value):
    size = len(value)
    if value != transpose(value):
        return False
    return all(determinant(principal(value, subset)) >= 0
               for width in range(1, size + 1)
               for subset in combinations(range(size), width))


def positive_definite(value):
    return value == transpose(value) and all(
        determinant(principal(value, tuple(range(width)))) > 0
        for width in range(1, len(value) + 1)
    )


def fraction_text(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def certify(payload):
    source = matrix(payload["E"], "E")
    target = matrix(payload["P"], "P")
    if len(source) != len(target):
        raise ValueError("E and P must have the same dimension")
    size = len(source)
    unit = identity(size)
    if source != transpose(source) or target != transpose(target):
        raise ValueError("E and P must be symmetric real projections")
    if multiply(source, source) != source or multiply(target, target) != target:
        raise ValueError("E and P must be idempotent")
    bound = rational(payload["squared_gap_upper"])
    if not Fraction() <= bound < 1:
        raise ValueError("squared_gap_upper must satisfy 0 <= q < 1")

    difference = subtract(target, source)
    gap_square = multiply(difference, difference)
    certificate = subtract(scale(bound, unit), gap_square)
    if not positive_semidefinite(certificate):
        raise ValueError("q I - (P-E)^2 is not positive semidefinite")

    transport = add(multiply(target, source),
                    multiply(subtract(unit, target), subtract(unit, source)))
    transport_square = multiply(transpose(transport), transport)
    expected_square = subtract(unit, gap_square)
    if transport_square != expected_square:
        raise AssertionError("S* S != I - (P-E)^2")
    if not positive_definite(transport_square):
        raise AssertionError("S* S is not positive definite")
    if multiply(transport, source) != multiply(target, transport):
        raise AssertionError("S E != P S")

    return {
        "status": "accepted",
        "dimension": size,
        "rank_E": rank(source),
        "rank_P": rank(target),
        "squared_gap_upper": fraction_text(bound),
        "gap_certificate_psd": True,
        "transport_det": fraction_text(determinant(transport)),
        "polar_conclusion": "For J=S(S* S)^(-1/2), J E J*=P",
        "scope": "finite real-rational projections only",
    }


def main():
    if len(sys.argv) != 2:
        print("usage: certify_projection_polar_transport.py INPUT.json", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1]) as handle:
            result = certify(json.load(handle))
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, KeyError, TypeError, ValueError, AssertionError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
