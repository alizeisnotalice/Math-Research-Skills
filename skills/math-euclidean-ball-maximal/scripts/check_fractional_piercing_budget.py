#!/usr/bin/env python3
"""Check a rational fractional piercing certificate for finite open source balls.

The program checks the geometric premise in the two-measure Newton-potential
bound.  It does not choose the auxiliary probability or evaluate a maximal
level set.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def render(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact rational")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} must be an exact rational") from error


def point(value: Any, dimension: int, label: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{label} must contain exactly {dimension} coordinates")
    return tuple(rational(item, f"{label}[{index}]") for index, item in enumerate(value))


def distance_squared(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(left, right, strict=True)), Q())


def validate(payload: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(payload, dict):
        raise ValueError("input must be an object")
    required = {"dimension", "auxiliary_atoms", "source_balls", "theta", "weak_ratio_cap"}
    if set(payload) != required:
        raise ValueError("input must contain exactly dimension, auxiliary_atoms, source_balls, theta, weak_ratio_cap")
    dimension = payload["dimension"]
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 3:
        raise ValueError("dimension must be an integer at least 3")
    theta = rational(payload["theta"], "theta")
    cap = rational(payload["weak_ratio_cap"], "weak_ratio_cap")
    if not 0 < theta <= 1 or cap <= 0:
        raise ValueError("require 0 < theta <= 1 and weak_ratio_cap > 0")

    raw_atoms = payload["auxiliary_atoms"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("auxiliary_atoms must be a nonempty list")
    atoms: list[tuple[Q, tuple[Q, ...]]] = []
    for index, atom in enumerate(raw_atoms):
        if not isinstance(atom, dict) or set(atom) != {"weight", "point"}:
            raise ValueError(f"auxiliary_atoms[{index}] must contain weight and point")
        weight = rational(atom["weight"], f"auxiliary_atoms[{index}].weight")
        if weight <= 0:
            raise ValueError(f"auxiliary_atoms[{index}].weight must be positive")
        atoms.append((weight, point(atom["point"], dimension, f"auxiliary_atoms[{index}].point")))
    total_weight = sum((weight for weight, _ in atoms), Q())
    if total_weight != 1:
        raise ValueError("auxiliary atom weights must sum to one")

    raw_balls = payload["source_balls"]
    if not isinstance(raw_balls, list) or not raw_balls:
        raise ValueError("source_balls must be a nonempty list")
    ids: set[str] = set()
    coverages: list[dict[str, Any]] = []
    for index, ball in enumerate(raw_balls):
        if not isinstance(ball, dict) or set(ball) != {"id", "center", "radius"}:
            raise ValueError(f"source_balls[{index}] must contain id, center, radius")
        identifier = ball["id"]
        if not isinstance(identifier, str) or not identifier or identifier in ids:
            raise ValueError("each source ball needs a distinct nonempty id")
        ids.add(identifier)
        center = point(ball["center"], dimension, f"source_balls[{index}].center")
        radius = rational(ball["radius"], f"source_balls[{index}].radius")
        if radius <= 0:
            raise ValueError(f"source_balls[{index}].radius must be positive")
        radius_squared = radius ** 2
        included = [atom_index for atom_index, (_, atom_point) in enumerate(atoms)
                    if distance_squared(atom_point, center) < radius_squared]
        boundary = [atom_index for atom_index, (_, atom_point) in enumerate(atoms)
                    if distance_squared(atom_point, center) == radius_squared]
        mass = sum((atoms[atom_index][0] for atom_index in included), Q())
        coverages.append({"id": identifier, "auxiliary_mass": render(mass),
                          "strictly_inside_atom_indices": included,
                          "boundary_atom_indices_excluded": boundary})

    achieved = min(Q(item["auxiliary_mass"]) for item in coverages)
    premise_holds = achieved >= theta
    cap_holds = cap ** (dimension - 2) >= 1 / theta ** 2
    status = "certified-fractional-piercing" if premise_holds and cap_holds else "rejected"
    return {
        "status": status,
        "dimension": dimension,
        "source_ball_count": len(coverages),
        "theta": render(theta),
        "achieved_minimum_auxiliary_mass": render(achieved),
        "weak_ratio_cap": render(cap),
        "cap_power_predicate": f"cap^{dimension - 2} >= theta^-2",
        "cap_power_lhs": render(cap ** (dimension - 2)),
        "cap_power_rhs": render(1 / theta ** 2),
        "source_ball_coverages": coverages,
        "joint_witness_conclusion": (
            "For every probability P and lambda>0, the set of centers admitting an open witness "
            "with P(B)>lambda*omega_n*r^n and the certified auxiliary probability mass at least theta "
            "satisfies lambda*|E| <= weak_ratio_cap."
        ) if premise_holds and cap_holds else None,
        "finite_list_conclusion": (
            "For the finite-list game whose source balls are exactly the supplied balls, the Round-214 "
            "argument gives V <= 1 + weak_ratio_cap."
        ) if premise_holds and cap_holds else None,
        "finite_list_cap": render(1 + cap) if premise_holds and cap_holds else None,
        "scope": (
            "The source balls are open. Boundary atoms are deliberately excluded. The checker verifies a supplied "
            "auxiliary probability and a rational upper cap for the potential estimate. It does not solve the "
            "fractional piercing linear program, construct the primary probability P, or measure a maximal level set."
        ),
    }, 0 if premise_holds and cap_holds else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        result, exit_code = validate(payload)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"invalid input: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
