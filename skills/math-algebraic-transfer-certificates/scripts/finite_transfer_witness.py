#!/usr/bin/env python3
"""Exact finite checks for algebraic-transfer data; no external packages."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _is_prime(value: int) -> bool:
    return value >= 2 and all(value % divisor for divisor in range(2, int(value**0.5) + 1))


def _rank(matrix: list[list[int]], prime: int) -> int:
    if not matrix:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    width = len(work[0])
    if any(len(row) != width for row in work):
        raise ValueError("matrix rows have different lengths")
    pivot_row = 0
    for column in range(width):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column], -1, prime)
        work[pivot_row] = [(inverse * value) % prime for value in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                factor = work[row][column]
                work[row] = [(value - factor * base) % prime for value, base in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def _matmul(left: list[list[int]], right: list[list[int]], prime: int) -> list[list[int]]:
    if not left or not right:
        raise ValueError("matrices must be nonempty")
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    if any(len(row) != len(left[0]) for row in left) or any(len(row) != len(right[0]) for row in right):
        raise ValueError("matrix rows have different lengths")
    return [[sum(left[row][index] * right[index][column] for index in range(len(right))) % prime for column in range(len(right[0]))] for row in range(len(left))]


def coefficient_witness(data: dict[str, Any]) -> dict[str, Any]:
    prime = data.get("prime")
    injection = data.get("injection")
    boundary = data.get("boundary")
    if not isinstance(prime, int) or not _is_prime(prime):
        raise ValueError("prime must be a prime integer")
    if not isinstance(injection, list) or not isinstance(boundary, list):
        raise ValueError("injection and boundary must be matrices")
    if not injection or not boundary or not injection[0] or not boundary[0]:
        raise ValueError("matrices must have positive dimensions")
    middle_dim = len(injection)
    if len(boundary[0]) != middle_dim:
        raise ValueError("boundary column count must equal injection row count")
    source_dim = len(injection[0])
    target_dim = len(boundary)
    product = _matmul(boundary, injection, prime)
    rank_i = _rank(injection, prime)
    rank_d = _rank(boundary, prime)
    exact = product == [[0] * source_dim for _ in range(target_dim)] and rank_i == source_dim and rank_d == target_dim and rank_i == middle_dim - rank_d
    if not exact:
        raise ValueError("maps do not present a short exact sequence over the submitted prime")
    return {"kind": "coefficient-exactness", "prime": prime, "dimensions": [source_dim, middle_dim, target_dim], "ranks": [rank_i, rank_d], "exact": True}


def norm_witness(data: dict[str, Any]) -> dict[str, Any]:
    prime = data.get("prime")
    contributors = data.get("contributors")
    distinguished = data.get("distinguished_norm_valuation")
    if not isinstance(prime, int) or not _is_prime(prime) or not isinstance(distinguished, int) or not isinstance(contributors, list):
        raise ValueError("prime, contributors, and distinguished_norm_valuation are required")
    residues: list[int] = []
    for item in contributors:
        if not isinstance(item, dict) or not isinstance(item.get("residue_degree"), int) or not isinstance(item.get("valuation"), int):
            raise ValueError("each contributor needs integer residue_degree and valuation")
        if item["residue_degree"] % prime:
            raise ValueError("a competing residue degree is nonzero modulo the coefficient prime")
        residues.append((item["residue_degree"] * item["valuation"]) % prime)
    if distinguished % prime == 0:
        raise ValueError("distinguished norm valuation vanishes modulo the coefficient prime")
    return {"kind": "norm-congruence", "prime": prime, "contributor_residues": residues, "distinguished_residue": distinguished % prime, "separated": True}


def _add(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple((x + y) % 2 for x, y in zip(left, right))  # type: ignore[return-value]


def _convolve(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    output = [0, 0, 0]
    for first, first_value in enumerate(left):
        for second, second_value in enumerate(right):
            output[(first + second) % 3] ^= first_value & second_value
    return tuple(output)  # type: ignore[return-value]


def _matrix_product(left: list[list[tuple[int, int, int]]], right: list[list[tuple[int, int, int]]]) -> list[list[tuple[int, int, int]]]:
    return [[_add(_add(_convolve(left[row][0], right[0][column]), _convolve(left[row][1], right[1][column])), _convolve(left[row][2], right[2][column])) for column in range(3)] for row in range(3)]


def _j(index: int, group_element: int) -> list[list[tuple[int, int, int]]]:
    one = (1, 0, 0)
    group = tuple(1 if power == group_element else 0 for power in range(3))
    zero = (0, 0, 0)
    return [[group if row == column == index else one if row == column else zero for column in range(3)] for row in range(3)]


def envelope_witness() -> dict[str, Any]:
    for first in range(3):
        for second in range(3):
            for index in (0, 1):
                if _matrix_product(_j(index, first), _j(index, second)) != _j(index, (first + second) % 3):
                    raise AssertionError("group-homomorphism identity failed")
            if _matrix_product(_j(0, first), _j(1, second)) != _matrix_product(_j(1, second), _j(0, first)):
                raise AssertionError("orthogonal images failed to commute")
            expected = _j(0, first)
            expected[1][1] = _j(1, first)[1][1]
            if _matrix_product(_j(0, first), _j(1, first)) != expected:
                raise AssertionError("orthogonal-sum identity failed")
    return {"kind": "finite-idempotent-envelope", "field": "F_2", "group": "C_3", "pairs_checked": 9, "identities": ["homomorphism", "commutation", "orthogonal-sum"]}


def self_test() -> dict[str, Any]:
    coefficient = coefficient_witness({"prime": 5, "injection": [[1], [0]], "boundary": [[0, 1]]})
    norm = norm_witness({"prime": 5, "contributors": [{"residue_degree": 5, "valuation": 2}, {"residue_degree": 10, "valuation": -3}], "distinguished_norm_valuation": 1})
    rejected = 0
    for function, data in ((coefficient_witness, {"prime": 5, "injection": [[0], [0]], "boundary": [[0, 1]]}), (norm_witness, {"prime": 5, "contributors": [{"residue_degree": 1, "valuation": 1}], "distinguished_norm_valuation": 1})):
        try:
            function(data)
        except ValueError:
            rejected += 1
    if rejected != 2:
        raise AssertionError("negative witnesses were accepted")
    return {"envelope": envelope_witness(), "coefficient": coefficient, "norm": norm, "negative_cases_rejected": rejected}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group(required=True)
    choices.add_argument("--envelope", action="store_true")
    choices.add_argument("--coefficient", type=Path)
    choices.add_argument("--norm", type=Path)
    choices.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.envelope:
        result = envelope_witness()
    elif args.coefficient:
        result = coefficient_witness(json.loads(args.coefficient.read_text(encoding="utf-8")))
    elif args.norm:
        result = norm_witness(json.loads(args.norm.read_text(encoding="utf-8")))
    else:
        result = self_test()
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
