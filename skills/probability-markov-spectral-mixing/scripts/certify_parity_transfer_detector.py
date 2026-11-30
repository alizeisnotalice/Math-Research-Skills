#!/usr/bin/env python3
"""Exact finite checker for a positive-transfer parity detector witness."""

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


def rat(value):
    if type(value) is int or isinstance(value, str):
        return Fraction(value)
    raise ValueError("matrix and vector entries must be exact integer or rational strings")


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def matvec(matrix, vector):
    return [dot(row, vector) for row in matrix]


def determinant(matrix):
    rows = [row[:] for row in matrix]
    ans = Fraction(1)
    for col in range(len(rows)):
        pivot = next((i for i in range(col, len(rows)) if rows[i][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            ans = -ans
        lead = rows[col][col]
        ans *= lead
        for j in range(col + 1, len(rows)):
            factor = rows[j][col] / lead
            for k in range(col + 1, len(rows)):
                rows[j][k] -= factor * rows[col][k]
    return ans


def psd(matrix):
    size = len(matrix)
    for r in range(1, size + 1):
        for chosen in itertools.combinations(range(size), r):
            minor = [[matrix[i][j] for j in chosen] for i in chosen]
            if determinant(minor) < 0:
                return False
    return True


def apply_reflection(permutation, vector):
    return [vector[permutation[i]] for i in range(len(vector))]


def correlation(matrix, omega, detector, exponent, lambda_one):
    vector = [detector[i] * omega[i] for i in range(len(omega))]
    for _ in range(exponent):
        vector = [x / lambda_one for x in matvec(matrix, vector)]
    start = [detector[i] * omega[i] for i in range(len(omega))]
    return dot(start, vector)


def main(path: str) -> None:
    data = json.loads(Path(path).read_text())
    matrix = [[rat(x) for x in row] for row in data["matrix"]]
    size = len(matrix)
    if size < 2 or any(len(row) != size for row in matrix):
        raise ValueError("matrix must be square of size at least two")
    if any(matrix[i][j] != matrix[j][i] for i in range(size) for j in range(size)):
        raise ValueError("transfer matrix must be symmetric")
    if any(x <= 0 for row in matrix for x in row):
        raise ValueError("this finite cone witness requires strictly positive entries")
    if not psd(matrix):
        raise ValueError("matrix is not positive semidefinite (a principal minor is negative)")
    perm = data["reflection"]
    if (not isinstance(perm, list) or any(type(value) is not int for value in perm)
            or sorted(perm) != list(range(size))
            or any(perm[perm[i]] != i for i in range(size))):
        raise ValueError("reflection must be an involutive permutation")
    if any(matrix[perm[i]][perm[j]] != matrix[i][j] for i in range(size) for j in range(size)):
        raise ValueError("reflection does not commute with the transfer matrix")
    omega = [rat(x) for x in data["ground_vector"]]
    vector = [rat(x) for x in data["odd_eigenvector"]]
    lambda_one, lambda_odd = rat(data["lambda_one"]), rat(data["lambda_odd"])
    if len(omega) != size or len(vector) != size or lambda_one <= 0 or not 0 < lambda_odd < lambda_one:
        raise ValueError("vectors have wrong size or eigenvalue ratio is outside (0,1)")
    if any(x <= 0 for x in omega) or dot(omega, omega) != 1:
        raise ValueError("ground_vector must be strictly positive and exactly unit norm")
    if matvec(matrix, omega) != [lambda_one * x for x in omega]:
        raise ValueError("ground_vector is not a lambda_one eigenvector")
    if matvec(matrix, vector) != [lambda_odd * x for x in vector] or not any(vector):
        raise ValueError("odd_eigenvector is not a nonzero lambda_odd eigenvector")
    if apply_reflection(perm, vector) != [-x for x in vector]:
        raise ValueError("odd_eigenvector is not odd under the reflection")
    detector = [Fraction(1) if x > 0 else Fraction(-1) if x < 0 else Fraction(0) for x in vector]
    tau = lambda_odd / lambda_one
    exponents = data["n_values"]
    if not isinstance(exponents, list) or not exponents or any(type(n) is not int or n < 0 for n in exponents):
        raise ValueError("n_values must be a nonempty list of nonnegative integers")
    checks = []
    for n in exponents:
        actual = correlation(matrix, omega, detector, n, lambda_one)
        lower = tau ** (n + 1) / (1 + tau)
        checks.append({"n": n, "correlation": str(actual), "lower_bound": str(lower), "passes": actual >= lower})
    result = {"input": str(path), "source": "4eb3ab28 Lemma 2.4", "tau": str(tau), "detector": [str(x) for x in detector], "checks": checks}
    if not all(row["passes"] for row in checks):
        result["accepted"] = False
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(2)
    result["accepted"] = True
    result["scope"] = "exact finite witness checks only; no cylinder or plane-limit conclusion"
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: certify_parity_transfer_detector.py INPUT.json")
    try:
        main(sys.argv[1])
    except (OSError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        raise SystemExit(f"rejected: {error}") from None
