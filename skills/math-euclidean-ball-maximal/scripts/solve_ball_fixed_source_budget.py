#!/usr/bin/env python3
"""Construct and exactly certify a finite, fixed-owner ball allocation.

The input has the schema of ``check_ball_fixed_source_budget.py`` except that
owners omit ``allocation`` and the top level adds a positive rational
``strict_capture_slack``.  It never changes a task owner.  It solves the
finite rational LP after completing every owner coordinatewise by its closed
owner cluster; therefore its emitted allocation R already equals the
checker’s augmented P_j=max(R_j,P|owner-cluster).

This is a finite atomic interface, not an allocation theorem for arbitrary
measures or a Euclidean-ball weak-type bound.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable

Q = Fraction


def qt(x: Q) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def show(x: Any) -> Any:
    if isinstance(x, Q):
        return qt(x)
    if isinstance(x, dict):
        return {k: show(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [show(v) for v in x]
    return x


def rat(x: Any, name: str) -> Q:
    if isinstance(x, bool):
        raise ValueError(f"{name} must be an exact rational")
    try:
        return Q(str(x))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {x!r}") from exc


def vec(x: Any, n: int, name: str) -> tuple[Q, ...]:
    if not isinstance(x, list) or len(x) != n:
        raise ValueError(f"{name} must have exactly {n} rational coordinates")
    return tuple(rat(v, f"{name}[{i}]") for i, v in enumerate(x))


def d2(x: tuple[Q, ...], y: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(x, y, strict=True)), Q(0))


def solve_square(rows: list[list[Q]], rhs: list[Q]) -> list[Q] | None:
    """Exact Gaussian elimination; return None for a singular selected basis."""
    n = len(rhs)
    a = [row[:] + [b] for row, b in zip(rows, rhs, strict=True)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col] != 0), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        div = a[col][col]
        a[col] = [z / div for z in a[col]]
        for r in range(n):
            if r == col or a[r][col] == 0:
                continue
            factor = a[r][col]
            a[r] = [u - factor * v for u, v in zip(a[r], a[col], strict=True)]
    return [a[i][-1] for i in range(n)]


def dot(a: Iterable[Q], b: Iterable[Q]) -> Q:
    return sum((x * y for x, y in zip(a, b, strict=True)), Q(0))


def limited_combinations(n: int, k: int, limit: int) -> tuple[Iterable[tuple[int, ...]] | None, int]:
    count = math.comb(n, k) if 0 <= k <= n else 0
    return (itertools.combinations(range(n), k), count) if count <= limit else (None, count)


def ball_membership(point: tuple[Q, ...], center: tuple[Q, ...], radius: Q, closed: bool) -> bool:
    return d2(point, center) <= radius ** 2 if closed else d2(point, center) < radius ** 2


def exact_primal(a: list[list[Q]], demand: list[Q], cap: list[Q], limit: int) -> dict[str, Any]:
    """Enumerate every vertex of 0<=x<=cap, Ax>=d using exact fractions."""
    m, n = len(demand), len(cap)
    if n == 0:
        return {"status": "optimal", "x": [], "objective": Q(0), "bases": 1} if all(d <= 0 for d in demand) else {"status": "infeasible"}
    constraints: list[tuple[list[Q], Q]] = [(row, b) for row, b in zip(a, demand, strict=True)]
    constraints += [([Q(1) if j == i else Q(0) for j in range(n)], Q(0)) for i in range(n)]
    constraints += [([Q(1) if j == i else Q(0) for j in range(n)], cap[i]) for i in range(n)]
    bases, count = limited_combinations(len(constraints), n, limit)
    if bases is None:
        return {"status": "undecided", "reason": "primal_basis_limit", "bases_needed": count}
    best: list[Q] | None = None
    visited = 0
    for choice in bases:
        visited += 1
        x = solve_square([constraints[i][0] for i in choice], [constraints[i][1] for i in choice])
        if x is None or any(v < 0 or v > cap[i] for i, v in enumerate(x)):
            continue
        if any(dot(row, x) < b for row, b in zip(a, demand, strict=True)):
            continue
        if best is None or sum(x, Q(0)) < sum(best, Q(0)) or (sum(x, Q(0)) == sum(best, Q(0)) and tuple(x) < tuple(best)):
            best = x
    if best is None:
        return {"status": "infeasible", "bases": visited}
    return {"status": "optimal", "x": best, "objective": sum(best, Q(0)), "bases": visited}


def exact_dual(a: list[list[Q]], demand: list[Q], cap: list[Q], limit: int) -> dict[str, Any]:
    """Enumerate break-point vertices of the finite LP hinge dual exactly."""
    m = len(demand)
    if m == 0:
        return {"status": "optimal", "lambda": [], "objective": Q(0), "bases": 1}
    # lambda_t=0 and sum_{t in a cell} lambda_t=1 are all affine break planes.
    planes: list[tuple[list[Q], Q]] = []
    for i in range(m):
        planes.append(([Q(1) if j == i else Q(0) for j in range(m)], Q(0)))
    for column in range(len(cap)):
        planes.append(([a[row][column] for row in range(m)], Q(1)))
    bases, count = limited_combinations(len(planes), m, limit)
    if bases is None:
        return {"status": "undecided", "reason": "dual_basis_limit", "bases_needed": count}
    best: list[Q] | None = None
    best_value: Q | None = None
    visited = 0
    for choice in bases:
        visited += 1
        lam = solve_square([planes[i][0] for i in choice], [planes[i][1] for i in choice])
        if lam is None or any(v < 0 for v in lam):
            continue
        hinges = [max(dot((a[row][col] for row in range(m)), lam) - 1, Q(0)) for col in range(len(cap))]
        value = dot(lam, demand) - dot(cap, hinges)
        if best_value is None or value > best_value or (value == best_value and tuple(lam) < tuple(best or [])):
            best, best_value = lam, value
    if best is None:
        # lambda=0 is always feasible; this guards only malformed empty plane data.
        return {"status": "undecided", "reason": "no_dual_vertex"}
    return {"status": "optimal", "lambda": best, "objective": best_value, "bases": visited}


def read_json(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    return data


def parse_problem(raw: dict[str, Any]) -> dict[str, Any]:
    n = raw.get("dimension")
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("dimension must be a positive integer")
    tau, eta, theta = rat(raw.get("alpha_omega_n"), "alpha_omega_n"), rat(raw.get("eta"), "eta"), rat(raw.get("theta"), "theta")
    delta = rat(raw.get("delta"), "delta")
    concentration_constant = rat(raw.get("concentration_constant"), "concentration_constant")
    slack = rat(raw.get("strict_capture_slack"), "strict_capture_slack")
    if min(tau, eta, theta, delta, concentration_constant, slack) <= 0 or eta > 1 or theta > 1:
        raise ValueError("tau, eta, theta, delta, concentration_constant, and strict_capture_slack must be positive; eta/theta must be at most one")
    if "claimed_total_allocation_budget" in raw and rat(raw["claimed_total_allocation_budget"], "claimed_total_allocation_budget") <= 0:
        raise ValueError("claimed_total_allocation_budget must be positive when supplied")
    atoms: list[dict[str, Any]] = []
    seen: set[str] = set()
    if not isinstance(raw.get("atoms"), list) or not raw["atoms"]:
        raise ValueError("atoms must be a nonempty list")
    for i, item in enumerate(raw["atoms"]):
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"] or item["id"] in seen:
            raise ValueError(f"atoms[{i}] must have a unique nonempty id")
        seen.add(item["id"])
        mass = rat(item.get("mass"), f"atoms[{i}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{i}].mass must be positive")
        atoms.append({"id": item["id"], "mass": mass, "point": vec(item.get("point"), n, f"atoms[{i}].point")})
    owners: list[dict[str, Any]] = []
    owner_ids: set[str] = set()
    if not isinstance(raw.get("owners"), list) or not raw["owners"]:
        raise ValueError("owners must be a nonempty list")
    for i, item in enumerate(raw["owners"]):
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"] or item["id"] in owner_ids:
            raise ValueError(f"owners[{i}] must have a unique nonempty id")
        owner_ids.add(item["id"])
        owner_radius, support_radius = rat(item.get("owner_radius"), f"owners[{i}].owner_radius"), rat(item.get("support_radius"), f"owners[{i}].support_radius")
        if owner_radius < 0 or support_radius < 0:
            raise ValueError(f"owners[{i}] radii must be nonnegative")
        owners.append({"id": item["id"], "center": vec(item.get("center"), n, f"owners[{i}].center"), "owner_radius": owner_radius, "support_radius": support_radius})
    owner_by_id = {o["id"]: o for o in owners}
    tasks: list[dict[str, Any]] = []
    if not isinstance(raw.get("tasks"), list) or not raw["tasks"]:
        raise ValueError("tasks must be a nonempty list")
    for i, item in enumerate(raw["tasks"]):
        if not isinstance(item, dict) or item.get("owner") not in owner_by_id:
            raise ValueError(f"tasks[{i}].owner must name an owner")
        radius = rat(item.get("radius"), f"tasks[{i}].radius")
        if radius <= 0:
            raise ValueError(f"tasks[{i}].radius must be positive")
        tasks.append({"id": item.get("id", str(i)), "owner": item["owner"], "center": vec(item.get("center"), n, f"tasks[{i}].center"), "radius": radius})
    return {"n": n, "tau": tau, "eta": eta, "theta": theta, "delta": delta, "concentration_constant": concentration_constant, "slack": slack, "atoms": atoms, "owners": owners, "tasks": tasks, "raw": raw}


def certificate_template(p: dict[str, Any], allocations: dict[str, dict[str, Q]]) -> dict[str, Any]:
    raw = p["raw"]
    output = {key: value for key, value in raw.items() if key not in {"strict_capture_slack", "claimed_total_allocation_budget"}}
    output["owners"] = []
    for owner in p["owners"]:
        output["owners"].append({"id": owner["id"], "center": show(owner["center"]), "owner_radius": qt(owner["owner_radius"]), "support_radius": qt(owner["support_radius"]), "allocation": show(allocations[owner["id"]])})
    return output


def solve(p: dict[str, Any], max_bases: int) -> tuple[dict[str, Any], dict[str, Any] | None, int]:
    atoms, owners, tasks = p["atoms"], p["owners"], p["tasks"]
    allocations = {o["id"]: {a["id"]: Q(0) for a in atoms} for o in owners}
    per_owner: list[dict[str, Any]] = []
    total_base = Q(0)
    total_extra = Q(0)
    all_optimal = True
    for owner in owners:
        oid = owner["id"]
        own_tasks = [t for t in tasks if t["owner"] == oid]
        cluster = {a["id"] for a in atoms if ball_membership(a["point"], owner["center"], owner["owner_radius"], True)}
        if not cluster:
            return {"status": "rejected", "reason": "owner_cluster_has_zero_associated_mass", "owner": oid}, None, 1
        outside_cluster = [a["id"] for a in atoms if a["id"] in cluster and not ball_membership(a["point"], owner["center"], owner["support_radius"], True)]
        if outside_cluster:
            return {"status": "rejected", "reason": "owner_completion_outside_declared_support", "owner": oid, "atoms": outside_cluster}, None, 1
        allowed = [a for a in atoms if ball_membership(a["point"], owner["center"], owner["support_radius"], True)]
        cells: dict[tuple[tuple[int, ...], bool], list[dict[str, Any]]] = {}
        for atom in allowed:
            pattern = tuple(i for i, task in enumerate(own_tasks) if ball_membership(atom["point"], task["center"], task["radius"], False))
            cells.setdefault((pattern, atom["id"] in cluster), []).append(atom)
        cell_values = list(cells.values())
        lower = [sum((a["mass"] for a in cell), Q(0)) if cell[0]["id"] in cluster else Q(0) for cell in cell_values]
        masses = [sum((a["mass"] for a in cell), Q(0)) for cell in cell_values]
        cap = [m - lo for m, lo in zip(masses, lower, strict=True)]
        a_matrix = [[Q(1) if task_index in tuple(i for i, task in enumerate(own_tasks) if ball_membership(cell[0]["point"], task["center"], task["radius"], False)) else Q(0) for cell in cell_values] for task_index in range(len(own_tasks))]
        actual = [sum((atom["mass"] for atom in atoms if ball_membership(atom["point"], task["center"], task["radius"], False)), Q(0)) for task in own_tasks]
        for task, captured in zip(own_tasks, actual, strict=True):
            if captured <= p["tau"] * task["radius"] ** p["n"]:
                return {"status": "rejected", "reason": "not_an_actual_strict_witness_ball", "task": task["id"], "actual_capture": captured, "threshold": p["tau"] * task["radius"] ** p["n"]}, None, 1
        demand = [p["theta"] * p["eta"] * value + p["slack"] for value in actual]
        lower_capture = [dot(row, lower) for row in a_matrix]
        residual = [max(d - lo, Q(0)) for d, lo in zip(demand, lower_capture, strict=True)]
        capacities = [dot(row, masses) for row in a_matrix]
        bad = next(((i, task) for i, task in enumerate(own_tasks) if capacities[i] < demand[i]), None)
        if bad is not None:
            i, task = bad
            return {"status": "infeasible", "reason": "single_task_capacity_certificate", "owner": oid, "task": task["id"], "demand": demand[i], "available_capacity": capacities[i], "dual_ray_multiplier": "any positive rational"}, None, 1
        primal = exact_primal(a_matrix, residual, cap, max_bases)
        # Feasibility was established by the full allowed measure.  If exact vertex
        # enumeration is too expensive, retain that valid construction but make no
        # optimality or budget-minimality assertion.
        if primal["status"] == "undecided":
            x = cap[:]
            all_optimal = False
        elif primal["status"] != "optimal":
            return {"status": "undecided", "reason": "unexpected_primal_enumeration_failure", "owner": oid}, None, 3
        else:
            x = primal["x"]
        amounts = [lo + xx for lo, xx in zip(lower, x, strict=True)]
        for cell, amount, mass in zip(cell_values, amounts, masses, strict=True):
            for atom in cell:
                allocations[oid][atom["id"]] = amount * atom["mass"] / mass
        dual: dict[str, Any] | None = None
        if primal["status"] == "optimal":
            dual = exact_dual(a_matrix, residual, cap, max_bases)
            if dual["status"] != "optimal" or dual["objective"] != primal["objective"]:
                return {"status": "undecided", "reason": "no_matching_exact_dual_certificate", "owner": oid, "primal": primal, "dual": dual}, None, 3
            total_base += sum(lower, Q(0))
            total_extra += primal["objective"]
        else:
            total_base += sum(lower, Q(0))
            total_extra += sum(x, Q(0))
        captures = [dot(row, amounts) for row in a_matrix]
        per_owner.append({"owner": oid, "cells": len(cell_values), "tasks": [t["id"] for t in own_tasks], "closed_owner_completion_mass": sum(lower, Q(0)), "allocation_mass": sum(amounts, Q(0)), "strict_demands": demand, "actual_captures": actual, "allocated_captures": captures, "primal": primal, "dual": dual})
    certificate = certificate_template(p, allocations)
    # The existing exact verifier reports its stronger coordinatewise K.  State
    # precisely the K exhibited by this finite certificate, not a universal bound.
    try:
        from check_ball_fixed_source_budget import certify
        checked, checker_exit = certify(certificate)
    except (ImportError, ValueError) as exc:
        return {"status": "undecided", "reason": f"cannot_independently_check_constructed_certificate: {exc}"}, None, 3
    if checker_exit != 0:
        return {"status": "rejected", "reason": "constructed_certificate_failed_independent_checker", "checker": checked}, None, 1
    certificate["claimed_budget"] = checked["actual_augmented_source_budget_cost_K"]
    checked, checker_exit = certify(certificate)
    if checker_exit != 0:
        return {"status": "rejected", "reason": "checker_rejected_its_reported_budget", "checker": checked}, None, 1
    scalar = total_base + total_extra
    requested = p["raw"].get("claimed_total_allocation_budget")
    requested_q = rat(requested, "claimed_total_allocation_budget") if requested is not None else None
    status = "accepted-optimal" if all_optimal else "accepted-feasible-optimality-undecided"
    # A non-optimal full-capacity construction may exceed a requested scalar
    # budget even when an optimum satisfies it.  Its comparison is evidence
    # about that construction only, never a budget decision.
    budget_holds = (requested_q is None or scalar <= requested_q) if all_optimal else None
    result = {"status": status, "scope": "Fixed owner labels; finite positive atomic input only. This is not a general allocation theorem or a weak-type bound.", "method": "Exact Fraction LP on owner/task-membership cells, with owner-cluster completion imposed coordinatewise before optimization.", "strict_capture": "Each closed LP demand is theta*eta*P(B)+strict_capture_slack, so every emitted task has a positive exact retained-capture margin.", "scalar_total_allocation_mass": scalar, "claimed_total_allocation_budget": requested_q, "claimed_total_budget_holds": budget_holds, "coordinatewise_augmentation": "R_j is constrained to dominate P on its closed owner cluster; hence checker P_j=max(R_j,P|owner-cluster) equals R_j.", "checker_status": checked["status"], "checker_actual_augmented_budget_K": checked["actual_augmented_source_budget_cost_K"], "per_owner": per_owner, "certificate": certificate}
    return result, certificate, 0 if not all_optimal or requested_q is None or scalar <= requested_q else 1


def self_test(max_bases: int) -> tuple[dict[str, Any], int]:
    case = {"dimension": 1, "alpha_omega_n": "1", "eta": "1/2", "theta": "1", "delta": "1", "concentration_constant": "1", "strict_capture_slack": "1/20", "claimed_total_allocation_budget": "8/5", "atoms": [{"id": "a", "point": ["0"], "mass": "1"}, {"id": "b", "point": ["-1"], "mass": "1/2"}, {"id": "c", "point": ["1"], "mass": "1/2"}], "owners": [{"id": "left", "center": ["-1"], "owner_radius": "0", "support_radius": "1"}, {"id": "right", "center": ["1"], "owner_radius": "0", "support_radius": "1"}], "tasks": [{"id": "left-task", "owner": "left", "center": ["-1/2"], "radius": "3/4"}, {"id": "right-task", "owner": "right", "center": ["1/2"], "radius": "3/4"}]}
    result, certificate, code = solve(parse_problem(case), max_bases)
    ok = code == 0 and result["status"] == "accepted-optimal" and result["scalar_total_allocation_mass"] == Q(8, 5) and certificate is not None
    return {"status": "exact-rational-self-test", "all_checks_passed": ok, "expected_total_allocation_mass": "8/5", "observed_total_allocation_mass": result.get("scalar_total_allocation_mass"), "solver_status": result.get("status"), "checker_status": result.get("checker_status")}, 0 if ok else 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="allocation problem JSON")
    group.add_argument("--self-test", action="store_true")
    parser.add_argument("--output", type=Path, help="write only the verifier-compatible allocation certificate here")
    parser.add_argument("--max-bases", type=int, default=200000, help="maximum exact primal or dual bases per owner")
    args = parser.parse_args()
    if args.max_bases < 1:
        parser.error("--max-bases must be positive")
    try:
        if args.self_test:
            result, code = self_test(args.max_bases)
            print(json.dumps(show(result), indent=2, sort_keys=True))
            raise SystemExit(code)
        result, certificate, code = solve(parse_problem(read_json(args.input)), args.max_bases)
        if args.output is not None and certificate is not None:
            args.output.write_text(json.dumps(show(certificate), indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(show(result), indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
