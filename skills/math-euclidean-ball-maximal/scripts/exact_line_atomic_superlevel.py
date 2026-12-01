#!/usr/bin/env python3
"""Compute the exact strict centered-ball superlevel set for finite atoms on R."""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact rational, never a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} must be an exact rational") from error


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def merged_atoms(raw: Any) -> list[tuple[Q, Q]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("atoms must be a nonempty list")
    combined: defaultdict[Q, Q] = defaultdict(Q)
    for number, atom in enumerate(raw):
        if not isinstance(atom, dict) or set(atom) != {"position", "mass"}:
            raise ValueError(f"atoms[{number}] needs exactly position and mass")
        position = rational(atom["position"], f"atoms[{number}].position")
        mass = rational(atom["mass"], f"atoms[{number}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{number}].mass must be positive")
        combined[position] += mass
    return sorted(combined.items())


def direct_query_oracle(atoms: list[tuple[Q, Q]], tau: Q, point: Q) -> dict[str, Any]:
    """Independently scan all distinct open-ball radii at one point."""
    by_distance: defaultdict[Q, Q] = defaultdict(Q)
    for position, mass in atoms:
        by_distance[abs(position - point)] += mass
    if Q() in by_distance:
        return {"point": show(point), "strict_superlevel": True,
                "reason": "an atom at the query point is captured by arbitrarily small open balls"}
    running = Q()
    rows = []
    for distance, mass in sorted(by_distance.items()):
        running += mass
        accepted = running > tau * distance
        rows.append({"distance": show(distance), "mass_at_distance": show(mass),
                     "captured_mass_after_tie": show(running), "strict_test": accepted})
        if accepted:
            return {"point": show(point), "strict_superlevel": True,
                    "witness_radius_infimum": show(distance), "radial_scan": rows}
    return {"point": show(point), "strict_superlevel": False, "radial_scan": rows}


def candidate_intervals(atoms: list[tuple[Q, Q]], tau: Q) -> list[dict[str, Any]]:
    prefix = [Q()]
    for _, mass in atoms:
        prefix.append(prefix[-1] + mass)
    answer: list[dict[str, Any]] = []
    for left_index, (left_point, _) in enumerate(atoms):
        for right_index in range(left_index, len(atoms)):
            right_point = atoms[right_index][0]
            mass = prefix[right_index + 1] - prefix[left_index]
            left = right_point - mass / tau
            right = left_point + mass / tau
            if left < right:
                answer.append({"left": left, "right": right, "first_atom": left_index,
                               "last_atom": right_index, "captured_mass": mass})
    return answer


def disjoint_open_union(candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    ordered = sorted(candidates, key=lambda row: (row["left"], row["right"]))
    pieces: list[dict[str, Any]] = []
    for row in ordered:
        if pieces and row["left"] < pieces[-1]["right"]:
            pieces[-1]["right"] = max(pieces[-1]["right"], row["right"])
            pieces[-1]["candidate_count"] += 1
            continue
        pieces.append({"left": row["left"], "right": row["right"], "candidate_count": 1})
    return pieces


def certificate(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict) or set(data) - {"tau", "atoms", "queries"}:
        raise ValueError("input needs tau, atoms, and optional queries")
    tau = rational(data.get("tau"), "tau")
    if tau <= 0:
        raise ValueError("tau must be positive")
    atoms = merged_atoms(data.get("atoms"))
    candidates = candidate_intervals(atoms, tau)
    pieces = disjoint_open_union(candidates)
    length = sum((row["right"] - row["left"] for row in pieces), Q())
    total = sum((mass for _, mass in atoms), Q())
    queries = data.get("queries", [])
    if not isinstance(queries, list):
        raise ValueError("queries must be a list when supplied")
    query_rows = [direct_query_oracle(atoms, tau, rational(point, f"queries[{i}]"))
                  for i, point in enumerate(queries)]
    return {
        "status": "exact-finite-line-superlevel",
        "ambient_dimension": 1,
        "strict_open_ball": True,
        "tau": show(tau),
        "input_atom_count": len(data["atoms"]),
        "merged_atoms": [{"position": show(point), "mass": show(mass)} for point, mass in atoms],
        "total_mass": show(total),
        "candidate_interval_count": len(candidates),
        "strict_superlevel_open_components": [
            {"left": show(row["left"]), "right": show(row["right"]),
             "candidate_count": row["candidate_count"]} for row in pieces
        ],
        "touching_intervals_remain_separate": True,
        "strict_superlevel_lebesgue_measure": show(length),
        "normalized_weak_quotient": show(tau * length / (2 * total)),
        "normalization": "(tau/2) * |{M_B^c mu > tau/2}| / mu(R)",
        "point_queries": query_rows,
        "method": "all contiguous captured atom blocks and an independent distance-tie radial scan",
        "scope_limit": "Exact only for a finite positive atomic measure on the real line. It is not a general-dimensional maximal inequality or the centered weak-type constant.",
    }


def self_test() -> dict[str, Any]:
    separated = certificate({"tau": 2, "atoms": [{"position": 0, "mass": 1}, {"position": 2, "mass": 1}],
                             "queries": [1, 0]})
    merged = certificate({"tau": 1, "atoms": [{"position": 0, "mass": 1}, {"position": 0, "mass": 2},
                                                   {"position": 3, "mass": 1}], "queries": [1, "3/2"]})
    holes = certificate({"tau": 1, "atoms": [{"position": 0, "mass": 1}, {"position": 3, "mass": 1}],
                          "queries": [1, 2, "3/2"]})
    assert separated["strict_superlevel_open_components"] == [
        {"left": "-1/2", "right": "1/2", "candidate_count": 1},
        {"left": "3/2", "right": "5/2", "candidate_count": 1},
    ]
    assert [row["strict_superlevel"] for row in separated["point_queries"]] == [False, True]
    assert merged["merged_atoms"][0]["mass"] == "3"
    assert merged["point_queries"][0]["strict_superlevel"]
    assert [row["strict_superlevel"] for row in holes["point_queries"]] == [False, False, True]
    return {"status": "self-test", "separated_measure": separated["strict_superlevel_lebesgue_measure"],
            "duplicate_mass": merged["merged_atoms"][0]["mass"], "tie_checked": True,
            "touching_holes_checked": True, "all_checks_passed": True}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result = self_test() if args.self_test else certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (ArithmeticError, OSError, TypeError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
