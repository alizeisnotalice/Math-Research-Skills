#!/usr/bin/env python3
"""Certify cyclic depth cuts of a supplied weighted forest exactly.

The calculation is the finite combinatorial component of the R315 forest
argument.  Geometry, threshold witnesses, and asymptotic weak-type estimates
remain external inputs.
"""

from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
from typing import Any


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def read(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read input: {error}") from error
    if not isinstance(value, dict):
        raise ValueError("input must be a JSON object")
    return value


def components(vertices: list[str], adjacency: dict[str, set[str]], removed: set[frozenset[str]]) -> list[list[str]]:
    unseen = set(vertices)
    answer: list[list[str]] = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        block = [start]
        queue: deque[str] = deque([start])
        while queue:
            current = queue.popleft()
            for neighbour in sorted(adjacency[current]):
                if frozenset((current, neighbour)) not in removed and neighbour in unseen:
                    unseen.remove(neighbour)
                    block.append(neighbour)
                    queue.append(neighbour)
        answer.append(sorted(block))
    return sorted(answer, key=lambda block: (block[0], len(block)))


def certify(data: dict[str, Any]) -> dict[str, Any]:
    required = {"levels", "vertices", "edges", "roots", "witnesses", "expected"}
    if set(data) != required:
        raise ValueError("input fields are levels, vertices, edges, roots, witnesses and expected")
    levels = data["levels"]
    if isinstance(levels, bool) or not isinstance(levels, int) or levels < 2:
        raise ValueError("levels must be an integer at least two")
    raw_vertices = data["vertices"]
    if not isinstance(raw_vertices, list) or not raw_vertices:
        raise ValueError("vertices must be a nonempty list")
    weights: dict[str, Q] = {}
    for index, row in enumerate(raw_vertices):
        if not isinstance(row, dict) or set(row) != {"id", "weight"}:
            raise ValueError(f"vertices[{index}] must have id and weight")
        ident = row["id"]
        if not isinstance(ident, str) or not ident or ident in weights:
            raise ValueError("vertex ids must be unique nonempty strings")
        weight = rational(row["weight"], f"vertices[{index}].weight")
        if weight <= 0:
            raise ValueError("vertex weights must be positive")
        weights[ident] = weight
    vertices = sorted(weights)
    adjacency = {vertex: set() for vertex in vertices}
    edges: list[tuple[str, str]] = []
    for index, row in enumerate(data["edges"]):
        if not isinstance(row, list) or len(row) != 2 or not all(isinstance(item, str) for item in row):
            raise ValueError(f"edges[{index}] must be a pair of vertex ids")
        left, right = row
        if left == right or left not in adjacency or right not in adjacency:
            raise ValueError(f"edges[{index}] has an invalid endpoint")
        if right in adjacency[left]:
            raise ValueError("edges must be distinct")
        adjacency[left].add(right)
        adjacency[right].add(left)
        edges.append(tuple(sorted((left, right))))
    roots = data["roots"]
    if not isinstance(roots, list) or not roots or len(set(roots)) != len(roots) or any(root not in adjacency for root in roots):
        raise ValueError("roots must be distinct vertex ids")
    depth: dict[str, int] = {}
    parent: dict[str, str | None] = {}
    for root in roots:
        if root in depth:
            raise ValueError("roots must belong to different forest components")
        depth[root] = 0
        parent[root] = None
        queue: deque[str] = deque([root])
        while queue:
            current = queue.popleft()
            for neighbour in sorted(adjacency[current]):
                if neighbour not in depth:
                    depth[neighbour] = depth[current] + 1
                    parent[neighbour] = current
                    queue.append(neighbour)
                elif parent[current] != neighbour:
                    raise ValueError("edges must form a forest rooted by roots")
    if set(depth) != set(vertices):
        raise ValueError("roots must cover every forest component")
    if len(edges) != len(vertices) - len(roots):
        raise ValueError("edge count is inconsistent with a forest")
    rooted_edges: list[tuple[str, str]] = []
    for left, right in edges:
        if parent[left] == right:
            rooted_edges.append((right, left))
        elif parent[right] == left:
            rooted_edges.append((left, right))
        else:
            raise ValueError("each edge must join parent and child")
    raw_witnesses = data["witnesses"]
    if not isinstance(raw_witnesses, list) or not raw_witnesses:
        raise ValueError("witnesses must be a nonempty list")
    witnesses: list[tuple[str, tuple[str, ...]]] = []
    names: set[str] = set()
    for index, row in enumerate(raw_witnesses):
        if not isinstance(row, dict) or set(row) != {"id", "vertices"}:
            raise ValueError(f"witnesses[{index}] must have id and vertices")
        name, block = row["id"], row["vertices"]
        if not isinstance(name, str) or not name or name in names:
            raise ValueError("witness ids must be unique nonempty strings")
        if not isinstance(block, list) or not block or len(set(block)) != len(block) or any(item not in adjacency for item in block):
            raise ValueError("witness vertices must be a nonempty distinct vertex list")
        if any(right not in adjacency[left] for position, left in enumerate(block) for right in block[position + 1:]):
            raise ValueError("each witness must be a clique in the supplied forest")
        names.add(name)
        witnesses.append((name, tuple(sorted(block))))
    expected = data["expected"]
    if not isinstance(expected, dict) or set(expected) != {"maximum_degree", "maximum_component_vertices"}:
        raise ValueError("expected requires maximum_degree and maximum_component_vertices")
    max_degree = max(map(len, adjacency.values()))
    if max_degree != expected["maximum_degree"]:
        raise ValueError("pinned maximum_degree did not reproduce")
    total_mass = sum(weights.values(), Q())
    shifts = []
    witness_survival = {name: 0 for name, _ in witnesses}
    maximum_component_vertices = 0
    for shift in range(levels):
        removed = {frozenset((parent_vertex, child)) for parent_vertex, child in rooted_edges if depth[child] % levels == shift}
        blocks = components(vertices, adjacency, removed)
        block_index = {vertex: number for number, block in enumerate(blocks) for vertex in block}
        masses = [sum((weights[vertex] for vertex in block), Q()) for block in blocks]
        assert sum(masses, Q()) == total_mass
        maximum_component_vertices = max(maximum_component_vertices, *(len(block) for block in blocks))
        status = []
        for name, witness in witnesses:
            survives = len({block_index[vertex] for vertex in witness}) == 1
            witness_survival[name] += survives
            status.append({"id": name, "survives": survives})
        shifts.append({
            "shift": shift,
            "deleted_edges": [[parent_vertex, child] for parent_vertex, child in rooted_edges if frozenset((parent_vertex, child)) in removed],
            "component_vertex_sizes": [len(block) for block in blocks],
            "component_masses": [text(mass) for mass in masses],
            "witnesses": status,
        })
    if maximum_component_vertices != expected["maximum_component_vertices"]:
        raise ValueError("pinned maximum_component_vertices did not reproduce")
    forest_block_bound = (max_degree + 1) ** levels
    if maximum_component_vertices > forest_block_bound:
        raise ArithmeticError("retained component exceeds the stated forest block bound")
    summary = []
    for name, witness in witnesses:
        count = witness_survival[name]
        required_count = levels if len(witness) == 1 else levels - 1
        if count < required_count:
            raise ArithmeticError("forest clique did not survive the required shifts")
        summary.append({"id": name, "vertices": list(witness), "surviving_shifts": count, "survival_probability": text(Q(count, levels))})
    return {
        "status": "accepted-forest-level-cut",
        "scope": "Exact cut and clique-survival certificate for a supplied weighted rooted forest. It does not verify Euclidean near-neighbour geometry, maximal witnesses, or the asymptotic weak-type estimate.",
        "levels": levels,
        "total_mass_retained_in_every_shift": text(total_mass),
        "maximum_degree": max_degree,
        "maximum_component_vertices": maximum_component_vertices,
        "forest_block_bound": forest_block_bound,
        "witnesses": summary,
        "shifts": shifts,
    }


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive = certify(read(examples / "forest-witness-cut-positive.json"))
    try:
        certify(read(examples / "forest-witness-cut-rejected-cycle.json"))
    except ValueError as error:
        reason = str(error)
    else:
        raise AssertionError("cyclic graph unexpectedly passed")
    source_levels = []
    for levels in (2, 5, 13):
        vertices = [{"id": f"p{index:03d}", "weight": str(1 + (index % 3) * 17)} for index in range(121)]
        source = {
            "levels": levels,
            "vertices": vertices,
            "edges": [[f"p{index:03d}", f"p{index + 1:03d}"] for index in range(120)],
            "roots": ["p000"],
            "witnesses": [
                {"id": f"edge-{index}", "vertices": [f"p{index:03d}", f"p{index + 1:03d}"]}
                for index in range(120)
            ],
            "expected": {"maximum_degree": 2, "maximum_component_vertices": levels},
        }
        result = certify(source)
        assert all(witness["surviving_shifts"] == levels - 1 for witness in result["witnesses"])
        assert all(sum(Q(mass) for mass in shift["component_masses"]) == Q(result["total_mass_retained_in_every_shift"]) for shift in result["shifts"])
        source_levels.append(levels)
    return {
        "status": "self-test",
        "maximum_component_vertices": positive["maximum_component_vertices"],
        "edge_survival_probability": positive["witnesses"][0]["survival_probability"],
        "source_path_levels": source_levels,
        "rejected_reason": reason,
        "all_checks_passed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group(required=True)
    choices.add_argument("--input", type=Path)
    choices.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result = self_test() if args.self_test else certify(read(args.input))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    except (AssertionError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
