#!/usr/bin/env python3
"""Exact finite check for the unit-pivot chain-complex reduction in source p. 12."""

import argparse
import json
import sys

POSITIVE = {"pivot": 1, "a": [4, -2], "v": [3, 3], "B": [[5, 7], [5, 7]], "d": [[1, -1]]}
NONUNIT_PIVOT = {**POSITIVE, "pivot": 2}
NONCHAIN = {**POSITIVE, "v": [3, 4]}


def fail(message):
    raise ValueError(message)


def integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int):
        fail(f"{label} must be an integer")
    return value


def vector(value, label):
    if not isinstance(value, list) or not value:
        fail(f"{label} must be a nonempty integer list")
    return [integer(entry, f"{label}[{index}]") for index, entry in enumerate(value)]


def matrix(value, rows, label):
    if not isinstance(value, list) or len(value) != rows:
        fail(f"{label} must have exactly {rows} rows")
    parsed, width = [], None
    for index, row in enumerate(value):
        parsed_row = vector(row, f"{label}[{index}]")
        if width is None:
            width = len(parsed_row)
        elif len(parsed_row) != width:
            fail(f"{label} has ragged rows")
        parsed.append(parsed_row)
    return parsed


def multiply(left, right):
    if len(left[0]) != len(right):
        fail("internal matrix dimension mismatch")
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def zero(matrix_value):
    return all(entry == 0 for row in matrix_value for entry in row)


def certify(data):
    if not isinstance(data, dict):
        fail("top-level input must be an object")
    pivot = integer(data.get("pivot"), "pivot")
    if pivot != 1:
        fail("selected handle coefficient must be exactly 1 (not merely a nonzero scalar)")
    a, v = vector(data.get("a"), "a"), vector(data.get("v"), "v")
    B = matrix(data.get("B"), len(v), "B")
    if len(B[0]) != len(a):
        fail("B column count must equal len(a)")
    d_raw = data.get("d")
    d = matrix(d_raw, len(d_raw) if isinstance(d_raw, list) else -1, "d")
    if len(d[0]) != len(v):
        fail("d column count must equal len(v)")
    d_v, d_B = multiply(d, [[entry] for entry in v]), multiply(d, B)
    if not zero(d_v) or not zero(d_B):
        fail("input is not a chain complex: d*v and d*B must both vanish")
    reduced = [[B[i][j] - v[i] * a[j] for j in range(len(a))] for i in range(len(v))]
    reduced_boundary = multiply(d, reduced)
    if not zero(reduced_boundary):
        fail("internal error: reduced differential is not a chain complex")
    full_boundary = [[0] + row for row in d]
    full_differential = [[pivot] + a] + [[v[i]] + B[i] for i in range(len(v))]
    if not zero(multiply(full_boundary, full_differential)):
        fail("internal error: block differential failed direct chain check")
    return {"status": "PASS", "premise": "pivot=1 and d*v=d*B=0 over the integers", "full_differential": full_differential, "reduced_differential": reduced, "reduced_chain_check": reduced_boundary, "scope": "algebraic block cancellation only; no handle slide, Whitney move, collar, or Hamiltonian conclusion is certified"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    fixtures = {"positive": POSITIVE, "nonunit-pivot": NONUNIT_PIVOT, "nonchain": NONCHAIN}
    parser.add_argument("--fixture", choices=fixtures)
    parser.add_argument("--input", help="JSON certificate with pivot, a, v, B, d")
    args = parser.parse_args()
    if bool(args.fixture) == bool(args.input):
        parser.error("choose exactly one of --fixture or --input")
    try:
        data = fixtures[args.fixture] if args.fixture else json.load(open(args.input, encoding="utf-8"))
        print(json.dumps(certify(data), ensure_ascii=False, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"REJECT: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
