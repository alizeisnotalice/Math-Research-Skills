#!/usr/bin/env python3
"""Exact finite certificate for the Latała--Nayar even-moment rank bound."""

import argparse
import json
import math
import sys
from fractions import Fraction


def frac(value):
    if isinstance(value, bool):
        raise ValueError("booleans are not rational matrix entries")
    return Fraction(str(value))


def exact_rank(matrix):
    work = [row[:] for row in matrix]
    rows, cols = len(work), len(work[0])
    pivot_columns = []
    pivot_row = 0
    for col in range(cols):
        chosen = next((r for r in range(pivot_row, rows) if work[r][col]), None)
        if chosen is None:
            continue
        work[pivot_row], work[chosen] = work[chosen], work[pivot_row]
        pivot = work[pivot_row][col]
        work[pivot_row] = [entry / pivot for entry in work[pivot_row]]
        for r in range(rows):
            if r == pivot_row or not work[r][col]:
                continue
            factor = work[r][col]
            work[r] = [entry - factor * base for entry, base in zip(work[r], work[pivot_row])]
        pivot_columns.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row, pivot_columns


def certify(payload):
    raw = payload.get("matrix")
    if not isinstance(raw, list) or not raw or not all(isinstance(row, list) and row for row in raw):
        raise ValueError("matrix must be a nonempty rectangular array")
    cols = len(raw[0])
    if any(len(row) != cols for row in raw):
        raise ValueError("matrix must be rectangular")
    matrix = [[frac(entry) for entry in row] for row in raw]
    order = payload.get("moment_order")
    if not isinstance(order, int) or order < 2 or order % 2:
        raise ValueError("moment_order must be an even integer at least 2")
    cap = payload.get("rank_cap")
    if not isinstance(cap, int) or cap < 1:
        raise ValueError("rank_cap must be a positive integer")
    rank, pivots = exact_rank(matrix)
    if rank > cap:
        raise ValueError(f"exact rank {rank} exceeds rank_cap {cap}")
    half_order = order // 2
    constant_power = Fraction(math.comb(cap + half_order - 1, half_order), 1)
    row_sums = [sum(abs(entry) ** order for entry in row) for row in matrix]
    left = sum(max(abs(matrix[i][j]) ** order for i in range(len(matrix))) for j in range(cols))
    weak_power = max(row_sums)
    right = constant_power * weak_power
    return {
        "certificate": "hadamard-rank-even-moment",
        "shape": {"rows": len(matrix), "columns": cols},
        "moment_order": order,
        "hadamard_degree": half_order,
        "exact_rank": rank,
        "rank_cap": cap,
        "pivot_columns": pivots,
        "constant_power": str(constant_power),
        "strong_power_sum": str(left),
        "row_weak_power_sums": [str(value) for value in row_sums],
        "weak_power_sum": str(weak_power),
        "right_hand_side": str(right),
        "passes": left <= right,
        "scope": "finite rational matrix; exact Proposition 6(b) certificate only",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="JSON input with matrix, even moment_order, rank_cap")
    parser.add_argument("--output", help="write JSON certificate here instead of stdout")
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as handle:
            result = certify(json.load(handle))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"reject: {exc}", file=sys.stderr)
        return 2
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(encoded)
    else:
        print(encoded, end="")
    return 0 if result["passes"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
