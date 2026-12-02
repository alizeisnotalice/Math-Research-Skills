#!/usr/bin/env python3
"""Certify a bounded finite R344 fixed-support fractional-marking LP exactly.

The JSON describes one *closed* permission pattern T_i.  It checks a supplied
primal marking and obtains the exact finite dual optimum by rational vertex
enumeration.  It is deliberately bounded: this is a certificate for finite
atomic data, not an optimizer for an unrestricted ball family.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


def q(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational (not a float)")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def solve_square(matrix: list[list[Q]], right: list[Q]) -> list[Q] | None:
    """Exact Gauss--Jordan solve; None means a singular proposed basis."""
    n = len(right)
    work = [row[:] + [right[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if work[r][col]), None)
        if pivot is None:
            return None
        work[col], work[pivot] = work[pivot], work[col]
        factor = work[col][col]
        work[col] = [entry / factor for entry in work[col]]
        for row in range(n):
            if row == col or not work[row][col]:
                continue
            factor = work[row][col]
            work[row] = [entry - factor * base for entry, base in zip(work[row], work[col], strict=True)]
    return [work[row][-1] for row in range(n)]


def powerset(items: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [tuple(choice) for size in range(len(items) + 1) for choice in itertools.combinations(items, size)]


def read_input(data: Any) -> tuple[list[str], list[Q], list[dict[str, Any]], list[tuple[int, ...]], Q, dict[str, dict[str, Q]] | None, bool, dict[str, int]]:
    if not isinstance(data, dict) or data.get("mode") != "fixed-support-marking-lp-r344":
        raise ValueError("mode must be fixed-support-marking-lp-r344")
    if set(data) - {"mode", "h", "atoms", "rows", "closed_permissions", "primal_mark", "enumerate_all_closed_submodes", "limits"}:
        raise ValueError("input contains an unknown field")
    h = q(data.get("h"), "h")
    if not Q(0) <= h < 1:
        raise ValueError("require 0<=h<1")
    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atom_ids: list[str] = []
    masses: list[Q] = []
    for i, item in enumerate(raw_atoms):
        if not isinstance(item, dict) or set(item) != {"id", "mass"}:
            raise ValueError(f"atoms[{i}] must have exactly id and mass")
        if not isinstance(item["id"], str) or not item["id"] or item["id"] in atom_ids:
            raise ValueError(f"atoms[{i}].id must be nonempty and unique")
        mass = q(item["mass"], f"atoms[{i}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{i}].mass must be positive")
        atom_ids.append(item["id"])
        masses.append(mass)
    raw_rows = data.get("rows")
    if not isinstance(raw_rows, list) or not raw_rows:
        raise ValueError("rows must be a nonempty list")
    rows: list[dict[str, Any]] = []
    row_index: dict[str, int] = {}
    atom_set = set(atom_ids)
    for b, item in enumerate(raw_rows):
        if not isinstance(item, dict) or set(item) != {"id", "demand", "radius", "captured_atoms", "core_atoms"}:
            raise ValueError(f"rows[{b}] must have id, demand, radius, captured_atoms, core_atoms")
        name = item["id"]
        if not isinstance(name, str) or not name or name in row_index:
            raise ValueError(f"rows[{b}].id must be nonempty and unique")
        demand, radius = q(item["demand"], f"rows[{b}].demand"), q(item["radius"], f"rows[{b}].radius")
        if demand <= 0 or radius <= 0:
            raise ValueError(f"rows[{b}] requires positive demand and radius")
        captured, core = item["captured_atoms"], item["core_atoms"]
        if (not isinstance(captured, list) or len(set(captured)) != len(captured) or not set(captured).issubset(atom_set)):
            raise ValueError(f"rows[{b}].captured_atoms is invalid")
        if (not isinstance(core, list) or len(set(core)) != len(core) or not set(core).issubset(set(captured))):
            raise ValueError(f"rows[{b}].core_atoms must be a subset of captured_atoms")
        row_index[name] = b
        rows.append({"id": name, "demand": demand, "radius": radius, "captured": set(captured), "core": set(core)})
    permissions = data.get("closed_permissions")
    if not isinstance(permissions, dict) or set(permissions) != atom_set:
        raise ValueError("closed_permissions must give exactly one list for every atom")
    modes: list[tuple[int, ...]] = []
    for atom in atom_ids:
        allowed = permissions[atom]
        if not isinstance(allowed, list) or len(set(allowed)) != len(allowed) or not all(isinstance(x, str) and x in row_index for x in allowed):
            raise ValueError(f"closed_permissions[{atom!r}] is invalid")
        # This is the captured-permission gate: a closed support pattern may not
        # permit an atom in a row where the original strict ball did not capture it.
        if any(atom not in rows[row_index[name]]["captured"] for name in allowed):
            raise ValueError(f"closed_permissions[{atom!r}] permits a row that does not capture that atom")
        modes.append(tuple(sorted((row_index[name] for name in allowed))))
    limits = data.get("limits", {})
    if not isinstance(limits, dict) or set(limits) - {"max_dual_variables", "max_constraints", "max_vertex_bases"}:
        raise ValueError("limits has an unknown field")
    limit_values = {"max_dual_variables": 12, "max_constraints": 64, "max_vertex_bases": 250000}
    for key in limit_values:
        if key in limits:
            value = limits[key]
            if type(value) is not int or value < 1:
                raise ValueError(f"limits.{key} must be a positive integer")
            limit_values[key] = value
    raw_mark = data.get("primal_mark")
    mark: dict[str, dict[str, Q]] | None = None
    if raw_mark is not None:
        if not isinstance(raw_mark, dict) or set(raw_mark) != set(row_index):
            raise ValueError("primal_mark must give exactly one map for every row")
        mark = {}
        for row in rows:
            values = raw_mark[row["id"]]
            if not isinstance(values, dict) or set(values) != atom_set:
                raise ValueError(f"primal_mark[{row['id']!r}] must give exactly every atom")
            mark[row["id"]] = {atom: q(values[atom], f"primal_mark[{row['id']!r}][{atom!r}]") for atom in atom_ids}
    enumerate_submodes = data.get("enumerate_all_closed_submodes", False)
    if type(enumerate_submodes) is not bool:
        raise ValueError("enumerate_all_closed_submodes must be boolean")
    return atom_ids, masses, rows, modes, h, mark, enumerate_submodes, limit_values


def gamma(rows: list[dict[str, Any]], modes: list[tuple[int, ...]]) -> list[set[int]]:
    return [{d for d in range(len(rows)) if d == b or (rows[d]["radius"] <= rows[b]["radius"] and any(b in mode and d in mode for mode in modes))}
            for b in range(len(rows))]


def evaluate_primal(atom_ids: list[str], masses: list[Q], rows: list[dict[str, Any]], modes: list[tuple[int, ...]], h: Q, mark: dict[str, dict[str, Q]]) -> dict[str, Any]:
    neighbours = gamma(rows, modes)
    values: list[list[Q]] = []
    failures: list[str] = []
    for b, row in enumerate(rows):
        line: list[Q] = []
        for i, atom in enumerate(atom_ids):
            value = mark[row["id"]][atom]
            if not Q(0) <= value <= 1:
                failures.append(f"mark {row['id']}/{atom} is outside [0,1]")
            if b not in modes[i] and value:
                failures.append(f"mark {row['id']}/{atom} violates the closed permission pattern")
            line.append(value)
        values.append(line)
    mass = [sum((masses[i] * values[b][i] for i in range(len(atom_ids))), Q(0)) for b in range(len(rows))]
    ratios = [mass[b] / rows[b]["demand"] for b in range(len(rows))]
    outside: list[Q] = []
    for b, row in enumerate(rows):
        cost = sum((masses[i] * max((values[d][i] for d in neighbours[b]), default=Q(0))
                    for i, atom in enumerate(atom_ids) if atom not in row["core"]), Q(0))
        outside.append(cost)
        if cost > h * mass[b]:
            failures.append(f"row {row['id']} exceeds its h off-core envelope budget")
    return {"feasible": not failures, "failures": failures, "masses": [text(x) for x in mass],
            "row_ratios": [text(x) for x in ratios], "scale": text(min(ratios)),
            "strict_success_at_demands": min(ratios) > 1, "off_core_envelopes": [text(x) for x in outside],
            "h_times_marked_mass": [text(h * x) for x in mass],
            "gamma": [[rows[d]["id"] for d in sorted(entry)] for entry in neighbours]}


def dual_optimum(atom_ids: list[str], masses: list[Q], rows: list[dict[str, Any]], modes: list[tuple[int, ...]], h: Q, limits: dict[str, int]) -> tuple[Q, dict[str, Any]]:
    b_count, atom_count = len(rows), len(atom_ids)
    nvar = 2 * b_count + atom_count
    if nvar > limits["max_dual_variables"]:
        raise ValueError(f"dual has {nvar} variables, exceeding max_dual_variables={limits['max_dual_variables']}")
    neighbours = gamma(rows, modes)
    equality = [Q(0) for _ in range(nvar)]
    equality[:b_count] = [row["demand"] for row in rows]
    # Each pair (a, rhs) means a . x <= rhs.
    constraints: list[tuple[list[Q], Q, str]] = []
    for j in range(nvar):
        a = [Q(0) for _ in range(nvar)]
        a[j] = -1
        constraints.append((a, Q(0), f"nonnegative[{j}]"))
    subset_count = 0
    for i, mode in enumerate(modes):
        for subset in powerset(mode):
            a = [Q(0) for _ in range(nvar)]
            for d in subset:
                a[d] += 1
                a[b_count + d] += h
            for b, row in enumerate(rows):
                if atom_ids[i] not in row["core"] and set(subset).intersection(neighbours[b]):
                    a[b_count + b] -= 1
            a[2 * b_count + i] -= 1
            constraints.append((a, Q(0), f"atom={atom_ids[i]} subset={','.join(rows[d]['id'] for d in subset) or 'empty'}"))
            subset_count += 1
    if len(constraints) > limits["max_constraints"]:
        raise ValueError(f"dual has {len(constraints)} constraints, exceeding max_constraints={limits['max_constraints']}")
    dimension = nvar - 1
    possible = math.comb(len(constraints), dimension)
    if possible > limits["max_vertex_bases"]:
        raise ValueError(f"dual needs {possible} candidate bases, exceeding max_vertex_bases={limits['max_vertex_bases']}")
    best: Q | None = None
    witness: list[Q] | None = None
    considered = feasible = 0
    for indices in itertools.combinations(range(len(constraints)), dimension):
        considered += 1
        matrix = [equality[:]] + [constraints[index][0] for index in indices]
        solution = solve_square(matrix, [Q(1)] + [constraints[index][1] for index in indices])
        if solution is None or any(sum((a[j] * solution[j] for j in range(nvar)), Q(0)) > rhs for a, rhs, _ in constraints):
            continue
        feasible += 1
        objective = sum((masses[i] * solution[2 * b_count + i] for i in range(atom_count)), Q(0))
        if best is None or objective < best:
            best, witness = objective, solution
    if best is None or witness is None:
        raise ValueError("no feasible dual vertex found")
    return best, {"dual_optimum": text(best), "dual_u": {rows[b]["id"]: text(witness[b]) for b in range(b_count)},
                  "dual_v": {rows[b]["id"]: text(witness[b_count + b]) for b in range(b_count)},
                  "dual_z": {atom_ids[i]: text(witness[2 * b_count + i]) for i in range(atom_count)},
                  "normalization": "sum_b demand_b*u_b = 1", "subset_maxima_checked": subset_count,
                  "candidate_bases": possible, "nonsingular_feasible_bases": feasible, "gamma": [[rows[d]["id"] for d in sorted(entry)] for entry in neighbours]}


def certify(data: Any) -> tuple[dict[str, Any], int]:
    atom_ids, masses, rows, modes, h, mark, enumerate_submodes, limits = read_input(data)
    optimum, dual = dual_optimum(atom_ids, masses, rows, modes, h, limits)
    result: dict[str, Any] = {"status": "accepted", "claim_verified": True, "scope": "Exact finite fixed closed-support pattern only. Each listed row has pre-certified captured atoms and core membership; this checker does not establish strict open-ball geometry, core widths, a full centre family, or a Euclidean-ball weak-type bound.",
                              "h": text(h), "closed_permissions": {atom_ids[i]: [rows[b]["id"] for b in modes[i]] for i in range(len(atom_ids))},
                              "fixed_pattern_dual": dual, "limits": limits}
    if mark is not None:
        primal = evaluate_primal(atom_ids, masses, rows, modes, h, mark)
        result["primal"] = primal
        if not primal["feasible"]:
            result.update(status="rejected", claim_verified=False)
            return result, 1
        if Q(primal["scale"]) != optimum:
            result.update(status="rejected", claim_verified=False, reason="primal scale does not equal the exact dual optimum")
            return result, 1
        result["primal_dual_equality"] = True
    if enumerate_submodes:
        choices = [powerset(mode) for mode in modes]
        total = math.prod(len(choice) for choice in choices)
        if total > 256:
            raise ValueError(f"all-submode enumeration has {total} modes, exceeding the fixed safety cap 256")
        caps: list[dict[str, Any]] = []
        maximum = Q(0)
        for submode in itertools.product(*choices):
            cap, _ = dual_optimum(atom_ids, masses, rows, list(submode), h, limits)
            maximum = max(maximum, cap)
            caps.append({"permissions": {atom_ids[i]: [rows[b]["id"] for b in submode[i]] for i in range(len(atom_ids))}, "dual_cap": text(cap)})
        result["all_closed_submodes"] = {"count": total, "exact_global_dual_cap": text(maximum), "per_mode_dual_caps": caps,
                                          "interpretation": "Every displayed cap equals the corresponding finite primal optimum by LP strong duality; their maximum is an exact cap across the enumerated closed patterns."}
    return result, 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        result, status = certify(json.loads(arguments.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "invalid", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
