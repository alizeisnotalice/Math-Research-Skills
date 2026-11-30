#!/usr/bin/env python3
"""Certify the finite-support hypothesis of the Round-67 concentrated-source gate.

The threshold is entered as lambda = alpha * omega_n, rather than alpha,
so every predicate is exact rational arithmetic.  This program certifies only
the support-concentration premise and reports the conditional analytic bound;
it does not compute a maximal level-set measure.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


Q = Fraction


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an exact rational, not a boolean")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from exc


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must be a list of exactly {dimension} rational coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def squared_distance(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(left, right, strict=True)), Q(0))


def render(value: Any) -> Any:
    if isinstance(value, Q):
        return qtext(value)
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [render(item) for item in value]
    return value


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    """Check n rho^2/r^2 <= kappa without irrational roots.

    With r^n=q/lambda, raising the nonnegative inequality to power n gives
      n^n rho^(2n) lambda^2 <= kappa^n q^2.
    This is an equivalent exact-rational predicate, including equality.
    """
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    dimension = data.get("dimension")
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    center = vector(data.get("cluster_center"), dimension, "cluster_center")
    lam = rational(data.get("alpha_omega_n"), "alpha_omega_n")
    kappa = rational(data.get("kappa", "1"), "kappa")
    if lam <= 0:
        raise ValueError("alpha_omega_n (= alpha * omega_n) must be positive")
    if kappa <= 0:
        raise ValueError("kappa must be positive")
    atoms_raw = data.get("atoms")
    if not isinstance(atoms_raw, list) or not atoms_raw:
        raise ValueError("atoms must be a nonempty list of {mass, point} objects")

    atoms: list[tuple[Q, tuple[Q, ...]]] = []
    for index, atom in enumerate(atoms_raw):
        if not isinstance(atom, dict):
            raise ValueError(f"atoms[{index}] must be an object")
        mass = rational(atom.get("mass"), f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        atoms.append((mass, vector(atom.get("point"), dimension, f"atoms[{index}].point")))

    q = sum((mass for mass, _ in atoms), Q(0))
    radius_squared = max(squared_distance(point, center) for _, point in atoms)
    # This is (n rho^2 / r^2)^n after substituting r^n=q/lambda.
    concentration_power_n = (Q(dimension) ** dimension) * (radius_squared ** dimension) * (lam ** 2) / (q ** 2)
    kappa_power_n = kappa ** dimension
    holds = concentration_power_n <= kappa_power_n
    largest_indices = [index for index, (_, point) in enumerate(atoms) if squared_distance(point, center) == radius_squared]
    result = {
        "status": "accepted" if holds else "rejected",
        "claim_verified": holds,
        "scope": "Finite positive atomic measures only. The analytic level-set estimate is conditional on this certified support premise.",
        "dimension": dimension,
        "cluster_center": center,
        "atom_count": len(atoms),
        "total_mass_q": q,
        "alpha_omega_n": lam,
        "kappa": kappa,
        "support_radius_squared_rho2": radius_squared,
        "farthest_atom_indices": largest_indices,
        "support_boundary_handling": "Atoms are checked in the closed ball of radius rho. The Round-67 open-ball statement extends to this boundary by applying it at rho+epsilon and taking epsilon down to zero.",
        "r_power_n_equals_q_over_alpha_omega_n": q / lam,
        "exact_predicate": "n^n * rho^(2n) * (alpha*omega_n)^2 <= kappa^n * q^2",
        "left_over_q_squared_equals_(n*rho2/r2)^n": concentration_power_n,
        "kappa_power_n": kappa_power_n,
        "exact_slack_kappa_power_n_minus_left": kappa_power_n - concentration_power_n,
        "conditional_bound": "alpha * |{M_n Q > alpha}| <= 2 * exp(kappa/2) * q",
        "kappa_one_specialization": "For kappa=1 this is alpha * |{M_n Q > alpha}| <= 2*sqrt(e)*q.",
        "not_certified": "No numerical volume, no general-measure support assertion, and no dimension-free weak-(1,1) bound outside the stated support-concentration premise are claimed.",
    }
    return render(result), 0 if holds else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as handle:
            value = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must contain one object")
    return value


def self_test() -> dict[str, Any]:
    base = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certify(read_case(base / "concentrated-ball-positive.json"))
    negative, negative_code = certify(read_case(base / "concentrated-ball-rejected.json"))
    # Independent integer expansion at the equality boundary in the positive fixture.
    independent_left = Q(2) ** 2 * Q(1, 2) ** 2
    independent_right = Q(1) ** 2 * Q(1) ** 2
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_code,
        "negative_exit": negative_code,
        "positive_status": positive["status"],
        "negative_status": negative["status"],
        "boundary_independent_left": qtext(independent_left),
        "boundary_independent_right": qtext(independent_right),
        "boundary_equality": independent_left == independent_right,
        "all_checks_passed": positive_code == 0 and negative_code == 1 and independent_left == independent_right,
        "interpretation": "These Fraction computations validate the finite predicate and fixtures, not the analytic Round-67 proof.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="JSON finite-support certificate input")
    group.add_argument("--self-test", action="store_true", help="run the positive/rejected fixtures")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certify(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
