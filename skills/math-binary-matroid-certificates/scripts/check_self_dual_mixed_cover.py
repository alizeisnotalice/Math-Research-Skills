#!/usr/bin/env python3
"""Turn a certified finite binary mixed packing/covering partition into two independent sets."""

from argparse import ArgumentParser
import json
from pathlib import Path


def rank(rows, columns):
    pivots = {}
    for row in rows:
        x = row & columns
        while x:
            leading = x.bit_length()
            if leading not in pivots:
                pivots[leading] = x
                break
            x ^= pivots[leading]
    return len(pivots)


def binary_rows(matrix, n):
    if not isinstance(matrix, list):
        raise ValueError("each matrix must be an array of binary rows")
    rows = []
    for row in matrix:
        if not isinstance(row, list) or len(row) != n or any(type(x) is not int or x not in (0, 1) for x in row):
            raise ValueError(f"every matrix row must have exactly {n} entries in {{0,1}}")
        rows.append(sum(x << i for i, x in enumerate(row)))
    return rows


def subset(values, n, name):
    if not isinstance(values, list) or any(type(i) is not int or not 0 <= i < n for i in values):
        raise ValueError(f"{name} must be a list of ground-set indices in [0,{n})")
    if len(values) != len(set(values)):
        raise ValueError(f"{name} contains a repeated ground-set index")
    return sum(1 << i for i in values)


def restrict_pair(values, n, name):
    if not isinstance(values, list) or len(values) != 2:
        raise ValueError(f"{name} must contain one index list per matroid")
    return [subset(item, n, f"{name}[{i}]") for i, item in enumerate(values)]


def labels(mask):
    selected = []
    while mask:
        bit = mask & -mask
        selected.append(bit.bit_length() - 1)
        mask ^= bit
    return selected


def check(source):
    if not isinstance(source, dict):
        raise ValueError("input must be a JSON object")
    n = source.get("ground_size")
    if type(n) is not int or n < 0 or n % 2:
        raise ValueError("ground_size must be a nonnegative even integer")
    raw_matrices = source.get("matrices")
    if not isinstance(raw_matrices, list) or len(raw_matrices) != 2:
        raise ValueError("matrices must contain one binary matrix per matroid")
    matrices = [binary_rows(matrix, n) for matrix in raw_matrices]
    if any(len(rows) < n // 2 for rows in matrices):
        raise ValueError("each matrix needs at least ground_size/2 rows for self-duality")
    ground = (1 << n) - 1
    packing = subset(source.get("packing_side"), n, "packing_side")
    covering = ground ^ packing
    spanning = restrict_pair(source.get("spanning_sets"), n, "spanning_sets")
    independent = restrict_pair(source.get("contraction_sets"), n, "contraction_sets")
    if (spanning[0] | spanning[1]) & covering or spanning[0] & spanning[1]:
        raise ValueError("spanning_sets must be disjoint subsets of the packing side")
    if (independent[0] | independent[1]) != covering:
        raise ValueError("contraction_sets must cover exactly the covering side")

    union = 0
    results = []
    for i, (rows, s, t) in enumerate(zip(matrices, spanning, independent, strict=True)):
        total_rank = rank(rows, ground)
        if 2 * total_rank != n or any(
            (a & b).bit_count() % 2 for j, a in enumerate(rows) for b in rows[:j+1]
        ):
            raise ValueError(f"matrix {i} row space is not self-dual over F2")
        packing_rank = rank(rows, packing)
        if rank(rows, s) != packing_rank:
            raise ValueError(f"spanning_sets[{i}] does not span the packing restriction")
        if rank(rows, packing | t) - packing_rank != t.bit_count():
            raise ValueError(f"contraction_sets[{i}] is dependent after contracting the packing side")

        covering_span = covering ^ t
        full_span = s | covering_span
        result = ground ^ full_span
        if rank(rows, full_span) != total_rank or rank(rows, result) != result.bit_count():
            raise ArithmeticError("the complement construction failed its exact postcheck")
        union |= result
        results.append({
            "rank": total_rank,
            "packing_restriction_rank": packing_rank,
            "covering_contraction_rank": total_rank - packing_rank,
            "spanning_set_on_covering_restriction": labels(covering_span),
            "full_spanning_set": labels(full_span),
            "output_independent_set": labels(result),
        })

    if union != ground:
        raise ArithmeticError("the reconstructed independent sets fail to cover the ground set")
    return {"status": "verified-independent-cover", "field": "F2", "matroids": results,
            "ground_size": n, "packing_side": labels(packing), "covering_side": labels(covering)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        outcome = check(json.loads(args.input.read_text()))
    except (OSError, UnicodeError, ValueError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}))
        return 2
    print(json.dumps(outcome, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
