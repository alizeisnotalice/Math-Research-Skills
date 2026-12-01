#!/usr/bin/env python3
"""Exact rational certificates for a finite matrix Carleson tree."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import sys
from typing import Any


class InputError(ValueError):
    pass


Matrix = list[list[Fraction]]


def q(value: Any, where: str) -> Fraction:
    if isinstance(value, bool):
        raise InputError(f"{where}: booleans are not rational scalars")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise InputError(f"{where}: expected an integer or rational string") from exc


def matrix(raw: Any, n: int, where: str) -> Matrix:
    if not isinstance(raw, list) or len(raw) != n:
        raise InputError(f"{where}: expected a {n} by {n} matrix")
    out: Matrix = []
    for i, row in enumerate(raw):
        if not isinstance(row, list) or len(row) != n:
            raise InputError(f"{where}[{i}]: expected {n} entries")
        out.append([q(x, f"{where}[{i}][{j}]") for j, x in enumerate(row)])
    return out


def zero(n: int) -> Matrix:
    return [[Fraction(0) for _ in range(n)] for _ in range(n)]


def add(left: Matrix, right: Matrix) -> Matrix:
    return [[x + y for x, y in zip(a, b)] for a, b in zip(left, right)]


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return [[x - y for x, y in zip(a, b)] for a, b in zip(left, right)]


def scale(c: Fraction, mat: Matrix) -> Matrix:
    return [[c * x for x in row] for row in mat]


def multiply(left: Matrix, right: Matrix) -> Matrix:
    size = len(left)
    return [
        [sum((left[i][k] * right[k][j] for k in range(size)), Fraction(0)) for j in range(size)]
        for i in range(size)
    ]


def is_symmetric(mat: Matrix) -> bool:
    return all(mat[i][j] == mat[j][i] for i in range(len(mat)) for j in range(i))


def determinant(mat: Matrix) -> Fraction:
    """Exact Gaussian elimination; the input is copied before elimination."""
    work = [row[:] for row in mat]
    sign = Fraction(1)
    result = Fraction(1)
    for col in range(len(work)):
        pivot = next((row for row in range(col, len(work)) if work[row][col] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            sign = -sign
        pivot_value = work[col][col]
        result *= pivot_value
        for row in range(col + 1, len(work)):
            if work[row][col] == 0:
                continue
            factor = work[row][col] / pivot_value
            for k in range(col + 1, len(work)):
                work[row][k] -= factor * work[col][k]
    return sign * result


def principal_minor_witness(mat: Matrix) -> tuple[bool, str | None]:
    """Exact PSD decision by symmetric Schur elimination, with a minor witness."""
    if not is_symmetric(mat):
        return False, "not symmetric"
    original = [row[:] for row in mat]
    work = [row[:] for row in mat]
    active = list(range(len(mat)))
    eliminated: list[int] = []
    while active:
        negative = next((i for i in range(len(active)) if work[i][i] < 0), None)
        if negative is not None:
            return negative_principal_minor(original, eliminated + [active[negative]])
        pivot = next((i for i in range(len(active)) if work[i][i] > 0), None)
        if pivot is None:
            pair = next(
                (
                    (i, j)
                    for i in range(len(active))
                    for j in range(i + 1, len(active))
                    if work[i][j] != 0
                ),
                None,
            )
            if pair is None:
                return True, None
            i, j = pair
            return negative_principal_minor(original, eliminated + [active[i], active[j]])
        pivot_value = work[pivot][pivot]
        remaining = [i for i in range(len(active)) if i != pivot]
        work = [
            [
                work[i][j] - work[i][pivot] * work[pivot][j] / pivot_value
                for j in remaining
            ]
            for i in remaining
        ]
        eliminated.append(active[pivot])
        active = [active[i] for i in remaining]
    return True, None


def negative_principal_minor(original: Matrix, indices: list[int]) -> tuple[bool, str]:
    unique = sorted(indices)
    minor = [[original[i][j] for j in unique] for i in unique]
    value = determinant(minor)
    if value >= 0:
        raise AssertionError("Schur-elimination witness did not reconstruct a negative minor")
    shown = ",".join(str(i) for i in unique)
    return False, f"negative principal minor on indices [{shown}]: {value}"


def parse_tree(data: dict[str, Any]) -> tuple[int, Fraction, Fraction, dict[str, Matrix], dict[str, str | None], dict[str, list[str]], dict[str, Matrix]]:
    if not isinstance(data.get("dimension"), int) or isinstance(data["dimension"], bool):
        raise InputError("dimension: expected an integer")
    n = data["dimension"]
    if n < 1:
        raise InputError("dimension: must be positive")
    a = q(data.get("A"), "A")
    b = q(data.get("B"), "B")
    if a < 0 or b < 0:
        raise InputError("A and B must be nonnegative")
    raw_nodes = data.get("nodes")
    if not isinstance(raw_nodes, list) or not raw_nodes:
        raise InputError("nodes: expected a nonempty list")

    tilde: dict[str, Matrix] = {}
    parents: dict[str, str | None] = {}
    order: list[str] = []
    for position, raw in enumerate(raw_nodes):
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"]:
            raise InputError(f"nodes[{position}].id: expected a nonempty string")
        node_id = raw["id"]
        if node_id in tilde:
            raise InputError(f"nodes: duplicate id {node_id!r}")
        parent = raw.get("parent")
        if parent is not None and (not isinstance(parent, str) or not parent):
            raise InputError(f"nodes[{position}].parent: expected a node id or null")
        tilde[node_id] = matrix(raw.get("a_tilde"), n, f"nodes[{position}].a_tilde")
        parents[node_id] = parent
        order.append(node_id)
    roots = [node_id for node_id in order if parents[node_id] is None]
    if len(roots) != 1:
        raise InputError("nodes: exactly one root with parent null is required")
    root = roots[0]
    children = {node_id: [] for node_id in order}
    for node_id in order:
        parent = parents[node_id]
        if parent is not None:
            if parent not in children:
                raise InputError(f"node {node_id!r}: parent {parent!r} does not exist")
            if parent == node_id:
                raise InputError(f"node {node_id!r}: self-parenting is not allowed")
            children[parent].append(node_id)

    # Parent chains must reach the sole root; this rejects disconnected cycles.
    for node_id in order:
        seen: set[str] = set()
        cursor: str | None = node_id
        while cursor is not None:
            if cursor in seen:
                raise InputError(f"nodes: cycle through {cursor!r}")
            seen.add(cursor)
            cursor = parents[cursor]
        if root not in seen:
            raise InputError(f"node {node_id!r}: does not connect to root {root!r}")

    raw_weights = data.get("leaf_weights")
    if not isinstance(raw_weights, dict):
        raise InputError("leaf_weights: expected an object keyed by childless node IDs")
    leaves = {node_id for node_id in order if not children[node_id]}
    if set(raw_weights) != leaves:
        raise InputError("leaf_weights keys must be exactly the childless node IDs")
    weights = {node_id: matrix(raw_weights[node_id], n, f"leaf_weights.{node_id}") for node_id in leaves}
    for node_id, mat in tilde.items():
        ok, witness = principal_minor_witness(mat)
        if not ok:
            raise InputError(f"a_tilde for {node_id!r}: not PSD ({witness})")
    for node_id, mat in weights.items():
        ok, witness = principal_minor_witness(mat)
        if not ok:
            raise InputError(f"leaf weight for {node_id!r}: not PSD ({witness})")
    return n, a, b, tilde, parents, children, weights


def certify(data: dict[str, Any]) -> dict[str, Any]:
    n, a, b, tilde, parents, children, weights = parse_tree(data)
    root = next(node_id for node_id, parent in parents.items() if parent is None)

    def leaves_below(node_id: str) -> list[str]:
        if not children[node_id]:
            return [node_id]
        result: list[str] = []
        for child in children[node_id]:
            result.extend(leaves_below(child))
        return result

    def nodes_below(node_id: str) -> list[str]:
        result = [node_id]
        for child in children[node_id]:
            result.extend(nodes_below(child))
        return result

    leaf_sets = {node_id: leaves_below(node_id) for node_id in parents}
    node_sets = {node_id: nodes_below(node_id) for node_id in parents}
    w_of = {
        node_id: sum_matrices([weights[leaf] for leaf in leaf_sets[node_id]], n)
        for node_id in parents
    }

    carleson: list[dict[str, Any]] = []
    failed_nodes: list[str] = []
    for node_id in parents:
        lhs = sum_matrices(
            [multiply(multiply(w_of[descendant], tilde[descendant]), w_of[descendant]) for descendant in node_sets[node_id]],
            n,
        )
        residual = subtract(scale(b, w_of[node_id]), lhs)
        passed, witness = principal_minor_witness(residual)
        carleson.append({"node": node_id, "passed": passed, "witness": witness})
        if not passed:
            failed_nodes.append(node_id)

    ordered_leaves = leaf_sets[root]
    block_n = len(ordered_leaves) * n
    direct_residual = zero(block_n)
    for leaf_index, leaf in enumerate(ordered_leaves):
        put_block(direct_residual, leaf_index, leaf_index, scale(a, weights[leaf]), n, add_to=True)
    for node_id in parents:
        contained = leaf_sets[node_id]
        for left_leaf in contained:
            for right_leaf in contained:
                contribution = multiply(multiply(weights[left_leaf], tilde[node_id]), weights[right_leaf])
                put_block(
                    direct_residual,
                    ordered_leaves.index(left_leaf),
                    ordered_leaves.index(right_leaf),
                    scale(Fraction(-1), contribution),
                    n,
                    add_to=True,
                )
    direct_passed, direct_witness = principal_minor_witness(direct_residual)
    carleson_passed = not failed_nodes
    return {
        "schema": "finite-matrix-carleson-certificate/v1",
        "exact_arithmetic": "fractions.Fraction; PSD checked by symmetric Schur elimination with negative principal-minor witnesses",
        "scope": "direct finite rational algebra on the supplied rooted atomic tree; not an analytic theorem transfer",
        "root": root,
        "dimension": n,
        "leaf_ids": ordered_leaves,
        "block_dimension": block_n,
        "A": str(a),
        "B": str(b),
        "carleson_tests_passed": carleson_passed,
        "carleson_tests": carleson,
        "failing_carleson_nodes": failed_nodes,
        "direct_embedding_passed": direct_passed,
        "direct_embedding_witness": direct_witness,
        "accepted": carleson_passed and direct_passed,
    }


def sum_matrices(mats: list[Matrix], n: int) -> Matrix:
    answer = zero(n)
    for mat in mats:
        answer = add(answer, mat)
    return answer


def put_block(target: Matrix, block_row: int, block_col: int, block: Matrix, n: int, *, add_to: bool) -> None:
    for i in range(n):
        for j in range(n):
            row, col = block_row * n + i, block_col * n + j
            target[row][col] = target[row][col] + block[i][j] if add_to else block[i][j]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="finite-tree JSON input")
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise InputError("top-level JSON must be an object")
        report = certify(data)
    except (OSError, json.JSONDecodeError, InputError) as exc:
        print(json.dumps({"accepted": False, "input_error": str(exc)}, indent=2), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
