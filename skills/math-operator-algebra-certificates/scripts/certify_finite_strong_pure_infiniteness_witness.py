#!/usr/bin/env python3
"""Exact finite certificates for a supplied instance of equation (1.1)."""

import argparse
import itertools
import json
import sys
from fractions import Fraction


def q(value):
    return Fraction(str(value))


def matrix(rows):
    answer = [[q(entry) for entry in row] for row in rows]
    if not answer or any(len(row) != len(answer) for row in answer):
        raise ValueError("matrices must be nonempty and square")
    return answer


def transpose(a):
    return [list(row) for row in zip(*a)]


def product(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction())
             for j in range(len(b[0]))] for i in range(len(a))]


def difference(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a))] for i in range(len(a))]


def identity(size):
    return [[Fraction(int(i == j)) for j in range(size)] for i in range(size)]


def scale(a, c):
    return [[c * entry for entry in row] for row in a]


def determinant(a):
    a = [row[:] for row in a]
    sign = Fraction(1)
    total = Fraction(1)
    for column in range(len(a)):
        pivot = next((row for row in range(column, len(a)) if a[row][column]), None)
        if pivot is None:
            return Fraction()
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            sign = -sign
        pivot_value = a[column][column]
        total *= pivot_value
        for row in range(column + 1, len(a)):
            coefficient = a[row][column] / pivot_value
            for k in range(column + 1, len(a)):
                a[row][k] -= coefficient * a[column][k]
    return sign * total


def psd(a):
    if a != transpose(a):
        return False
    size = len(a)
    for length in range(1, size + 1):
        for indices in itertools.combinations(range(size), length):
            principal = [[a[i][j] for j in indices] for i in indices]
            if determinant(principal) < 0:
                return False
    return True


def norm_bound(error, bound):
    gram = product(transpose(error), error)
    slack = difference(scale(identity(len(error)), bound * bound), gram)
    return psd(slack)


VALID = {
    "X": [["1", "0"], ["0", "1/3"]],
    "Y": [["1/3", "0"], ["0", "1"]],
    "S": [["1", "0"], ["0", "0"]],
    "T": [["0", "0"], ["0", "1"]],
    "epsilon": "1/8",
    "bounds": ["1/9", "1/9", "0"],
}
REJECTED = dict(VALID, epsilon="1/9")


def verify(data):
    x, y, s, t = (matrix(data[name]) for name in ("X", "Y", "S", "T"))
    if any(len(a) != len(x) for a in (y, s, t)):
        raise ValueError("all matrices must have the same size")
    epsilon = q(data["epsilon"])
    bounds = [q(value) for value in data["bounds"]]
    if epsilon <= 0 or len(bounds) != 3 or any(value < 0 for value in bounds):
        raise ValueError("epsilon must be positive and three bounds nonnegative")
    x2, y2 = product(x, x), product(y, y)
    errors = [
        difference(product(product(transpose(s), x2), s), x2),
        difference(product(product(transpose(t), y2), t), y2),
        product(product(transpose(s), x), product(y, t)),
    ]
    psd_inputs = psd(x) and psd(y)
    bounded = all(norm_bound(error, bound) for error, bound in zip(errors, bounds))
    strict = all(bound < epsilon for bound in bounds)
    return {
        "positive_semidefinite_inputs": psd_inputs,
        "rational_norm_bounds": bounded,
        "strict_error_bounds": strict,
        "certificate_valid": psd_inputs and bounded and strict,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--case", choices=("valid", "rejected"))
    group.add_argument("--input", help="JSON file with X,Y,S,T,epsilon,bounds")
    args = parser.parse_args()
    if args.input:
        with open(args.input, encoding="utf-8") as handle:
            data = json.load(handle)
    else:
        data = VALID if args.case == "valid" else REJECTED
    result = verify(data)
    print(json.dumps(result, sort_keys=True))
    return 0 if result["certificate_valid"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        print(f"invalid input: {error}", file=sys.stderr)
        raise SystemExit(2)
