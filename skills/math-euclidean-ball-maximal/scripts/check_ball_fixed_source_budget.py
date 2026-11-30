#!/usr/bin/env python3
"""Exact finite atomic checker for a fixed Euclidean-ball source allocation.

This is a conditional finite certificate.  It checks supplied allocations; it
does not construct them for a general measure or prove a weak-type theorem.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

Q = Fraction


def qt(x: Q) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def rat(x: Any, name: str) -> Q:
    if isinstance(x, bool):
        raise ValueError(f"{name} must be an exact rational")
    try:
        return Q(str(x))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {x!r}") from exc


def vec(x: Any, n: int, name: str) -> tuple[Q, ...]:
    if not isinstance(x, list) or len(x) != n:
        raise ValueError(f"{name} must have exactly {n} rational coordinates")
    return tuple(rat(v, f"{name}[{i}]") for i, v in enumerate(x))


def d2(x: tuple[Q, ...], y: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(x, y, strict=True)), Q(0))


def show(x: Any) -> Any:
    if isinstance(x, Q):
        return qt(x)
    if isinstance(x, dict):
        return {k: show(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [show(v) for v in x]
    return x


def fail(reason: str, **detail: Any) -> dict[str, Any]:
    return {"reason": reason, **detail}


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    """Validate a supplied fixed allocation with no floating-point arithmetic."""
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    n = data.get("dimension")
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("dimension must be a positive integer")
    tau = rat(data.get("alpha_omega_n"), "alpha_omega_n")
    eta, theta = rat(data.get("eta"), "eta"), rat(data.get("theta"), "theta")
    delta = rat(data.get("delta"), "delta")
    c_const = rat(data.get("concentration_constant"), "concentration_constant")
    if min(tau, eta, theta, delta, c_const) <= 0:
        raise ValueError("alpha_omega_n, eta, theta, delta, and concentration_constant must be positive")
    if eta > 1 or theta > 1:
        raise ValueError("eta and theta must be at most one")

    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms: dict[str, tuple[Q, tuple[Q, ...]]] = {}
    for i, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"]:
            raise ValueError(f"atoms[{i}].id must be a nonempty string")
        aid = raw["id"]
        if aid in atoms:
            raise ValueError(f"duplicate atom id {aid!r}")
        mass = rat(raw.get("mass"), f"atoms[{i}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{i}].mass must be positive")
        atoms[aid] = (mass, vec(raw.get("point"), n, f"atoms[{i}].point"))
    total = sum((m for m, _ in atoms.values()), Q(0))

    raw_owners = data.get("owners")
    if not isinstance(raw_owners, list) or not raw_owners:
        raise ValueError("owners must be a nonempty list")
    owners: dict[str, dict[str, Any]] = {}
    allocation: dict[str, dict[str, Q]] = {}
    individual_errors: list[dict[str, Any]] = []
    owner_cluster: dict[str, set[str]] = {}
    augmented: dict[str, dict[str, Q]] = {}
    for i, raw in enumerate(raw_owners):
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"]:
            raise ValueError(f"owners[{i}].id must be a nonempty string")
        oid = raw["id"]
        if oid in owners:
            raise ValueError(f"duplicate owner id {oid!r}")
        center = vec(raw.get("center"), n, f"owners[{i}].center")
        owner_radius = rat(raw.get("owner_radius"), f"owners[{i}].owner_radius")
        support_radius = rat(raw.get("support_radius"), f"owners[{i}].support_radius")
        if owner_radius < 0 or support_radius < 0:
            raise ValueError(f"owners[{i}] radii must be nonnegative")
        raw_alloc = raw.get("allocation")
        if not isinstance(raw_alloc, dict):
            raise ValueError(f"owners[{i}].allocation must map every atom id to a rational")
        if set(raw_alloc) != set(atoms):
            raise ValueError(f"owners[{i}].allocation must specify exactly the global atom ids")
        a = {aid: rat(raw_alloc[aid], f"owners[{i}].allocation[{aid!r}]") for aid in atoms}
        for aid, amount in a.items():
            if amount < 0 or amount > atoms[aid][0]:
                individual_errors.append(fail("individual_restriction_not_below_P", owner=oid, atom=aid, allocation=amount, atom_mass=atoms[aid][0]))
        cluster = {aid for aid, (mass, point) in atoms.items() if d2(point, center) <= owner_radius ** 2}
        cluster_mass = sum((atoms[aid][0] for aid in cluster), Q(0))
        if cluster_mass <= 0:
            individual_errors.append(fail("owner_cluster_has_zero_associated_mass", owner=oid))
        # P_j=max(R_j,P|owner-cluster), the finite version of Round 73 §5.
        p = {aid: max(a[aid], atoms[aid][0] if aid in cluster else Q(0)) for aid in atoms}
        owners[oid] = {"center": center, "owner_radius": owner_radius, "support_radius": support_radius, "cluster_mass": cluster_mass}
        allocation[oid], augmented[oid], owner_cluster[oid] = a, p, cluster

    raw_tasks = data.get("tasks")
    if not isinstance(raw_tasks, list) or not raw_tasks:
        raise ValueError("tasks must be a nonempty list")
    captures: list[dict[str, Any]] = []
    task_errors: list[dict[str, Any]] = []
    for i, raw in enumerate(raw_tasks):
        if not isinstance(raw, dict) or raw.get("owner") not in owners:
            raise ValueError(f"tasks[{i}].owner must name an owner")
        oid = raw["owner"]
        center = vec(raw.get("center"), n, f"tasks[{i}].center")
        radius = rat(raw.get("radius"), f"tasks[{i}].radius")
        if radius <= 0:
            raise ValueError(f"tasks[{i}].radius must be positive")
        inside = [aid for aid, (_, point) in atoms.items() if d2(point, center) < radius ** 2]
        actual = sum((atoms[aid][0] for aid in inside), Q(0))
        witness_excess = actual - tau * radius ** n
        captured = sum((allocation[oid][aid] for aid in inside), Q(0))
        threshold = theta * eta * actual
        task_id = raw.get("id", str(i))
        captures.append({"task": task_id, "owner": oid, "actual_P_capture": actual, "strict_witness_excess_P(B)-tau*r^n": witness_excess, "R_capture": captured, "strict_capture_excess_R(B)-theta_eta_P(B)": captured - threshold})
        if witness_excess <= 0:
            task_errors.append(fail("not_an_actual_strict_witness_ball", task=task_id, owner=oid, actual_capture=actual, threshold=tau * radius ** n))
        if captured <= threshold:
            task_errors.append(fail("fixed_allocation_does_not_preserve_strict_capture", task=task_id, owner=oid, captured=captured, threshold=threshold))

    support_errors: list[dict[str, Any]] = []
    concentration: list[dict[str, Any]] = []
    for oid, meta in owners.items():
        p = augmented[oid]
        q = sum(p.values(), Q(0))
        rho = meta["support_radius"]
        outside = [aid for aid, value in p.items() if value > 0 and d2(atoms[aid][1], meta["center"]) > rho ** 2]
        left = rho ** n * theta * eta * tau
        right = (c_const * delta) ** n * q
        concentration.append({"owner": oid, "owner_cluster_mass": meta["cluster_mass"], "P_j_mass_q": q, "support_radius": rho, "power_lhs_rho^n_theta_eta_tau": left, "power_rhs_(C_delta)^n_q": right, "holds": not outside and left <= right})
        if outside:
            support_errors.append(fail("augmented_support_outside_declared_closed_radius", owner=oid, atoms=outside))
        if left > right:
            support_errors.append(fail("normalized_concentration_power_inequality_fails", owner=oid, lhs=left, rhs=right))

    ratios: dict[str, Q] = {}
    aggregate_errors: list[dict[str, Any]] = []
    for aid, (mass, _) in atoms.items():
        used = sum((augmented[oid][aid] for oid in owners), Q(0))
        ratios[aid] = used / mass
    actual_cost = max(ratios.values())
    claimed = rat(data["claimed_budget"], "claimed_budget") if "claimed_budget" in data else None
    if claimed is not None and claimed <= 0:
        raise ValueError("claimed_budget must be positive")
    if claimed is not None and actual_cost > claimed:
        aggregate_errors.append(fail("fixed_budget_exceeded_by_aggregate_per_source_use", claimed_budget=claimed, actual_cost=actual_cost, worst_atoms=[a for a, r in ratios.items() if r == actual_cost]))

    errors = individual_errors + task_errors + support_errors + aggregate_errors
    accepted = not errors
    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": "Finite positive atomic measures and supplied fixed allocations only; this checker neither constructs an allocation nor proves a general Euclidean-ball weak-type bound.",
        "dimension": n,
        "alpha_omega_n_tau": tau,
        "theta_eta": theta * eta,
        "total_global_mass": total,
        "actual_augmented_source_budget_cost_K": actual_cost,
        "strongest_detected_budget_K_min": actual_cost,
        "claimed_budget": claimed,
        "aggregate_per_atom_usage_ratio": ratios,
        "task_actual_captures": captures,
        "per_owner_augmented_P_j": concentration,
        "exact_concentration_predicate": "rho^n*(theta*eta)*(alpha*omega_n) <= (C*delta)^n*q, equivalent to rho <= C*delta*(q/(theta*eta*alpha*omega_n))^(1/n)",
        "augmentation": "For each owner P_j=max(R_j,P restricted to its closed owner cluster), matching the sufficient Round-73 §5 finite interface.",
        "failures": errors,
        "not_certified": "The conditional analytic volume estimate requires its separate Round-67 theorem; no claim of a generally constructible fixed allocation, or of a general upper/lower budget, follows from one finite passed/rejected instance.",
    }
    return show(result), 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as f:
            x = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(x, dict):
        raise ValueError("input JSON must contain one object")
    return x


def self_test() -> dict[str, Any]:
    base = Path(__file__).resolve().parents[1] / "examples"
    p, pc = certify(read_case(base / "ball-source-budget-positive.json"))
    r, rc = certify(read_case(base / "ball-source-budget-source-reuse-rejected.json"))
    # Independent direct total at source a in the rejection fixture: 1+1.
    direct = Q(2)
    return {"status": "exact-rational-self-test", "positive_exit": pc, "rejection_exit": rc, "positive_status": p["status"], "rejection_status": r["status"], "independent_reused_source_total": qt(direct), "independent_claimed_budget": "1", "all_checks_passed": pc == 0 and rc == 1 and direct > Q(1)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="JSON fixed-allocation certificate")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certify(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
