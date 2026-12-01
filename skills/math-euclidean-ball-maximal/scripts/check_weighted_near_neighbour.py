#!/usr/bin/env python3
"""Certify a finite weighted near-neighbour graph with rational arithmetic."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an integer or a rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not a rational number") from exc


def text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def exact_keys(record: dict, keys: set[str], name: str) -> None:
    if set(record) != keys:
        raise ValueError(f"{name} must have exactly: {', '.join(sorted(keys))}")


def graph_components(ids: list[str], edges: list[tuple[str, str]]) -> list[list[str]]:
    adjacent = {identifier: [] for identifier in ids}
    for left, right in edges:
        adjacent[left].append(right)
        adjacent[right].append(left)
    found: set[str] = set()
    answer: list[list[str]] = []
    for root in ids:
        if root in found:
            continue
        stack = [root]
        found.add(root)
        part: list[str] = []
        while stack:
            vertex = stack.pop()
            part.append(vertex)
            for neighbour in adjacent[vertex]:
                if neighbour not in found:
                    found.add(neighbour)
                    stack.append(neighbour)
        answer.append(sorted(part))
    return sorted(answer, key=lambda item: (item[0], len(item)))


def check(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    input_keys = {"ambient_dimension", "threshold_normalization", "separation_multiplier", "require_resolved", "require_forest", "atoms"}
    exact_keys(data, input_keys, "input")
    n = data["ambient_dimension"]
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("ambient_dimension must be a positive integer")
    tau = rational(data["threshold_normalization"], "threshold_normalization")
    s = rational(data["separation_multiplier"], "separation_multiplier")
    if tau <= 0:
        raise ValueError("threshold_normalization = lambda omega_n must be positive")
    if s <= 1:
        raise ValueError("separation_multiplier s must be strictly greater than 1")
    if not isinstance(data["require_resolved"], bool) or not isinstance(data["require_forest"], bool):
        raise ValueError("require_resolved and require_forest must be booleans")
    if data["require_forest"] and not data["require_resolved"]:
        raise ValueError("require_forest requires require_resolved")
    if not isinstance(data["atoms"], list) or not data["atoms"]:
        raise ValueError("atoms must be a nonempty list")

    parsed = []
    atom_keys = {"id", "coordinate", "mass", "radius_squared_bounds"}
    ids: set[str] = set()
    coordinates: set[tuple[Fraction, ...]] = set()
    for index, raw in enumerate(data["atoms"]):
        if not isinstance(raw, dict):
            raise ValueError(f"atoms[{index}] must be an object")
        exact_keys(raw, atom_keys, f"atoms[{index}]")
        identifier = raw["id"]
        if not isinstance(identifier, str) or not identifier or identifier in ids:
            raise ValueError(f"atoms[{index}].id must be a distinct nonempty string")
        if not isinstance(raw["coordinate"], list) or len(raw["coordinate"]) != n:
            raise ValueError(f"atoms[{index}].coordinate must have dimension {n}")
        coordinate = tuple(rational(v, f"atoms[{index}].coordinate") for v in raw["coordinate"])
        if coordinate in coordinates:
            raise ValueError("distinct atoms must have distinct coordinates")
        mass = rational(raw["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        raw_bounds = raw["radius_squared_bounds"]
        if not isinstance(raw_bounds, list) or len(raw_bounds) != 2:
            raise ValueError(f"atoms[{index}].radius_squared_bounds must have two endpoints")
        lower = rational(raw_bounds[0], f"atoms[{index}].radius_squared_bounds[0]")
        upper = rational(raw_bounds[1], f"atoms[{index}].radius_squared_bounds[1]")
        if lower < 0 or lower > upper:
            raise ValueError(f"atoms[{index}] has invalid radius_squared_bounds")
        # rho^n = mass/tau, hence (rho^2)^n = (mass/tau)^2.
        if not lower ** n <= (mass / tau) ** 2 <= upper ** n:
            raise ValueError(f"atoms[{index}].radius_squared_bounds do not enclose rho^2")
        ids.add(identifier)
        coordinates.add(coordinate)
        parsed.append((identifier, coordinate, mass, lower, upper))

    pairs = []
    edges: list[tuple[str, str]] = []
    unresolved = []
    for left, right in combinations(parsed, 2):
        left_id, left_x, _, left_lo, left_hi = left
        right_id, right_x, _, right_lo, right_hi = right
        distance_squared = sum((x - y) ** 2 for x, y in zip(left_x, right_x))
        threshold_lower = s ** 2 * (left_lo + right_lo)
        threshold_upper = s ** 2 * (left_hi + right_hi)
        if distance_squared < threshold_lower:
            classification = "edge"
            edges.append((left_id, right_id))
        elif distance_squared >= threshold_upper:
            classification = "nonedge"  # Equality is a nonedge: the relation is strict.
        else:
            classification = "unresolved"
            unresolved.append([left_id, right_id])
        pairs.append({"left": left_id, "right": right_id, "distance_squared": text(distance_squared), "threshold_lower": text(threshold_lower), "threshold_upper": text(threshold_upper), "classification": classification})
    if unresolved and data["require_resolved"]:
        raise ValueError("unresolved threshold pair(s): " + ", ".join("/".join(pair) for pair in unresolved))

    identifiers = [row[0] for row in parsed]
    result = {
        "status": "certified" if not unresolved else "partial-bounds",
        "ambient_dimension": n,
        "threshold_normalization": text(tau),
        "separation_multiplier": text(s),
        "atom_count": len(parsed),
        "total_mass": text(sum(row[2] for row in parsed)),
        "pairs": pairs,
        "certain_edges": [list(edge) for edge in edges],
        "unresolved_pairs": unresolved,
        "graph_certified": not unresolved,
        "finite_scope": "Finite strict-relation certificate only; it does not establish an n-to-infinity weak-type estimate or its quantitative hypotheses.",
    }
    if not unresolved:
        parts = graph_components(identifiers, edges)
        degree = {identifier: 0 for identifier in identifiers}
        for left, right in edges:
            degree[left] += 1
            degree[right] += 1
        forest = len(edges) == len(identifiers) - len(parts)
        result.update({"components": parts, "component_count": len(parts), "maximum_degree": max(degree.values()), "is_forest": forest})
        if data["require_forest"] and not forest:
            raise ValueError("near-neighbour graph is not a forest")
    else:
        result.update({"components": None, "component_count": None, "maximum_degree": None, "is_forest": None})
    return result


def self_test() -> None:
    examples = Path(__file__).resolve().parent.parent / "examples"
    path = check(json.loads((examples / "weighted-near-neighbour-path.json").read_text()))
    assert path["certain_edges"] == [["a", "b"], ["b", "c"], ["c", "d"]]
    assert path["is_forest"] and path["maximum_degree"] == 2
    equality = check(json.loads((examples / "weighted-near-neighbour-equality-nonedge.json").read_text()))
    assert equality["certain_edges"] == [] and equality["pairs"][0]["classification"] == "nonedge"
    partial = check(json.loads((examples / "weighted-near-neighbour-unresolved-bounds.json").read_text()))
    assert partial["status"] == "partial-bounds" and partial["unresolved_pairs"] == [["a", "b"]]
    try:
        check(json.loads((examples / "weighted-near-neighbour-rejected-cycle.json").read_text()))
    except ValueError as exc:
        assert "not a forest" in str(exc)
    else:
        raise AssertionError("cycle fixture should be rejected")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
            print("weighted near-neighbour self-test: PASS")
            return 0
        if args.input is None:
            parser.error("--input is required unless --self-test is used")
        print(json.dumps(check(json.loads(args.input.read_text())), indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"check_weighted_near_neighbour: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
