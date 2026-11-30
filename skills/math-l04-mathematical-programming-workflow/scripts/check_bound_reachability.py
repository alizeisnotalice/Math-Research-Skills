#!/usr/bin/env python3
"""Certify finite-box lower or upper reachability for a bounded integer MIP.

The check implements the finite exact part of Theorem 1 in Wang--Chen--Dai,
arXiv:2607.10767v1. It enumerates a supplied bounded integer box and is
therefore a certificate for small models, not a MIP solver.
"""

from __future__ import annotations

import argparse
from itertools import product
import json
from pathlib import Path


def integer(value, label):
    if type(value) is not int:
        raise ValueError(f"{label} must be an integer")
    return value


def dot(row, vector):
    return sum(a * x for a, x in zip(row, vector))


def parse(document):
    required = {"A", "b", "lower", "upper", "objective", "variable", "bound"}
    if set(document) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    lower = [integer(value, "lower") for value in document["lower"]]
    upper = [integer(value, "upper") for value in document["upper"]]
    n = len(lower)
    if not n or len(upper) != n or any(lo > hi for lo, hi in zip(lower, upper)):
        raise ValueError("lower and upper must have the same positive length with lower <= upper")
    matrix = document["A"]
    rhs = document["b"]
    objective = document["objective"]
    if (not isinstance(matrix, list) or not matrix or len(rhs) != len(matrix)
            or len(objective) != n or any(not isinstance(row, list) or len(row) != n for row in matrix)):
        raise ValueError("matrix, right side, and objective dimensions do not agree")
    matrix = [[integer(value, "A") for value in row] for row in matrix]
    rhs = [integer(value, "b") for value in rhs]
    objective = [integer(value, "objective") for value in objective]
    target = integer(document["variable"], "variable")
    if target < 0 or target >= n:
        raise ValueError("variable is outside the model")
    bound = document["bound"]
    if bound not in {"lower", "upper"}:
        raise ValueError("bound must be lower or upper")
    states = 1
    for lo, hi in zip(lower, upper):
        states *= hi - lo + 1
    if states > 200_000:
        raise ValueError("finite enumeration exceeds 200000 integer-box states")
    return matrix, rhs, lower, upper, objective, target, bound, states


def check(document):
    matrix, rhs, lower, upper, objective, target, bound, states = parse(document)
    feasible = [
        point for point in product(*(range(lo, hi + 1) for lo, hi in zip(lower, upper)))
        if all(dot(row, point) <= limit for row, limit in zip(matrix, rhs))
    ]
    if not feasible:
        raise ValueError("model has no feasible integer point")
    fixed_value = lower[target] if bound == "lower" else upper[target]
    signs = (lambda coefficient: coefficient < 0) if bound == "lower" else (lambda coefficient: coefficient > 0)
    rows = []
    for row_index, (row, limit) in enumerate(zip(matrix, rhs)):
        coefficient = row[target]
        if not signs(coefficient):
            continue
        maximum = max(dot(row[:target] + row[target + 1:], point[:target] + point[target + 1:])
                      for point in feasible)
        rows.append({
            "row": row_index,
            "coefficient": coefficient,
            "auxiliary_maximum": maximum,
            "boundary_lhs": maximum + coefficient * fixed_value,
            "rhs": limit,
            "passes": maximum + coefficient * fixed_value <= limit,
        })
    theorem_gate = all(row["passes"] for row in rows)
    direct_reachable = all(
        point[target] == fixed_value
        or tuple(fixed_value if index == target else value for index, value in enumerate(point)) in feasible
        for point in feasible
    )
    if theorem_gate != direct_reachable:
        raise AssertionError("finite reachability equivalence failed")
    values = [dot(objective, point) for point in feasible]
    original_optimum = min(values)
    fixed_feasible = [point for point in feasible if point[target] == fixed_value]
    fixed_optimum = min((dot(objective, point) for point in fixed_feasible), default=None)
    sign_allows_fixing = objective[target] >= 0 if bound == "lower" else objective[target] <= 0
    preserves_optimum = fixed_optimum == original_optimum if sign_allows_fixing else None
    return {
        "status": "accepted" if theorem_gate else "rejected",
        "integer_box_states": states,
        "feasible_points": len(feasible),
        "bound": bound,
        "fixed_value": fixed_value,
        "target_objective_coefficient": objective[target],
        "auxiliary_rows": rows,
        "theorem_gate": theorem_gate,
        "direct_reachability": direct_reachable,
        "sign_allows_dual_fixing": sign_allows_fixing,
        "original_optimum": original_optimum,
        "fixed_optimum": fixed_optimum,
        "preserves_optimum_when_sign_allows": preserves_optimum,
        "scope": "finite integer-box enumeration only",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    arguments = parser.parse_args()
    try:
        result = check(json.loads(arguments.certificate.read_text()))
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
