#!/usr/bin/env python3
"""Exactly maximize a fixed-query orbit mixture in transverse dimension three."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from certify_axial_orbit_ball_mass import certificate, read_case, rational, show


Q = Fraction


def score(mass: Q, squared_radius: Q, dimension: int) -> Q:
    return mass * mass / squared_radius ** dimension


def parse(data: dict[str, Any]) -> tuple[int, Q, list[tuple[Q, Q, Q]]]:
    """Validate the shared orbit schema after omitting single-ball claims."""
    forbidden = {"ball_squared_radius", "claimed_mass_lower"}
    if not isinstance(data, dict) or forbidden & data.keys():
        raise ValueError("input is the orbit geometry without a ball radius or mass claim")
    checked, _ = certificate({**data, "ball_squared_radius": 1, "claimed_mass_lower": 0})
    if checked["transverse_dimension"] != 3:
        raise ValueError("this exact optimizer requires transverse_dimension equal to 3")
    return (
        checked["ambient_dimension"],
        Q(data["query_transverse_radius"]),
        [(Q(row["axial_squared_distance"]), Q(row["transverse_radius"]), Q(row["mass"]))
         for row in checked["atom_certificates"]],
    )


def exact_maximum(data: dict[str, Any]) -> dict[str, Any]:
    """Maximize the square of the normalized pointwise average exactly."""
    dimension, radial_query, orbits = parse(data)
    near = min(axial + (radial_query - radius) ** 2 for axial, radius, _ in orbits)
    if near == 0:
        return {
            "status": "infinite-at-query", "ambient_dimension": dimension,
            "transverse_dimension": 3, "minimum_squared_support_distance": "0",
            "squared_normalized_maximal_value": "infinite",
            "scope_limit": "A source orbit meets the query. This is a fixed-query statement.",
        }

    slope_change: dict[Q, Q] = defaultdict(Q)
    mass_jump: dict[Q, Q] = defaultdict(Q)
    for axial, radius, mass in orbits:
        start = axial + (radial_query - radius) ** 2
        finish = axial + (radial_query + radius) ** 2
        if start == finish:
            mass_jump[start] += mass
        else:
            change = mass / (finish - start)
            slope_change[start] += change
            slope_change[finish] -= change
    knots = sorted(slope_change.keys() | mass_jump.keys())
    candidates: list[tuple[Q, bool, Q, Q, str]] = []

    def add(value: Q, mass: Q, attained: bool, location: str) -> None:
        candidates.append((score(mass, value, dimension), attained, value, mass, location))

    slope, mass = Q(), Q()
    for index, left in enumerate(knots):
        # The mass just below the knot also equals the open-ball mass at the knot.
        add(left, mass, True, "open-ball-knot")
        jump = mass_jump.get(left, Q())
        if jump:
            mass += jump
            add(left, mass, False, "right-limit")
        slope += slope_change.get(left, Q())
        if index + 1 == len(knots):
            break
        right = knots[index + 1]
        if slope:
            intercept = mass - slope * left
            stationary = dimension * intercept / ((2 - dimension) * slope)
            if left < stationary < right:
                add(stationary, mass + slope * (stationary - left), True, "interior-stationary")
        mass += slope * (right - left)
    # Beyond the last knot the full mass is constant and the score decreases.
    best_score, attained, witness, witness_mass, location = max(candidates)
    return {
        "status": "exact-rational-supremum", "ambient_dimension": dimension,
        "transverse_dimension": 3, "strict_open_ball": True,
        "minimum_squared_support_distance": show(near),
        "squared_normalized_maximal_value": show(best_score),
        "witness_squared_radius": show(witness),
        "witness_mass": show(witness_mass),
        "supremum_attained": attained,
        "winning_location": location,
        "tangency_knots": [show(value) for value in knots],
        "candidate_count": len(candidates),
        "scope_limit": "This is exact only for finite mixtures with transverse dimension three at one query.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(exact_maximum(read_case(args.input)), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
