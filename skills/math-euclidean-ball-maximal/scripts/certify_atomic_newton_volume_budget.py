#!/usr/bin/env python3
"""Certify a finite atomic Newtonian exterior-volume budget in dimension d>=3.

The program checks only the displayed finite block decomposition and the
algebraic cap.  The analytic conclusion is conditional on the classical
Newtonian level-set/isocapacity inequality recorded in the companion note.
It neither computes a maximal level set nor proves a general weak-type bound.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from solve_ball_fixed_source_budget import d2, show

Q = Fraction


def rat(value: Any, name: str) -> Q:
    if type(value) not in {str, int}:
        raise ValueError(f"{name} must be an exact rational string or integer")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be an exact rational string or integer") from exc


def vec(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must have exactly {dimension} coordinates")
    return tuple(rat(x, f"{name}[{i}]") for i, x in enumerate(value))


@dataclass(frozen=True)
class Atom:
    id: str
    point: tuple[Q, ...]
    mass: Q


@dataclass(frozen=True)
class Block:
    id: str
    center: tuple[Q, ...]
    support_radius: Q
    margin: Q
    atoms: tuple[Atom, ...]
    mass: Q


@dataclass(frozen=True)
class Case:
    dimension: int
    tau: Q
    claimed_budget: Q
    blocks: tuple[Block, ...]
    total_mass: Q


def parse_case(raw: dict[str, Any]) -> Case:
    """Parse the shared block schema and verify its exact finite geometry."""
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    dimension = raw.get("dimension")
    if type(dimension) is not int or dimension < 3:
        raise ValueError("dimension must be an integer at least 3")
    tau = rat(raw.get("alpha_omega_n"), "alpha_omega_n")
    claimed = rat(raw.get("claimed_normalized_budget"), "claimed_normalized_budget")
    if tau <= 0 or claimed <= 0:
        raise ValueError("alpha_omega_n and claimed_normalized_budget must be positive")
    rows = raw.get("blocks")
    if not isinstance(rows, list) or not rows:
        raise ValueError("blocks must be a nonempty list")

    block_ids: set[str] = set()
    atom_ids: set[str] = set()
    blocks: list[Block] = []
    for i, row in enumerate(rows):
        name = f"blocks[{i}]"
        if not isinstance(row, dict):
            raise ValueError(f"{name} must be an object")
        block_id = row.get("id")
        if not isinstance(block_id, str) or not block_id or block_id in block_ids:
            raise ValueError(f"{name}.id must be a unique nonempty string")
        block_ids.add(block_id)
        center = vec(row.get("center"), dimension, f"{name}.center")
        radius = rat(row.get("support_radius"), f"{name}.support_radius")
        margin = rat(row.get("margin"), f"{name}.margin")
        if radius < 0 or margin <= 0:
            raise ValueError(f"{name} requires support_radius >= 0 and margin > 0")
        atom_rows = row.get("atoms")
        if not isinstance(atom_rows, list) or not atom_rows:
            raise ValueError(f"{name}.atoms must be a nonempty list")
        atoms: list[Atom] = []
        for j, atom_row in enumerate(atom_rows):
            atom_name = f"{name}.atoms[{j}]"
            if not isinstance(atom_row, dict):
                raise ValueError(f"{atom_name} must be an object")
            atom_id = atom_row.get("id")
            if not isinstance(atom_id, str) or not atom_id or atom_id in atom_ids:
                raise ValueError(f"{atom_name}.id must be globally unique and nonempty")
            atom_ids.add(atom_id)
            point = vec(atom_row.get("point"), dimension, f"{atom_name}.point")
            mass = rat(atom_row.get("mass"), f"{atom_name}.mass")
            if mass <= 0:
                raise ValueError(f"{atom_name}.mass must be positive")
            if d2(point, center) > radius**2:
                raise ValueError(f"{atom_name}.point lies outside its closed block support")
            atoms.append(Atom(atom_id, point, mass))
        block_mass = sum((atom.mass for atom in atoms), Q())
        blocks.append(Block(block_id, center, radius, margin, tuple(atoms), block_mass))
    total_mass = sum((block.mass for block in blocks), Q())
    return Case(dimension, tau, claimed, tuple(blocks), total_mass)


def certify(case: Case) -> dict[str, Any]:
    """Evaluate the exact-power cap for the parsed finite block partition."""
    inner_sum = sum(((block.support_radius + block.margin) ** case.dimension
                     for block in case.blocks), Q())
    inner_alpha = case.tau * inner_sum
    newton_mass = sum((block.mass / block.margin**2 for block in case.blocks), Q())
    residual = case.claimed_budget * case.total_mass - inner_alpha
    exponent = case.dimension - 2
    cap_lhs = residual**exponent if residual >= 0 else None
    cap_rhs = newton_mass**case.dimension / case.tau**2
    accepted = residual >= 0 and cap_lhs >= cap_rhs
    per_block = [
        {
            "id": block.id,
            "mass": block.mass,
            "support_radius": block.support_radius,
            "physical_margin": block.margin,
            "inner_radius": block.support_radius + block.margin,
            "newtonian_coefficient_mass": block.mass / block.margin**2,
        }
        for block in case.blocks
    ]
    return {
        "status": "accepted" if accepted else "rejected",
        "scope": "Finite positive atomic measures partitioned into supplied closed support blocks; d >= 3. The result is conditional on the classical Newtonian level-set/isocapacity inequality, not a computed maximal level set.",
        "normalization": "alpha*|{M_B^c mu > alpha}|/W",
        "dimension": case.dimension,
        "alpha_omega_n": case.tau,
        "total_mass": case.total_mass,
        "claimed_normalized_budget": case.claimed_budget,
        "inner_sum_radius_power": inner_sum,
        "inner_volume_alpha_upper": inner_alpha,
        "newtonian_coefficient_mass_M": newton_mass,
        "residual_outer_alpha_volume_cap": residual,
        "cap_power_exponent": exponent,
        "cap_power_lhs": cap_lhs,
        "cap_power_rhs": cap_rhs,
        "exact_cap_test": "accepted iff residual >= 0 and residual^(d-2) >= M^d/tau^2",
        "block_partition": per_block,
        "strictness": "The excluded cover is the union of open B(center_i, A_i+h_i). A witness open ball meeting block i has radius strictly greater than h_i, giving U_{sum h_i^-2 P_i}(x) > alpha_omega_n.",
    }


def run(raw: dict[str, Any]) -> tuple[dict[str, Any], int]:
    result = certify(parse_case(raw))
    return result, 0 if result["status"] == "accepted" else 1


def read_input(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input must be a JSON object")
    return value


def self_test(base: Path) -> tuple[dict[str, Any], int]:
    good, good_code = run(read_input(base / "atomic-newton-budget-accepted.json"))
    bad, bad_code = run(read_input(base / "atomic-newton-budget-rejected.json"))
    try:
        run(read_input(base / "atomic-newton-budget-support-rejected.json"))
    except ValueError:
        invalid_code = 2
    else:
        invalid_code = 0
    return {
        "status": "exact-rational-self-test",
        "accepted_case_status": good["status"],
        "accepted_case_exit": good_code,
        "rejected_case_status": bad["status"],
        "rejected_case_exit": bad_code,
        "invalid_support_exit": invalid_code,
        "all_checks_passed": good_code == 0 and bad_code == 1 and invalid_code == 2,
    }, 0 if good_code == 0 and bad_code == 1 and invalid_code == 2 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if (args.input is None) == (not args.self_test):
        parser.error("provide exactly one of --input or --self-test")
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        if args.self_test:
            result, code = self_test(Path(__file__).resolve().parents[1] / "examples")
        else:
            result, code = run(read_input(args.input))
        print(json.dumps(show(result), indent=2, sort_keys=True))
        return code
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
