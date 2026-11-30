#!/usr/bin/env python3
"""Certify a finite exact Jacobian identity for a Morse rescaling."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def matrix(value, name):
    if not isinstance(value, list) or not value or not all(isinstance(row, list) for row in value):
        raise ValueError(f"{name} must be a nonempty matrix")
    size = len(value)
    if any(len(row) != size for row in value):
        raise ValueError(f"{name} must be square")
    return [[rational(entry, f"{name}[{i}][{j}]") for j, entry in enumerate(row)]
            for i, row in enumerate(value)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    size = len(a)
    return [[sum((a[i][k] * b[k][j] for k in range(size)), Fraction())
             for j in range(size)] for i in range(size)]


def determinant(a):
    work = [row[:] for row in a]
    sign = 1
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction()
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign *= -1
        pivot_value = work[column][column]
        result *= pivot_value
        for row in range(column + 1, len(work)):
            factor = work[row][column] / pivot_value
            for target in range(column + 1, len(work)):
                work[row][target] -= factor * work[column][target]
    return sign * result


def display(value):
    return str(value.numerator) if value.denominator == 1 else str(value)


def check(document):
    if not isinstance(document, dict) or set(document) != {"A", "D"}:
        raise ValueError("input must be a JSON object with exactly A and D")
    a = matrix(document["A"], "A")
    d = matrix(document["D"], "D")
    if len(a) != len(d):
        raise ValueError("A and D must have the same dimension")
    if a != transpose(a):
        raise ValueError("A must be symmetric")
    det_a = determinant(a)
    det_d = determinant(d)
    if not det_a:
        raise ValueError("A must be invertible")
    if not det_d:
        raise ValueError("D must be invertible")
    target = [[2 * entry for entry in row] for row in a]
    if multiply(multiply(transpose(d), a), d) != target:
        raise ValueError("D^T A D is not 2 A")
    dimension = len(a)
    required = Fraction(2 ** dimension)
    actual = det_d * det_d
    if actual != required:
        raise AssertionError("determinant consequence contradicts D^T A D = 2 A")
    return {
        "status": "accepted",
        "dimension": dimension,
        "det_A": display(det_a),
        "det_D": display(det_d),
        "jacobian_abs_squared": display(actual),
        "required_jacobian_abs_squared": display(required),
        "scope": "Exact finite linear-algebra check only; it neither proves a Morse change exists nor certifies a stationary-phase remainder.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.certificate.read_text())), sort_keys=True))
    except (OSError, json.JSONDecodeError, ValueError, AssertionError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
