#!/usr/bin/env python3
"""Certify the R233 close-pair and low-variance budgets exactly.

The numerical part of this program uses only rational arithmetic.  The
complete-critical-partition theorem is recorded in the accompanying source
card.  Optional rows are diagnostics for a partition obtained elsewhere.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any

from enclose_ball_far_direction_budget import log_inverse_upper, positive_int, rational, show, vector
from enclose_near_far_atomic_count import nth_root_lower


def squared_distance(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(left, right, strict=True)), Q())


def parse_atoms(raw: Any, dimension: int) -> list[tuple[Q, tuple[Q, ...]]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("atoms must be a nonempty list")
    result: list[tuple[Q, tuple[Q, ...]]] = []
    for index, item in enumerate(raw):
        if not isinstance(item, dict) or set(item) != {"mass", "point"}:
            raise ValueError(f"atoms[{index}] must have mass and point only")
        mass = rational(item["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        result.append((mass, vector(item["point"], dimension, f"atoms[{index}].point")))
    if sum((mass for mass, _ in result), Q()) != 1:
        raise ValueError("atom masses must sum to one exactly")
    return result


def exp_negative_half_gap_upper(dimension: int, gamma: Q) -> Q:
    """Use exp(t) >= 1+t at t=(1-gamma)/2, then raise to dimension."""
    return (1 + (1 - gamma) / 2) ** -dimension


def k_upper(root_lower: Q, gamma: Q, dimension: int) -> tuple[Q, Q]:
    """A rational R233 upper bound K(beta) and the certified scale c."""
    c_lower = 1 - (1 - root_lower) / (1 - gamma)
    if c_lower <= 0:
        raise ValueError("beta and gamma do not give the positive R233 scale constant")
    # e^(-1) < 3/8, hence 1/(1-e^(-1)) < 8/5.
    return Q(8, 5) * (2 + dimension * log_inverse_upper(c_lower, 32)), c_lower


def row_diagnostics(atoms: list[tuple[Q, tuple[Q, ...]]], rows: list[Any], gamma: Q,
                    variance_cap: Q | None) -> list[dict[str, Any]]:
    output = []
    for row_index, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) - {"members", "radius", "weak_cost"}:
            raise ValueError(f"rows[{row_index}] has unsupported fields")
        members = row.get("members")
        if not isinstance(members, list) or not members or any(type(i) is not int for i in members):
            raise ValueError(f"rows[{row_index}].members must be a nonempty integer list")
        if len(set(members)) != len(members) or any(i < 0 or i >= len(atoms) for i in members):
            raise ValueError(f"rows[{row_index}].members contains an invalid index")
        radius = rational(row.get("radius"), f"rows[{row_index}].radius")
        if radius <= 0:
            raise ValueError(f"rows[{row_index}].radius must be positive")
        mass = sum((atoms[i][0] for i in members), Q())
        weights = {i: atoms[i][0] / mass for i in members}
        close_pair_mass = sum((weights[i] * weights[j]
                               for i in members for j in members
                               if squared_distance(atoms[i][1], atoms[j][1]) <= gamma * gamma * radius * radius), Q())
        center = tuple(sum((weights[i] * atoms[i][1][axis] for i in members), Q())
                       for axis in range(len(atoms[0][1])))
        variance_ratio = sum((weights[i] * squared_distance(atoms[i][1], center)
                              for i in members), Q()) / (radius * radius)
        item: dict[str, Any] = {
            "members": members, "normalized_source_mass": mass,
            "radius": radius, "close_pair_mass": close_pair_mass,
            "variance_over_radius_squared": variance_ratio,
        }
        if variance_cap is not None:
            item["passes_variance_cap"] = variance_ratio <= variance_cap
        if "weak_cost" in row:
            cost = rational(row["weak_cost"], f"rows[{row_index}].weak_cost")
            if cost < 0:
                raise ValueError(f"rows[{row_index}].weak_cost must be nonnegative")
            item["reported_weak_cost"] = cost
        output.append(show(item))
    return output


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be one object")
    allowed = {"dimension", "gamma", "variance_ratio", "root_bits", "atoms", "rows"}
    if set(data) - allowed:
        raise ValueError("unrecognized input field")
    dimension = positive_int(data.get("dimension"), "dimension")
    gamma = rational(data.get("gamma"), "gamma")
    if not 0 < gamma < 1:
        raise ValueError("gamma must be strictly between zero and one")
    bits = positive_int(data.get("root_bits", 96), "root_bits")
    variance_cap = data.get("variance_ratio")
    if variance_cap is not None:
        variance_cap = rational(variance_cap, "variance_ratio")
        if not 0 <= variance_cap < Q(1, 2):
            raise ValueError("variance_ratio must be in [0,1/2)")
        if 2 * variance_cap >= gamma * gamma:
            return show({"status": "rejected", "reason": "require 2*variance_ratio < gamma^2"}), 1
    exponential_tail_upper = exp_negative_half_gap_upper(dimension, gamma)
    close_pair_bound = Q(32, 5) / (1 - gamma)
    result: dict[str, Any] = {
        "status": "accepted",
        "dimension": dimension, "gamma": gamma,
        "exp_negative_half_gap_upper": exponential_tail_upper,
        "close_pair_budget": (
            "For the original complete critical partition only, sum(T_S*a_S(gamma)) "
            "is at most close_pair_constant_upper + exp_negative_half_gap_upper*T."
        ),
        "close_pair_constant_upper": close_pair_bound,
        "scope": (
            "The theorem concerns the complete all-subset, radius-ordered critical-cell partition for a finite "
            "positive atomic measure. Optional rows below are exact diagnostics only and are not asserted to form that partition."
        ),
    }
    if variance_cap is not None:
        alpha = 1 - 2 * variance_cap / (gamma * gamma)
        beta = alpha / 2
        bound = Q(3**dimension)
        result.update({
            "variance_ratio_cap": variance_cap,
            "variance_alpha_lower": alpha,
            "neighbor_mass_fraction_beta": beta,
            "variance_budget_scope": (
                "The stated upper bound applies to the total T_S of the rows in the original complete critical "
                "partition with variance(P_S) <= variance_ratio_cap*R_S^2."
            ),
        })
        root_lower = nth_root_lower(beta, dimension, bits) if beta > gamma**dimension else Q(0)
        if root_lower > gamma:
            K, c_lower = k_upper(root_lower, gamma, dimension)
            bound = min(bound, 2 * K / alpha)
            result.update({
                "beta_root_lower": root_lower,
                "scale_constant_c_lower": c_lower,
                "K_beta_upper": K,
            })
        result["low_variance_partition_cost_upper"] = bound
    if "atoms" in data:
        atoms = parse_atoms(data["atoms"], dimension)
        result["atom_count"] = len(atoms)
        if "rows" in data:
            if not isinstance(data["rows"], list):
                raise ValueError("rows must be a list")
            result["row_diagnostics"] = row_diagnostics(atoms, data["rows"], gamma, variance_cap)
    elif "rows" in data:
        raise ValueError("rows require atoms")
    return show(result), 0


def load(path: Path) -> dict[str, Any]:
    try:
        raw = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise ValueError("input JSON must contain one object")
    return raw


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certify(load(examples / "ball-close-pair-budget-positive.json"))
    rejected, rejected_code = certify(load(examples / "ball-close-pair-budget-rejected.json"))
    row = positive["row_diagnostics"][0]
    passed = (positive_code == 0 and rejected_code == 1 and positive["variance_alpha_lower"] == "5/9"
              and row["close_pair_mass"] == "3/4" and row["passes_variance_cap"] is True)
    return {"status": "exact-rational-self-test", "positive_exit": positive_code,
            "rejected_exit": rejected_code, "row_close_pair_mass": row["close_pair_mass"],
            "all_checks_passed": passed}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result, code = certify(load(args.input)) if args.input else (self_test(), 0)
        print(json.dumps(result, indent=2, sort_keys=True))
        if code or (args.self_test and not result["all_checks_passed"]):
            raise SystemExit(1)
    except (ArithmeticError, OSError, ValueError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
