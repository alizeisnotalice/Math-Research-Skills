#!/usr/bin/env python3
"""Check the exact finite-matrix specialization of the group-ring block shear.

The input is a JSON object with ``projection``, odd ``D``, a power-of-two
``q``, and integral matrices ``U`` and ``V``.  It verifies Lemma 3.2's block
formula for the trivial group and its ordinary determinant counterpart to
Proposition 4.3.  It does not compute a group-ring or Fuglede--Kadison
determinant.
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path


def rational(value):
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    if isinstance(value, list) and len(value) == 2:
        return Fraction(value[0], value[1])
    raise ValueError("a rational must be an integer, string, or [numerator, denominator]")


def matrix(raw, name, integral=False):
    if not isinstance(raw, list) or not raw or not all(isinstance(row, list) for row in raw):
        raise ValueError(f"{name} must be a nonempty matrix")
    width = len(raw[0])
    if width == 0 or any(len(row) != width for row in raw):
        raise ValueError(f"{name} must be rectangular and nonempty")
    result = [[rational(value) for value in row] for row in raw]
    if integral and any(value.denominator != 1 for row in result for value in row):
        raise ValueError(f"{name} must have integral entries")
    return result


def identity(n):
    return [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]


def multiply(left, right):
    if len(left[0]) != len(right):
        raise ValueError("incompatible matrix shapes")
    return [[sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0))
             for j in range(len(right[0]))] for i in range(len(left))]


def subtract(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def scalar(value, mat):
    return [[value * entry for entry in row] for row in mat]


def rank(mat):
    work = [row[:] for row in mat]
    rows, columns = len(work), len(work[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if work[i][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        divisor = work[pivot_row][column]
        work[pivot_row] = [entry / divisor for entry in work[pivot_row]]
        for i in range(rows):
            if i != pivot_row and work[i][column]:
                factor = work[i][column]
                work[i] = [work[i][j] - factor * work[pivot_row][j] for j in range(columns)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def determinant(mat):
    if len(mat) != len(mat[0]):
        raise ValueError("determinant requires a square matrix")
    work = [row[:] for row in mat]
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next((i for i in range(column, len(work)) if work[i][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        pivot_value = work[column][column]
        result *= pivot_value
        for i in range(column + 1, len(work)):
            if work[i][column]:
                factor = work[i][column] / pivot_value
                for j in range(column + 1, len(work)):
                    work[i][j] -= factor * work[column][j]
    return result


def reduction(entry, modulus):
    if entry.denominator % 2 == 0:
        raise ValueError("projection denominators must be odd to reduce modulo q")
    return (entry.numerator * pow(entry.denominator, -1, modulus)) % modulus


def is_power_of_two(value):
    return value > 1 and value & (value - 1) == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        p = matrix(data["projection"], "projection")
        n = len(p)
        if any(len(row) != n for row in p):
            raise ValueError("projection must be square")
        d, q = data["D"], data["q"]
        if not isinstance(d, int) or d <= 0 or d % 2 == 0:
            raise ValueError("D must be a positive odd integer")
        if not isinstance(q, int) or not is_power_of_two(q) or q % d != 1 % d:
            raise ValueError("q must be a power of two greater than one and congruent to 1 modulo D")
        if any((d * entry).denominator != 1 for row in p for entry in row):
            raise ValueError("D must clear every projection denominator")
        if p != [list(column) for column in zip(*p)] or multiply(p, p) != p:
            raise ValueError("projection must be symmetric and idempotent")
        u = matrix(data["U"], "U", integral=True)
        v = matrix(data["V"], "V", integral=True)
        if len(u) != n or len(v[0]) != n or len(u[0]) != len(v):
            raise ValueError("U and V must have shapes m x r and r x m for projection m x m")
    except (KeyError, TypeError, ValueError, ZeroDivisionError, json.JSONDecodeError) as exc:
        parser.error(str(exc))

    uv = multiply(u, v)
    target_mod_q = [[reduction(entry, q) for entry in row] for row in p]
    uv_mod_q = [[int(entry) % q for entry in row] for row in uv]
    if uv_mod_q != target_mod_q:
        parser.error("UV does not equal the reduction of projection modulo q")
    lower_right = scalar(Fraction(1, q), subtract(subtract(uv, p), scalar(q, subtract(identity(n), p))))
    if any(entry.denominator != 1 for row in lower_right for entry in row):
        parser.error("the Lemma 3.2 lower-right block is not integral")
    r = len(u[0])
    a = ([ [Fraction(q) if i == j else Fraction(0) for j in range(r)] + v[i] for i in range(r) ]
         + [u[i] + lower_right[i] for i in range(n)])
    det_a = determinant(a)
    projection_rank = rank(p)
    projection_trace = sum((p[i][i] for i in range(n)), Fraction(0))
    if projection_trace != projection_rank:
        parser.error("idempotent matrix trace does not equal its exact rank")
    expected_det = Fraction((-1) ** n * q ** (r - projection_rank))
    if det_a != expected_det:
        parser.error("block determinant does not match the finite specialization")
    print(json.dumps({
        "dimension_m": n,
        "factor_columns_r": r,
        "q": q,
        "projection_rank": projection_rank,
        "projection_trace": str(projection_trace),
        "determinant": str(det_a),
        "absolute_determinant": str(abs(det_a)),
        "log_absolute_determinant_coefficient_of_log_q": r - projection_rank,
        "certificate": "Exact trivial-group specialization of Lemma 3.2 and Proposition 4.3.",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
