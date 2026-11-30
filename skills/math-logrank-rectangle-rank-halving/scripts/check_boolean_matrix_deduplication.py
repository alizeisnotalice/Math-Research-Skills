#!/usr/bin/env python3
"""Certify the duplicate-row/column reduction in Cogentic Proposition A.3."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


def exact_rank(rows: list[list[int]]) -> int:
    """Return real rank by rational Gauss--Jordan elimination."""
    if not rows or not rows[0]:
        return 0
    work = [[Fraction(entry) for entry in row] for row in rows]
    pivot_row = 0
    for column in range(len(work[0])):
        source = next((i for i in range(pivot_row, len(work)) if work[i][column]), None)
        if source is None:
            continue
        work[pivot_row], work[source] = work[source], work[pivot_row]
        pivot = work[pivot_row][column]
        work[pivot_row] = [entry / pivot for entry in work[pivot_row]]
        for i in range(len(work)):
            if i != pivot_row and work[i][column]:
                scale = work[i][column]
                work[i] = [entry - scale * basis for entry, basis in zip(work[i], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def independent_columns(rows: list[list[int]]) -> list[int]:
    """Choose a greedy column basis, with exact rank comparisons."""
    basis: list[int] = []
    rank = 0
    for column in range(len(rows[0])):
        proposal = basis + [column]
        proposed_rank = exact_rank([[row[j] for j in proposal] for row in rows])
        if proposed_rank > rank:
            basis, rank = proposal, proposed_rank
    return basis


def representatives(vectors: list[tuple[int, ...]]) -> tuple[list[int], list[int]]:
    """Return first-occurrence representatives and class number for every vector."""
    seen: dict[tuple[int, ...], int] = {}
    reps: list[int] = []
    classes: list[int] = []
    for index, vector in enumerate(vectors):
        if vector not in seen:
            seen[vector] = len(reps)
            reps.append(index)
        classes.append(seen[vector])
    return reps, classes


def validate_rows(payload: object) -> list[list[int]]:
    if not isinstance(payload, dict) or set(payload) != {"rows"}:
        raise ValueError("input must be an object with exactly one field: rows")
    rows = payload["rows"]
    if not isinstance(rows, list) or not rows or not all(isinstance(row, list) and row for row in rows):
        raise ValueError("rows must be a nonempty rectangular Boolean matrix")
    width = len(rows[0])
    if any(len(row) != width or any(type(entry) is not int or entry not in (0, 1) for entry in row) for row in rows):
        raise ValueError("rows must be a rectangular Boolean matrix")
    return rows


def certify(rows: list[list[int]]) -> dict:
    row_vectors = [tuple(row) for row in rows]
    column_vectors = [tuple(row[column] for row in rows) for column in range(len(rows[0]))]
    row_reps, row_classes = representatives(row_vectors)
    column_reps, column_classes = representatives(column_vectors)
    quotient = [[rows[i][j] for j in column_reps] for i in row_reps]
    rank = exact_rank(rows)
    quotient_rank = exact_rank(quotient)
    column_basis = independent_columns(rows)
    row_basis = independent_columns([list(column) for column in column_vectors])
    row_signatures = [tuple(row[j] for j in column_basis) for row in rows]
    column_signatures = [tuple(rows[i][j] for i in row_basis) for j in range(len(rows[0]))]
    distinct_rows = len(row_reps)
    distinct_columns = len(column_reps)
    if quotient_rank != rank:
        raise AssertionError("deduplication changed exact real rank")
    if len(set(row_signatures)) != distinct_rows or len(set(column_signatures)) != distinct_columns:
        raise AssertionError("an exact basis did not distinguish the retained Boolean types")
    return {
        "input_shape": [len(rows), len(rows[0])],
        "input_real_rank_exact": rank,
        "row_representatives": row_reps,
        "column_representatives": column_reps,
        "row_class_of_input_row": row_classes,
        "column_class_of_input_column": column_classes,
        "quotient_rows": quotient,
        "quotient_shape": [distinct_rows, distinct_columns],
        "quotient_real_rank_exact": quotient_rank,
        "rank_preserved": True,
        "independent_column_witness": column_basis,
        "independent_row_witness": row_basis,
        "distinct_row_count": distinct_rows,
        "distinct_column_count": distinct_columns,
        "distinct_rows_at_most_two_to_rank": distinct_rows <= 2**rank,
        "distinct_columns_at_most_two_to_rank": distinct_columns <= 2**rank,
        "scope": (
            "Exact finite duplicate-type quotient. It certifies rank and the 2^rank size bound; "
            "it does not compute communication complexity, rectangle covers, or a monochromatic rectangle."
        ),
    }


def self_test() -> dict[str, int]:
    """Exhaustively test all Boolean matrices up to 3 by 3 in the listed shapes."""
    checked = 0
    for height, width in ((2, 2), (2, 3), (3, 2), (3, 3)):
        for bits in itertools.product((0, 1), repeat=height * width):
            rows = [list(bits[i * width : (i + 1) * width]) for i in range(height)]
            result = certify(rows)
            if not (
                result["rank_preserved"]
                and result["distinct_rows_at_most_two_to_rank"]
                and result["distinct_columns_at_most_two_to_rank"]
            ):
                raise AssertionError("a finite Boolean matrix failed the quotient certificate")
            checked += 1
    return {"boolean_matrices_checked": checked, "shapes_checked": 4}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, help="JSON object containing a Boolean matrix in rows")
    parser.add_argument("--self-test", action="store_true", help="enumerate all matrices in four shapes through 3 by 3")
    args = parser.parse_args()
    if args.self_test == (args.input is not None):
        parser.error("supply exactly one of an input JSON file or --self-test")
    try:
        output: object = self_test() if args.self_test else certify(validate_rows(json.loads(args.input.read_text(encoding="utf-8"))))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
