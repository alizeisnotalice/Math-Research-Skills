#!/usr/bin/env python3
"""Exact coordinate-projection checks for a finite inverse system over Q."""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value: object) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError("matrix entries must be integers or rational strings")
    return Fraction(value)


def rank(rows: list[list[Fraction]]) -> int:
    matrix = [row[:] for row in rows]
    width = len(matrix[0]) if matrix else 0
    pivot_row = 0
    for column in range(width):
        source = next((i for i in range(pivot_row, len(matrix)) if matrix[i][column]), None)
        if source is None:
            continue
        matrix[pivot_row], matrix[source] = matrix[source], matrix[pivot_row]
        pivot = matrix[pivot_row]
        for index in range(pivot_row + 1, len(matrix)):
            if (entry := matrix[index][column]):
                factor = entry / pivot[column]
                matrix[index] = [x - factor * y for x, y in zip(matrix[index], pivot, strict=True)]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return pivot_row


def compose(left, right, output_width):
    return [
        [
            sum((entry * right[index][column] for index, entry in enumerate(row)), Fraction())
            for column in range(output_width)
        ]
        for row in left
    ]


def parse(path: Path) -> tuple[list[int], list[list[list[Fraction]]], bool]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) - {"dimensions", "maps", "require_surjective"}:
        raise ValueError("input only permits dimensions, maps, and require_surjective")
    dimensions = data.get("dimensions")
    maps = data.get("maps")
    if (not isinstance(dimensions, list) or not dimensions or
            any(type(dimension) is not int or dimension < 0 for dimension in dimensions)):
        raise ValueError("dimensions must be a nonempty list of nonnegative integers")
    if not isinstance(maps, list) or len(maps) != len(dimensions) - 1:
        raise ValueError("maps must have one matrix for every adjacent pair")
    matrices = []
    for index, raw in enumerate(maps):
        rows, columns = dimensions[index], dimensions[index + 1]
        if not isinstance(raw, list) or len(raw) != rows or any(not isinstance(row, list) or len(row) != columns for row in raw):
            raise ValueError(f"map {index} must be a {rows} by {columns} matrix from D_{index + 1} to D_{index}")
        matrices.append([[rational(entry) for entry in row] for row in raw])
    require_surjective = data.get("require_surjective", False)
    if type(require_surjective) is not bool:
        raise ValueError("require_surjective must be Boolean")
    return dimensions, matrices, require_surjective


def main(path: str) -> int:
    dimensions, maps, require_surjective = parse(Path(path))
    map_ranks = [rank(matrix) for matrix in maps]
    if require_surjective and any(value != dimensions[index] for index, value in enumerate(map_ranks)):
        raise ValueError("an adjacent transition map is not surjective")
    last = dimensions[-1]
    projection = [[Fraction(i == j) for j in range(last)] for i in range(last)]
    reversed_ranks = [last]
    for matrix in reversed(maps):
        projection = compose(matrix, projection, last)
        reversed_ranks.append(rank(projection))
    projection_ranks = list(reversed(reversed_ranks))
    result = {
        "valid": True,
        "field": "Q",
        "dimensions": dimensions,
        "map_ranks": map_ranks,
        "inverse_limit_dimension": last,
        "projection_ranks": projection_ranks,
        "all_coordinate_projections_surjective": all(rank == dimension for rank, dimension in zip(projection_ranks, dimensions)),
    }
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1]))
    except (IndexError, KeyError, TypeError, ValueError, ZeroDivisionError, json.JSONDecodeError, OSError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2)
