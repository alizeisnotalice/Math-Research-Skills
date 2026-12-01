#!/usr/bin/env python3
"""Bound the fixed-query centered maximal value for a finite orbit mixture."""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
import heapq
import json
from pathlib import Path
import sys
from typing import Any

from certify_axial_orbit_ball_mass import certificate, orbit_cap, rational, read_case, show


Q = Fraction


def enclose(data: dict[str, Any], absolute_gap: Q, max_splits: int, cap_bits: int = 32) -> dict[str, Any]:
    """Enclose the square of sup_R mass(B(x,R))/R**d over every R > 0."""
    if not isinstance(data, dict) or {"ball_squared_radius", "claimed_mass_lower"} & data.keys():
        raise ValueError("provide the orbit geometry without ball_squared_radius or claimed_mass_lower")
    if absolute_gap <= 0:
        raise ValueError("absolute gap must be positive")
    if type(max_splits) is not int or max_splits < 0:
        raise ValueError("max splits must be a nonnegative integer")
    if type(cap_bits) is not int or cap_bits < 1:
        raise ValueError("cap bits must be a positive integer")
    parsed, _ = certificate({**data, "ball_squared_radius": 1, "claimed_mass_lower": 0})
    dimension = parsed["ambient_dimension"]
    transverse = parsed["transverse_dimension"]
    query_radius = Q(data["query_transverse_radius"])
    orbits = [
        (Q(row["axial_squared_distance"]), Q(row["transverse_radius"]), Q(row["mass"]))
        for row in parsed["atom_certificates"]
    ]
    near = min(axial + (query_radius - radius)**2 for axial, radius, _ in orbits)
    if near == 0:
        return {
            "status": "infinite-at-query",
            "minimum_squared_support_distance": "0",
            "ambient_dimension": dimension,
            "squared_normalized_maximal_value": "infinite",
        }
    far = max(axial + (query_radius + radius)**2 for axial, radius, _ in orbits)
    total_mass = sum((mass for _, _, mass in orbits), Q())

    @lru_cache(maxsize=None)
    def mass_at(squared_radius: Q) -> tuple[Q, Q]:
        if squared_radius <= near:
            return Q(), Q()
        if squared_radius > far:
            return total_mass, total_mass
        lower, upper = Q(), Q()
        for axial, radius, mass in orbits:
            cap = orbit_cap(transverse, query_radius, radius, axial, squared_radius, cap_bits=cap_bits)
            lower += mass * Q(cap["mass_fraction_lower"])
            upper += mass * Q(cap["mass_fraction_upper"])
        return lower, upper

    def score(mass: Q, squared_radius: Q) -> Q:
        return mass**2 / squared_radius**dimension

    cutoff = 2 * far
    best_radius = cutoff
    best_score = score(total_mass, cutoff)
    frontier = []

    def add_interval(left: Q, right: Q) -> None:
        _, mass_upper = mass_at(right)
        upper = score(mass_upper, left)
        if upper > best_score:
            heapq.heappush(frontier, (-upper, left, right))

    # Splitting initially at all distances of tangency also isolates jumps from
    # singleton and two-point orbits. Endpoints retain open-ball semantics.
    knots = sorted({
        near, cutoff,
        *(axial + (query_radius - radius)**2 for axial, radius, _ in orbits),
        *(axial + (query_radius + radius)**2 for axial, radius, _ in orbits),
    })
    for knot in knots:
        candidate = score(mass_at(knot)[0], knot)
        if candidate > best_score:
            best_radius, best_score = knot, candidate
    for left, right in zip(knots, knots[1:]):
        add_interval(left, right)

    splits = 0
    while frontier and splits < max_splits and -frontier[0][0] - best_score > absolute_gap:
        _, left, right = heapq.heappop(frontier)
        midpoint = (left + right) / 2
        midpoint_score = score(mass_at(midpoint)[0], midpoint)
        if midpoint_score > best_score:
            best_radius, best_score = midpoint, midpoint_score
        add_interval(left, midpoint)
        add_interval(midpoint, right)
        splits += 1

    upper = max(best_score, -frontier[0][0]) if frontier else best_score
    return {
        "status": "gap-certified" if upper - best_score <= absolute_gap else "gap-budget-exhausted",
        "ambient_dimension": dimension,
        "minimum_squared_support_distance": show(near),
        "searched_squared_radius_interval": [show(near), show(cutoff)],
        "best_witness_squared_radius": show(best_radius),
        "best_witness_mass_interval": list(map(show, mass_at(best_radius))),
        "squared_normalized_maximal_value_interval": [show(best_score), show(upper)],
        "requested_absolute_gap": show(absolute_gap),
        "certified_absolute_gap": show(upper - best_score),
        "subdivisions": splits,
        "radius_evaluations": mass_at.cache_info().currsize,
        "cap_precision_bits": cap_bits,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--absolute-gap", default="1/1000000")
    parser.add_argument("--max-splits", default=2048, type=int)
    parser.add_argument("--cap-bits", default=32, type=int)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = enclose(read_case(args.input), rational(args.absolute_gap, "absolute gap"),
                         args.max_splits, args.cap_bits)
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
