#!/usr/bin/env python3
"""Certify the finite-dimensional trivial-extension construction over Q."""
import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def q(value):
    return Fraction(value)


def fail(message):
    print(f"REJECT: {message}")
    return 2


def add(left, right):
    return [x + y for x, y in zip(left, right)]


def scalar(value, vector):
    return [value * x for x in vector]


def parse(data):
    try:
        unit = data["unit_index"]
        raw = data["structure_constants"]
    except KeyError as error:
        raise ValueError(f"missing {error.args[0]}") from error
    if not isinstance(unit, int) or unit < 0:
        raise ValueError("unit_index must be a nonnegative integer")
    if not isinstance(raw, list) or not raw:
        raise ValueError("structure_constants must be a nonempty cubic list")
    n = len(raw)
    if unit >= n:
        raise ValueError("unit_index is outside the basis")
    if any(not isinstance(row, list) or len(row) != n for row in raw):
        raise ValueError("structure_constants must have n multiplication rows")
    table = []
    for row in raw:
        parsed_row = []
        for entry in row:
            if not isinstance(entry, list) or len(entry) != n:
                raise ValueError("every product needs n coordinates")
            try:
                parsed_row.append([q(value) for value in entry])
            except (TypeError, ValueError, ZeroDivisionError) as error:
                raise ValueError("structure constants must be rational numbers") from error
        table.append(parsed_row)
    return n, unit, table


def basis(n, index):
    return [Fraction(int(i == index)) for i in range(n)]


def product(table, left, right):
    n = len(table)
    result = [Fraction() for _ in range(n)]
    for i, left_value in enumerate(left):
        for j, right_value in enumerate(right):
            if left_value and right_value:
                result = add(result, scalar(left_value * right_value, table[i][j]))
    return result


def check_algebra(n, unit, table):
    one = basis(n, unit)
    for i in range(n):
        item = basis(n, i)
        if product(table, one, item) != item or product(table, item, one) != item:
            raise ValueError(f"basis element {i} fails the supplied unit law")
    for i in range(n):
        for j in range(n):
            for k in range(n):
                left = product(table, table[i][j], basis(n, k))
                right = product(table, basis(n, i), table[j][k])
                if left != right:
                    raise ValueError(f"associativity fails at basis triple ({i}, {j}, {k})")


def extension_table(table):
    n = len(table)
    size = 2 * n
    result = [[[Fraction() for _ in range(size)] for _ in range(size)] for _ in range(size)]
    for i in range(n):
        for j in range(n):
            for k, coefficient in enumerate(table[i][j]):
                result[i][j][k] = coefficient
            for k in range(n):
                result[i][n + j][n + k] = table[k][i][j]
                result[n + i][j][n + k] = table[j][k][i]
    return result


def rank(matrix):
    rows = [row[:] for row in matrix]
    if not rows:
        return 0
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale_value = rows[pivot_row][column]
        rows[pivot_row] = [item / scale_value for item in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def check_extension(n, unit, table):
    ext = extension_table(table)
    size = len(ext)
    identity = basis(size, unit)
    for i in range(size):
        item = basis(size, i)
        if product(ext, identity, item) != item or product(ext, item, identity) != item:
            raise ValueError(f"trivial extension fails the unit law at basis element {i}")
    for i in range(size):
        for j in range(size):
            for k in range(size):
                left = product(ext, ext[i][j], basis(size, k))
                right = product(ext, basis(size, i), ext[j][k])
                if left != right:
                    raise ValueError(f"trivial extension fails associativity at ({i}, {j}, {k})")
    gram = [[ext[i][j][n + unit] for j in range(size)] for i in range(size)]
    if gram != [list(column) for column in zip(*gram)]:
        raise ValueError("the trace pairing is not symmetric")
    if rank(gram) != size:
        raise ValueError("the trace pairing is degenerate")
    for i in range(size):
        for j in range(size):
            for k in range(size):
                left = sum(ext[i][j][m] * gram[m][k] for m in range(size))
                right = sum(gram[i][m] * ext[j][k][m] for m in range(size))
                if left != right:
                    raise ValueError(f"the trace pairing is not associative at ({i}, {j}, {k})")
    return rank(gram)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="JSON exact structure constants for a unital Q-algebra")
    args = parser.parse_args()
    try:
        n, unit, table = parse(json.loads(Path(args.input).read_text()))
        check_algebra(n, unit, table)
        pairing_rank = check_extension(n, unit, table)
    except (OSError, json.JSONDecodeError, ValueError, TypeError, ZeroDivisionError) as error:
        return fail(str(error))
    print(f"TRIVIAL_EXTENSION=PASS\nR_DIMENSION={n}\nA_DIMENSION={2 * n}\nPAIRING_RANK={pairing_rank}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
