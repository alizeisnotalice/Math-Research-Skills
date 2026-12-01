#!/usr/bin/env python3
"""Exact finite certificates for the R240 critical-neighbor potential gate."""

from __future__ import annotations

import argparse
from decimal import Decimal
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
from typing import Any


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational, not a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, list):
        return [show(item) for item in value]
    return value


def distance2(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(left, right, strict=True)), Q())


def parse(data: Any) -> tuple[int, tuple[Q, ...], Q, Q, list[tuple[Q, tuple[Q, ...]]], list[tuple[int, int]]]:
    required = {"dimension", "query_center", "radius_squared", "atoms", "edges"}
    allowed = required | {"source_mass"}
    if not isinstance(data, dict) or set(data) - allowed or not required <= set(data):
        raise ValueError("input fields are dimension, query_center, radius_squared, atoms, edges, and optional source_mass")
    dimension = data["dimension"]
    if type(dimension) is not int or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    center_raw = data["query_center"]
    if not isinstance(center_raw, list) or len(center_raw) != dimension:
        raise ValueError("query_center must have dimension coordinates")
    center = tuple(rational(value, f"query_center[{index}]") for index, value in enumerate(center_raw))
    radius2 = rational(data["radius_squared"], "radius_squared")
    if radius2 <= 0:
        raise ValueError("radius_squared must be positive")
    source_mass = rational(data.get("source_mass", "1"), "source_mass")
    if source_mass <= 0:
        raise ValueError("source_mass must be positive")
    raw_atoms = data["atoms"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms: list[tuple[Q, tuple[Q, ...]]] = []
    for index, atom in enumerate(raw_atoms):
        if not isinstance(atom, dict) or set(atom) != {"weight", "point"}:
            raise ValueError(f"atoms[{index}] must have weight and point only")
        weight = rational(atom["weight"], f"atoms[{index}].weight")
        if weight <= 0:
            raise ValueError(f"atoms[{index}].weight must be positive")
        raw_point = atom["point"]
        if not isinstance(raw_point, list) or len(raw_point) != dimension:
            raise ValueError(f"atoms[{index}].point must have dimension coordinates")
        point = tuple(rational(value, f"atoms[{index}].point[{axis}]") for axis, value in enumerate(raw_point))
        if distance2(point, center) > radius2:
            raise ValueError(f"atoms[{index}] is outside the closed query ball")
        atoms.append((weight, point))
    if sum((weight for weight, _ in atoms), Q()) != 1:
        raise ValueError("atom weights must sum to one exactly")
    raw_edges = data["edges"]
    if not isinstance(raw_edges, list) or not raw_edges:
        raise ValueError("edges must be a nonempty list of unordered index pairs")
    edges: list[tuple[int, int]] = []
    seen: set[tuple[int, int]] = set()
    for index, edge in enumerate(raw_edges):
        if not isinstance(edge, list) or len(edge) != 2 or any(type(item) is not int for item in edge):
            raise ValueError(f"edges[{index}] must be two integer indices")
        left, right = edge
        if not (0 <= left < len(atoms) and 0 <= right < len(atoms)):
            raise ValueError(f"edges[{index}] has an atom index out of range")
        canonical = (min(left, right), max(left, right))
        if canonical in seen:
            raise ValueError("edges must not repeat an unordered pair")
        seen.add(canonical)
        edges.append(canonical)
    return dimension, center, radius2, source_mass, atoms, edges


def orientations(edges: list[tuple[int, int]]) -> dict[int, list[int]]:
    result: dict[int, list[int]] = {}
    for left, right in edges:
        result.setdefault(left, []).append(right)
        if left != right:
            result.setdefault(right, []).append(left)
    return result


def maximum_cycle_mean(vertex_count: int, edges: list[tuple[int, int, Q]]) -> Q:
    """Karp's exact maximum-cycle-mean formula, with a zero super-source."""
    values: list[list[Q | None]] = [[Q()] * vertex_count]
    for _ in range(vertex_count):
        row: list[Q | None] = [None] * vertex_count
        for start, end, weight in edges:
            previous = values[-1][start]
            if previous is not None:
                candidate = previous + weight
                if row[end] is None or candidate > row[end]:
                    row[end] = candidate
        values.append(row)
    candidates: list[Q] = []
    for vertex in range(vertex_count):
        terminal = values[vertex_count][vertex]
        if terminal is not None:
            candidates.append(min((terminal - values[length][vertex]) / (vertex_count - length)
                                  for length in range(vertex_count)
                                  if values[length][vertex] is not None))
    if not candidates:
        raise ArithmeticError("the nonempty relation produced no directed cycle")
    return max(candidates)


def feasible_potential(vertex_count: int, edges: list[tuple[int, int, Q, dict[str, Any]]]) -> tuple[list[Q] | None, list[dict[str, Any]] | None]:
    """Return b or an oriented positive c-cycle (a negative standard-constraint cycle)."""
    potential = [Q()] * vertex_count
    predecessor: list[int | None] = [None] * vertex_count
    changed: int | None = None
    for _ in range(vertex_count):
        changed = None
        for edge_index, (start, end, weight, _) in enumerate(edges):
            candidate = potential[start] + weight
            if candidate > potential[end]:
                potential[end] = candidate
                predecessor[end] = edge_index
                changed = end
        if changed is None:
            return potential, None
    assert changed is not None
    vertex = changed
    for _ in range(vertex_count):
        edge_index = predecessor[vertex]
        if edge_index is None:
            raise ArithmeticError("missing predecessor while extracting a positive cycle")
        vertex = edges[edge_index][0]
    start = vertex
    reverse_cycle: list[int] = []
    while True:
        edge_index = predecessor[vertex]
        if edge_index is None:
            raise ArithmeticError("missing predecessor in extracted cycle")
        reverse_cycle.append(edge_index)
        vertex = edges[edge_index][0]
        if vertex == start:
            break
        if len(reverse_cycle) > vertex_count:
            raise ArithmeticError("cycle extraction did not close")
    cycle = list(reversed(reverse_cycle))
    witness = []
    for edge_index in cycle:
        start, end, weight, origin = edges[edge_index]
        witness.append({"from": start, "to": end, "increment": weight, **origin})
    if sum((edge["increment"] for edge in witness), Q()) <= 0:
        raise ArithmeticError("extracted cycle was not positive")
    return None, witness


def certify(data: Any) -> tuple[dict[str, Any], int]:
    dimension, center, radius2, source_mass, atoms, undirected_edges = parse(data)
    neighbor_map = orientations(undirected_edges)
    points = [point for _, point in atoms]
    constraints: list[tuple[int, int, Q, dict[str, Any]]] = []
    raw_cycle_edges: list[tuple[int, int, Q]] = []
    for source, neighbors in sorted(neighbor_map.items()):
        for target, target_point in enumerate(points):
            values = [(distance2(target_point, points[neighbor]) - distance2(target_point, points[source]) / 2, neighbor)
                      for neighbor in neighbors]
            level = max(value for value, _ in values)
            maximizing_neighbors = [neighbor for value, neighbor in values if value == level]
            # (1) says b(target)-b(source) >= level-radius_squared.
            origin = {"B_entry": level, "maximizing_neighbors": maximizing_neighbors}
            constraints.append((source, target, level - radius2, origin))
            raw_cycle_edges.append((source, target, level))
    needed_radius2 = maximum_cycle_mean(len(atoms), raw_cycle_edges)
    potential, cycle = feasible_potential(len(atoms), constraints)
    pair_mass = sum((atoms[left][0] * atoms[right][0] * (1 if left == right else 2)
                     for left, right in undirected_edges), Q())
    base: dict[str, Any] = {
        "dimension": dimension,
        "query_center": list(center),
        "radius_squared": radius2,
        "source_mass": source_mass,
        "atom_count": len(atoms),
        "undirected_relation_edges": undirected_edges,
        "relation_pair_mass_A": pair_mass,
        "weighted_R240_score_numerator_mA": source_mass * pair_mass,
        "exact_required_radius_squared": needed_radius2,
        "difference_constraint_convention": "b(to)-b(from) >= increment; equivalently b(from)-b(to) <= -increment",
        "conditional_ordinary_witness_weak_constant_upper": 2 / pair_mass,
        "conditional_bound_scope": (
            "If every strict ordinary witness in a chosen family admits an R240 relation with pair mass at least A, "
            "then the R240 union bound for that family is 2/A; this single finite certificate does not establish that premise."
        ),
    }
    if potential is not None:
        residuals = [potential[end] - potential[start] - weight for start, end, weight, _ in constraints]
        if min(residuals) < 0 or radius2 < needed_radius2:
            raise ArithmeticError("internal feasible-potential consistency failure")
        return {
            **base,
            "status": "certified-feasible-potential",
            "potential_b": potential,
            "smallest_constraint_slack": min(residuals),
            "scope": (
                "This is an exact finite atomic check of R240 condition (1) for the supplied query, normalized source, "
                "and symmetric relation. It certifies neither a general Euclidean-ball weak-type bound nor the R241 cube barrier."
            ),
        }, 0
    assert cycle is not None
    cycle_sum = sum((edge["increment"] for edge in cycle), Q())
    return {
        **base,
        "status": "rejected-positive-cycle",
        "negative_cycle_in_standard_difference_constraints": cycle,
        "cycle_increment_sum": cycle_sum,
        "cycle_mean_radius_squared_lower_bound": radius2 + cycle_sum / len(cycle),
        "scope": "The displayed oriented cycle violates the supplied radius; it is a negative cycle after rewriting the constraints as b(from)-b(to) <= -increment.",
    }, 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"), parse_float=Decimal)
        result, code = certify(data)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc
    print(json.dumps(show(result), indent=2, sort_keys=True))
    raise SystemExit(code)


if __name__ == "__main__":
    main()
