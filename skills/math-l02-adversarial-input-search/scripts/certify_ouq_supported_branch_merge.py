#!/usr/bin/env python3
"""Check one exact supported-branch OUQ merge over rational polyhedra.

The checker verifies a supplied, local merge of two positive-mass atoms that
share one active affine objective branch, one active affine constraint branch,
and one convex support cell.  It does not solve an OUQ program.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def rational(raw: Any, label: str) -> Q:
    if type(raw) is int:
        return Q(raw)
    if isinstance(raw, str):
        try:
            value = Q(raw)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{label} is not a rational number") from error
        if not raw or " " in raw:
            raise ValueError(f"{label} is not a canonical rational string")
        return value
    raise ValueError(f"{label} must be an integer or rational string")


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def vector(raw: Any, dimension: int | None, label: str) -> list[Q]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{label} must be a nonempty vector")
    if dimension is not None and len(raw) != dimension:
        raise ValueError(f"{label} has the wrong dimension")
    return [rational(value, f"{label}[{index}]") for index, value in enumerate(raw)]


def nonnegative_index(raw: Any, size: int, label: str) -> int:
    if type(raw) is not int or not 0 <= raw < size:
        raise ValueError(f"{label} must index an available item")
    return raw


def dot(left: list[Q], right: list[Q]) -> Q:
    return sum((a * b for a, b in zip(left, right)), Q())


def affine(raw: Any, dimension: int, label: str) -> tuple[list[Q], Q]:
    if not isinstance(raw, dict) or set(raw) != {"linear", "constant"}:
        raise ValueError(f"{label} must have linear and constant")
    return vector(raw["linear"], dimension, f"{label}.linear"), rational(raw["constant"], f"{label}.constant")


def affine_value(branch: tuple[list[Q], Q], point: list[Q]) -> Q:
    return dot(branch[0], point) + branch[1]


def polyhedron(raw: Any, dimension: int, label: str) -> tuple[list[list[Q]], list[Q]]:
    if not isinstance(raw, dict) or set(raw) != {"matrix", "bound"}:
        raise ValueError(f"{label} must have matrix and bound")
    if not isinstance(raw["matrix"], list) or not raw["matrix"]:
        raise ValueError(f"{label}.matrix must have at least one row")
    matrix = [vector(row, dimension, f"{label}.matrix[{index}]") for index, row in enumerate(raw["matrix"])]
    bound = vector(raw["bound"], len(matrix), f"{label}.bound")
    return matrix, bound


def violations(cell: tuple[list[list[Q]], list[Q]], point: list[Q]) -> list[dict[str, str | int]]:
    matrix, bound = cell
    result = []
    for index, (row, limit) in enumerate(zip(matrix, bound)):
        value = dot(row, point)
        if value > limit:
            result.append({"row": index, "left": show(value), "bound": show(limit)})
    return result


def parse_atom(raw: Any, dimension: int, label: str) -> tuple[Q, list[Q]]:
    if not isinstance(raw, dict) or set(raw) != {"weight", "point"}:
        raise ValueError(f"{label} must have weight and point")
    weight = rational(raw["weight"], f"{label}.weight")
    if weight <= 0:
        raise ValueError(f"{label}.weight must be strictly positive")
    return weight, vector(raw["point"], dimension, f"{label}.point")


def certificate(raw: Any) -> dict[str, Any]:
    required = {"support_cells", "objective_branches", "constraint_branches", "affine_equality",
                "left", "right", "objective_branch", "constraint_branch", "support_cell"}
    if not isinstance(raw, dict) or set(raw) != required:
        raise ValueError("input has an unexpected or missing top-level field")
    if not isinstance(raw["objective_branches"], list) or not raw["objective_branches"]:
        raise ValueError("objective_branches must be nonempty")
    first = raw["objective_branches"][0]
    if not isinstance(first, dict) or "linear" not in first or not isinstance(first["linear"], list):
        raise ValueError("objective_branches[0].linear is required")
    dimension = len(first["linear"])
    if dimension == 0:
        raise ValueError("the ambient dimension must be positive")
    objectives = [affine(item, dimension, f"objective_branches[{index}]")
                  for index, item in enumerate(raw["objective_branches"])]
    if not isinstance(raw["constraint_branches"], list) or not raw["constraint_branches"]:
        raise ValueError("constraint_branches must be nonempty")
    constraints = [affine(item, dimension, f"constraint_branches[{index}]")
                   for index, item in enumerate(raw["constraint_branches"])]
    if not isinstance(raw["support_cells"], list) or not raw["support_cells"]:
        raise ValueError("support_cells must be nonempty")
    cells = [polyhedron(item, dimension, f"support_cells[{index}]")
             for index, item in enumerate(raw["support_cells"])]
    equality_raw = raw["affine_equality"]
    if not isinstance(equality_raw, dict) or set(equality_raw) != {"matrix", "offset"}:
        raise ValueError("affine_equality must have matrix and offset")
    if not isinstance(equality_raw["matrix"], list) or not equality_raw["matrix"]:
        raise ValueError("affine_equality.matrix must be nonempty")
    equality_matrix = [vector(row, dimension, f"affine_equality.matrix[{index}]")
                       for index, row in enumerate(equality_raw["matrix"])]
    equality_offset = vector(equality_raw["offset"], len(equality_matrix), "affine_equality.offset")
    left_weight, left = parse_atom(raw["left"], dimension, "left")
    right_weight, right = parse_atom(raw["right"], dimension, "right")
    objective_index = nonnegative_index(raw["objective_branch"], len(objectives), "objective_branch")
    constraint_index = nonnegative_index(raw["constraint_branch"], len(constraints), "constraint_branch")
    cell_index = nonnegative_index(raw["support_cell"], len(cells), "support_cell")
    total = left_weight + right_weight
    barycenter = [(left_weight * a + right_weight * b) / total for a, b in zip(left, right)]
    cell = cells[cell_index]
    for name, point in (("left", left), ("right", right), ("barycenter", barycenter)):
        bad = violations(cell, point)
        if bad:
            raise ValueError(f"{name} point violates selected support cell: {bad}")
    objective_values = [[affine_value(branch, point) for branch in objectives]
                        for point in (left, right, barycenter)]
    constraint_values = [[affine_value(branch, point) for branch in constraints]
                         for point in (left, right, barycenter)]
    for label, values in (("left", objective_values[0]), ("right", objective_values[1])):
        if values[objective_index] != max(values):
            raise ValueError(f"objective branch is not active at {label}")
    for label, values in (("left", constraint_values[0]), ("right", constraint_values[1])):
        if values[constraint_index] != min(values):
            raise ValueError(f"constraint branch is not active at {label}")
    objective_before = left_weight * max(objective_values[0]) + right_weight * max(objective_values[1])
    objective_after = total * max(objective_values[2])
    constraint_before = left_weight * min(constraint_values[0]) + right_weight * min(constraint_values[1])
    constraint_after = total * min(constraint_values[2])
    h_values = [[dot(row, point) + offset for row, offset in zip(equality_matrix, equality_offset)]
                for point in (left, right, barycenter)]
    equality_before = [left_weight * a + right_weight * b for a, b in zip(h_values[0], h_values[1])]
    equality_after = [total * value for value in h_values[2]]
    if equality_before != equality_after:
        raise ArithmeticError("the supplied equality is not affine under the proposed merge")
    objective_gain = objective_after - objective_before
    constraint_change = constraint_after - constraint_before
    if objective_gain < 0 or constraint_change > 0:
        raise ArithmeticError("the branch directions do not certify the proposed merge")
    return {
        "status": "certified-supported-affine-branch-merge",
        "dimension": dimension,
        "selected_support_cell": cell_index,
        "selected_objective_branch": objective_index,
        "selected_constraint_branch": constraint_index,
        "merged_weight": show(total),
        "barycenter": [show(value) for value in barycenter],
        "objective_before": show(objective_before),
        "objective_after": show(objective_after),
        "objective_gain": show(objective_gain),
        "constraint_before": show(constraint_before),
        "constraint_after": show(constraint_after),
        "constraint_change": show(constraint_change),
        "affine_equality_before": [show(value) for value in equality_before],
        "affine_equality_after": [show(value) for value in equality_after],
        "scope": "One supplied pair of positive-mass atoms in one closed rational polyhedral support cell. No finite-reduction, optimizer, duality, or global OUQ claim is certified.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(arguments.input.read_text(encoding="utf-8"))), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
