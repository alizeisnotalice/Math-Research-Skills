#!/usr/bin/env python3
"""Exact finite certificates for cohomological transfer interfaces."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def reject(message: str) -> None:
    print(f"REJECT: {message}", file=sys.stderr)
    raise SystemExit(2)


def dimensions(raw: object, name: str) -> list[int]:
    if not isinstance(raw, list) or not raw or any(not isinstance(n, int) or n < 0 for n in raw):
        reject(f"{name} must be a nonempty list of nonnegative integers")
    return raw


def q_matrix(raw: object, rows: int, columns: int, name: str) -> list[list[Fraction]]:
    if not isinstance(raw, list) or len(raw) != rows or any(not isinstance(row, list) or len(row) != columns for row in raw):
        reject(f"{name} must have shape {rows}x{columns}")
    try:
        return [[Fraction(str(x)) for x in row] for row in raw]
    except (ValueError, ZeroDivisionError) as error:
        reject(f"{name}: {error}")


def f2_matrix(raw: object, rows: int, columns: int, name: str) -> list[list[int]]:
    if not isinstance(raw, list) or len(raw) != rows or any(not isinstance(row, list) or len(row) != columns for row in raw):
        reject(f"{name} must have shape {rows}x{columns}")
    try:
        return [[int(x) % 2 for x in row] for row in raw]
    except (TypeError, ValueError) as error:
        reject(f"{name}: {error}")


def zero(rows: int, columns: int) -> list[list[Fraction]]:
    return [[Fraction() for _ in range(columns)] for _ in range(rows)]


def product(left: list[list[Fraction]], right: list[list[Fraction]]) -> list[list[Fraction]]:
    if not left or not right:
        return zero(len(left), len(right[0]) if right else 0)
    if len(left[0]) != len(right):
        reject("incompatible matrix product")
    return [[sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction()) for j in range(len(right[0]))] for i in range(len(left))]


def rank_q(matrix: list[list[Fraction]]) -> int:
    work = [row[:] for row in matrix]
    if not work:
        return 0
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((r for r in range(pivot_row, len(work)) if work[r][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [x / scale for x in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [x - scale * y for x, y in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def rank_f2(matrix: list[list[int]]) -> int:
    work = [row[:] for row in matrix]
    if not work:
        return 0
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((r for r in range(pivot_row, len(work)) if work[r][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                work[row] = [x ^ y for x, y in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def q_complex(raw: object, name: str) -> tuple[list[int], dict[int, list[list[Fraction]]]]:
    if not isinstance(raw, dict):
        reject(f"{name} must be an object")
    dims = dimensions(raw.get("chain_dimensions"), f"{name}.chain_dimensions")
    supplied = raw.get("differentials", {})
    if not isinstance(supplied, dict):
        reject(f"{name}.differentials must be an object")
    diffs: dict[int, list[list[Fraction]]] = {}
    for degree in range(1, len(dims)):
        raw_matrix = supplied.get(str(degree), zero(dims[degree - 1], dims[degree]))
        diffs[degree] = q_matrix(raw_matrix, dims[degree - 1], dims[degree], f"{name}.d_{degree}")
    for degree in range(2, len(dims)):
        if product(diffs[degree - 1], diffs[degree]) != zero(dims[degree - 2], dims[degree]):
            reject(f"{name}: d_{degree - 1} d_{degree} is nonzero")
    return dims, diffs


def pick(raw: object, dim: int, name: str) -> list[int]:
    if not isinstance(raw, list) or any(not isinstance(i, int) or not 0 <= i < dim for i in raw):
        reject(f"{name} has an invalid basis index")
    if len(set(raw)) != len(raw):
        reject(f"{name} repeats a basis index")
    return raw


def restricted(matrix: list[list[Fraction]], target: list[int], source: list[int]) -> list[list[Fraction]]:
    return [[matrix[row][column] for column in source] for row in target]


def closed(diffs: dict[int, list[list[Fraction]]], picks: dict[int, list[int]], name: str) -> None:
    for degree, differential in diffs.items():
        target = set(picks[degree - 1])
        for column in picks[degree]:
            if any(differential[row][column] for row in range(len(differential)) if row not in target):
                reject(f"{name} is not closed under d_{degree}")


def homology(dims: list[int], diffs: dict[int, list[list[Fraction]]], picks: dict[int, list[int]]) -> list[int]:
    answer = []
    for degree in range(len(dims)):
        outgoing = rank_q(restricted(diffs[degree], picks[degree - 1], picks[degree])) if degree else 0
        incoming = rank_q(restricted(diffs[degree + 1], picks[degree], picks[degree + 1])) if degree + 1 < len(dims) else 0
        answer.append(len(picks[degree]) - outgoing - incoming)
    return answer


def mayer_vietoris(data: dict) -> dict:
    dims, diffs = q_complex(data.get("complex"), "complex")
    cover = data.get("cover")
    if not isinstance(cover, dict) or not isinstance(cover.get("a"), dict) or not isinstance(cover.get("b"), dict):
        reject("cover must contain basis-index objects a and b")
    a = {d: pick(cover["a"].get(str(d), []), dims[d], f"cover.a[{d}]") for d in range(len(dims))}
    b = {d: pick(cover["b"].get(str(d), []), dims[d], f"cover.b[{d}]") for d in range(len(dims))}
    for degree, dim in enumerate(dims):
        if set(a[degree]) | set(b[degree]) != set(range(dim)):
            reject(f"cover does not span C_{degree}")
    closed(diffs, a, "A")
    closed(diffs, b, "B")
    intersection = {d: sorted(set(a[d]) & set(b[d])) for d in range(len(dims))}
    closed(diffs, intersection, "A intersection B")
    ambient = {d: list(range(dim)) for d, dim in enumerate(dims)}
    def euler(picks: dict[int, list[int]]) -> int:
        return sum((-1) ** degree * len(picks[degree]) for degree in range(len(dims)))
    if euler(ambient) != euler(a) + euler(b) - euler(intersection):
        reject("Euler inclusion-exclusion failed")
    return {
        "mode": "mayer-vietoris-q",
        "status": "PASS",
        "homology_dimensions": {
            "A": homology(dims, diffs, a),
            "B": homology(dims, diffs, b),
            "intersection": homology(dims, diffs, intersection),
            "union": homology(dims, diffs, ambient),
        },
    }


def coboundary_f2(data: dict) -> dict:
    dims = dimensions(data.get("cochain_dimensions"), "cochain_dimensions")
    supplied = data.get("coboundaries", {})
    if not isinstance(supplied, dict):
        reject("coboundaries must be an object")
    delta: dict[int, list[list[int]]] = {}
    for degree in range(len(dims) - 1):
        default = [[0] * dims[degree] for _ in range(dims[degree + 1])]
        delta[degree] = f2_matrix(supplied.get(str(degree), default), dims[degree + 1], dims[degree], f"delta_{degree}")
    for degree in range(1, len(dims) - 1):
        composite = [
            [sum(delta[degree][i][k] * delta[degree - 1][k][j] for k in range(dims[degree])) % 2 for j in range(dims[degree - 1])]
            for i in range(dims[degree + 1])
        ]
        if any(any(row) for row in composite):
            reject(f"delta_{degree} delta_{degree - 1} is nonzero over F2")
    ranks = {degree: rank_f2(matrix) for degree, matrix in delta.items()}
    h = [dims[degree] - ranks.get(degree, 0) - ranks.get(degree - 1, 0) for degree in range(len(dims))]
    requested = data.get("require_vanishing_degrees", [])
    if not isinstance(requested, list) or any(not isinstance(d, int) or not 0 <= d < len(dims) for d in requested):
        reject("require_vanishing_degrees has an invalid degree")
    for degree in requested:
        if h[degree] != 0:
            reject(f"H^{degree} has dimension {h[degree]}, not zero")
    return {"mode": "coboundary-f2", "status": "PASS", "cohomology_dimensions": h, "coboundary_ranks": ranks}


def boundary_map(data: dict) -> dict:
    source_dims, source_d = q_complex(data.get("source"), "source")
    target_dims, target_d = q_complex(data.get("target"), "target")
    if len(source_dims) != len(target_dims):
        reject("source and target must have the same displayed degree range")
    raw_maps = data.get("maps")
    if not isinstance(raw_maps, dict):
        reject("maps must be an object")
    maps = {d: q_matrix(raw_maps.get(str(d)), target_dims[d], source_dims[d], f"map_{d}") for d in range(len(source_dims))}
    for degree in range(1, len(source_dims)):
        if product(target_d[degree], maps[degree]) != product(maps[degree - 1], source_d[degree]):
            reject(f"map is not a chain map in degree {degree}")
    pairs = data.get("fixed_boundary_pairs", [])
    if not isinstance(pairs, list):
        reject("fixed_boundary_pairs must be a list")
    for pair in pairs:
        if not isinstance(pair, dict):
            reject("each fixed boundary pair must be an object")
        degree, source_index, target_index = pair.get("degree"), pair.get("source"), pair.get("target")
        if not all(isinstance(x, int) for x in (degree, source_index, target_index)) or not 0 <= degree < len(source_dims) or not 0 <= source_index < source_dims[degree] or not 0 <= target_index < target_dims[degree]:
            reject("fixed boundary pair has an invalid index")
        expected = [Fraction(int(row == target_index)) for row in range(target_dims[degree])]
        if [maps[degree][row][source_index] for row in range(target_dims[degree])] != expected:
            reject(f"fixed boundary basis vector failed in degree {degree}")
    return {"mode": "boundary-preserving-chain-map-q", "status": "PASS", "checked_fixed_boundary_pairs": len(pairs)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Check exact finite Mayer--Vietoris, F2 coboundary, or boundary-preserving chain-map data.")
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.certificate.read_text())
    except (OSError, json.JSONDecodeError) as error:
        reject(str(error))
    if not isinstance(data, dict):
        reject("certificate root must be an object")
    if data.get("mode") == "mayer-vietoris-q":
        result = mayer_vietoris(data)
    elif data.get("mode") == "coboundary-f2":
        result = coboundary_f2(data)
    elif data.get("mode") == "boundary-preserving-chain-map-q":
        result = boundary_map(data)
    else:
        reject("mode must be mayer-vietoris-q, coboundary-f2, or boundary-preserving-chain-map-q")
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
