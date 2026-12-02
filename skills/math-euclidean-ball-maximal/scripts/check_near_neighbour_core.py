#!/usr/bin/env python3
"""Exact finite R317 certificate for G, same-scale H, and the K-core of G."""

from __future__ import annotations

import argparse
import heapq
import json
import sys
from fractions import Fraction
from pathlib import Path


INPUT_KEYS = {
    "ambient_dimension",
    "threshold_normalization",
    "same_scale_multiplier",
    "original_fractional_chromatic_upper",
    "core_threshold",
    "atoms",
    "G_edges",
}
ATOM_KEYS = {"id", "mass", "radius_n_power"}


def parse_rational(value: object, field_name: str) -> Fraction:
    """Accept only exact integer or rational-string JSON values."""
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{field_name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{field_name} is not rational") from error


def rational_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def require_exact_keys(record: object, expected: set[str], field_name: str) -> dict:
    if not isinstance(record, dict) or set(record) != expected:
        expected_text = ", ".join(sorted(expected))
        raise ValueError(f"{field_name} must have exactly: {expected_text}")
    return record


def make_adjacency(vertex_ids: list[str], edges: list[tuple[str, str]]) -> dict[str, set[str]]:
    adjacency = {vertex_id: set() for vertex_id in vertex_ids}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    return adjacency


def parse_edges(raw_edges: object, known_ids: set[str]) -> list[tuple[str, str]]:
    if not isinstance(raw_edges, list):
        raise ValueError("G_edges must be a list")
    unique_edges: set[tuple[str, str]] = set()
    for index, raw_edge in enumerate(raw_edges):
        if (
            not isinstance(raw_edge, list)
            or len(raw_edge) != 2
            or not all(isinstance(vertex_id, str) for vertex_id in raw_edge)
        ):
            raise ValueError(f"G_edges[{index}] must be a two-id list")
        left, right = raw_edge
        if left == right or left not in known_ids or right not in known_ids:
            raise ValueError(f"G_edges[{index}] has an invalid endpoint")
        edge = tuple(sorted((left, right)))
        if edge in unique_edges:
            raise ValueError(f"G_edges[{index}] repeats an edge")
        unique_edges.add(edge)
    return sorted(unique_edges)


def weighted_average_degree(
    vertex_ids: list[str],
    edges: list[tuple[str, str]],
    mass: dict[str, Fraction],
    total_mass: Fraction,
) -> Fraction:
    adjacency = make_adjacency(vertex_ids, edges)
    return sum(mass[vertex_id] * len(adjacency[vertex_id]) for vertex_id in vertex_ids) / total_mass


def degeneracy_certificate(
    vertex_ids: list[str],
    edges: list[tuple[str, str]],
    mass: dict[str, Fraction],
    total_mass: Fraction,
) -> dict:
    """Use lazy heap updates to construct a deterministic min-degree deletion order."""
    adjacency = make_adjacency(vertex_ids, edges)
    degrees = {vertex_id: len(adjacency[vertex_id]) for vertex_id in vertex_ids}
    heap = [(degree, vertex_id) for vertex_id, degree in degrees.items()]
    heapq.heapify(heap)
    live = set(vertex_ids)
    deletion_order: list[dict] = []
    oriented_edges: list[list[str]] = []
    maximum_remaining_degree = 0

    while heap:
        degree, vertex_id = heapq.heappop(heap)
        if vertex_id not in live or degree != degrees[vertex_id]:
            continue
        later_neighbours = sorted(adjacency[vertex_id] & live)
        if len(later_neighbours) != degree:
            raise AssertionError("lazy degree invariant failed")
        maximum_remaining_degree = max(maximum_remaining_degree, degree)
        deletion_order.append({"id": vertex_id, "remaining_degree": degree})
        for neighbour in later_neighbours:
            oriented_edges.append([vertex_id, neighbour])
            degrees[neighbour] -= 1
            heapq.heappush(heap, (degrees[neighbour], neighbour))
        live.remove(vertex_id)

    outdegrees = {vertex_id: 0 for vertex_id in vertex_ids}
    for source, _ in oriented_edges:
        outdegrees[source] += 1
    weighted_oriented_sum = sum(
        mass[source] + mass[target] for source, target in oriented_edges
    ) / total_mass
    return {
        "value": maximum_remaining_degree,
        "deletion_order": deletion_order,
        "orientation_earlier_to_later": oriented_edges,
        "orientation_outdegrees": outdegrees,
        "orientation_max_outdegree": max(outdegrees.values(), default=0),
        "weighted_oriented_edge_sum_over_total_mass": rational_text(weighted_oriented_sum),
    }


def original_graph_k_core(
    vertex_ids: list[str],
    edges: list[tuple[str, str]],
    mass: dict[str, Fraction],
    total_mass: Fraction,
    threshold: int,
) -> dict:
    """Parallel-peel current degrees < threshold, updating degrees incrementally."""
    adjacency = make_adjacency(vertex_ids, edges)
    degrees = {vertex_id: len(adjacency[vertex_id]) for vertex_id in vertex_ids}
    live = set(vertex_ids)
    frontier = {vertex_id for vertex_id in vertex_ids if degrees[vertex_id] < threshold}
    peeling_rounds: list[list[str]] = []

    while frontier:
        current_round = sorted(frontier)
        peeling_rounds.append(current_round)
        next_frontier: set[str] = set()
        for vertex_id in current_round:
            if vertex_id not in live:
                continue
            live.remove(vertex_id)
        for vertex_id in current_round:
            for neighbour in adjacency[vertex_id]:
                if neighbour in live:
                    degrees[neighbour] -= 1
                    if degrees[neighbour] < threshold:
                        next_frontier.add(neighbour)
        frontier = next_frontier

    vertices = sorted(live)
    core_mass = sum(mass[vertex_id] for vertex_id in vertices)
    return {
        "threshold": threshold,
        "vertices": vertices,
        "removed_by_parallel_peeling_round": peeling_rounds,
        "mass": rational_text(core_mass),
        "remaining_mass_ratio": rational_text(core_mass / total_mass),
    }


def check(data: object) -> dict:
    data = require_exact_keys(data, INPUT_KEYS, "input")
    dimension = data["ambient_dimension"]
    core_threshold = data["core_threshold"]
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("ambient_dimension must be a positive integer")
    if isinstance(core_threshold, bool) or not isinstance(core_threshold, int) or core_threshold < 1:
        raise ValueError("core_threshold must be a positive integer")

    normalization = parse_rational(data["threshold_normalization"], "threshold_normalization")
    scale_multiplier = parse_rational(data["same_scale_multiplier"], "same_scale_multiplier")
    fractional_chromatic_upper = parse_rational(
        data["original_fractional_chromatic_upper"],
        "original_fractional_chromatic_upper",
    )
    if normalization <= 0 or scale_multiplier <= 1 or fractional_chromatic_upper < 1:
        raise ValueError(
            "threshold_normalization > 0, same_scale_multiplier > 1, and "
            "original_fractional_chromatic_upper >= 1 are required"
        )
    if not isinstance(data["atoms"], list) or not data["atoms"]:
        raise ValueError("atoms must be a nonempty list")

    vertex_ids: list[str] = []
    mass: dict[str, Fraction] = {}
    radius_n_power: dict[str, Fraction] = {}
    for index, raw_atom in enumerate(data["atoms"]):
        atom = require_exact_keys(raw_atom, ATOM_KEYS, f"atoms[{index}]")
        vertex_id = atom["id"]
        if not isinstance(vertex_id, str) or not vertex_id or vertex_id in mass:
            raise ValueError(f"atoms[{index}].id must be distinct and nonempty")
        weight = parse_rational(atom["mass"], f"atoms[{index}].mass")
        rho_to_n = parse_rational(atom["radius_n_power"], f"atoms[{index}].radius_n_power")
        if weight <= 0 or rho_to_n <= 0:
            raise ValueError(f"atoms[{index}] must have positive mass and radius_n_power")
        if rho_to_n != weight / normalization:
            raise ValueError(
                f"atoms[{index}].radius_n_power must equal mass / threshold_normalization"
            )
        vertex_ids.append(vertex_id)
        mass[vertex_id] = weight
        radius_n_power[vertex_id] = rho_to_n

    original_edges = parse_edges(data["G_edges"], set(vertex_ids))
    total_mass = sum(mass.values())
    multiplier_to_dimension = scale_multiplier**dimension
    same_scale_edges: list[tuple[str, str]] = []
    excluded_edges: list[list[str]] = []
    for left, right in original_edges:
        # rho_max <= b rho_min iff rho_max^n <= b^n rho_min^n, exactly.
        if max(radius_n_power[left], radius_n_power[right]) <= multiplier_to_dimension * min(
            radius_n_power[left], radius_n_power[right]
        ):
            same_scale_edges.append((left, right))
        else:
            excluded_edges.append([left, right])

    original_degree = weighted_average_degree(vertex_ids, original_edges, mass, total_mass)
    same_scale_degree = weighted_average_degree(vertex_ids, same_scale_edges, mass, total_mass)
    degeneracy = degeneracy_certificate(vertex_ids, same_scale_edges, mass, total_mass)
    oriented_sum = parse_rational(
        degeneracy["weighted_oriented_edge_sum_over_total_mass"],
        "internal orientation",
    )
    if oriented_sum != same_scale_degree:
        raise AssertionError("oriented-edge accounting does not equal weighted degree")
    if degeneracy["orientation_max_outdegree"] > degeneracy["value"]:
        raise AssertionError("orientation exceeds degeneracy")
    orientation_bound = (1 + multiplier_to_dimension) * degeneracy["value"]
    if oriented_sum > orientation_bound:
        raise AssertionError("same-scale orientation bound failed")

    return {
        "status": "certified-finite-instance",
        "ambient_dimension": dimension,
        "threshold_normalization": rational_text(normalization),
        "same_scale_multiplier": rational_text(scale_multiplier),
        "same_scale_multiplier_to_n": rational_text(multiplier_to_dimension),
        "total_mass": rational_text(total_mass),
        "original_fractional_chromatic_upper_preserved_for_G": rational_text(
            fractional_chromatic_upper
        ),
        "original_graph_G": {
            "edges": [list(edge) for edge in original_edges],
            "weighted_average_degree": rational_text(original_degree),
        },
        "same_scale_projection_H": {
            "edges": [list(edge) for edge in same_scale_edges],
            "excluded_G_edges": excluded_edges,
            "weighted_average_degree": rational_text(same_scale_degree),
            "degeneracy": degeneracy,
            "finite_oriented_edge_bound": {
                "weighted_average_degree": rational_text(oriented_sum),
                "upper_bound_(1+b^n)*degeneracy": rational_text(orientation_bound),
            },
        },
        "K_core_of_original_G": original_graph_k_core(
            vertex_ids, original_edges, mass, total_mass, core_threshold
        ),
        "scope": {
            "finite_certificate": (
                "Exact arithmetic for supplied G and its same-scale subgraph H; "
                "supplied G is not independently certified as geometric here."
            ),
            "asymptotic_theorem_not_certified": (
                "This finite check does not establish R317's n-to-infinity weak-type "
                "estimate, its constants, or its exponential hypotheses."
            ),
        },
    }


def self_test() -> None:
    examples = Path(__file__).resolve().parent.parent / "examples"
    filtered = check(json.loads((examples / "near-neighbour-core-filtered-triangle.json").read_text()))
    assert filtered["same_scale_projection_H"]["edges"] == [["a", "b"], ["b", "c"]]
    assert filtered["same_scale_projection_H"]["excluded_G_edges"] == [["a", "c"]]
    assert filtered["same_scale_projection_H"]["weighted_average_degree"] == "9/7"
    assert filtered["same_scale_projection_H"]["degeneracy"]["value"] == 1
    assert filtered["K_core_of_original_G"]["remaining_mass_ratio"] == "1"

    peeled = check(json.loads((examples / "near-neighbour-core-path-peels.json").read_text()))
    assert peeled["K_core_of_original_G"]["vertices"] == []
    assert peeled["K_core_of_original_G"]["remaining_mass_ratio"] == "0"

    try:
        check(json.loads((examples / "near-neighbour-core-rejected-multiplier.json").read_text()))
    except ValueError as error:
        assert "same_scale_multiplier > 1" in str(error)
    else:
        raise AssertionError("invalid multiplier accepted")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
            print("near-neighbour core self-test: PASS")
            return 0
        if args.input is None:
            parser.error("--input is required unless --self-test is used")
        print(json.dumps(check(json.loads(args.input.read_text())), indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(
            json.dumps(
                {"status": "rejected", "checker": "check_near_neighbour_core", "error": str(error)},
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
