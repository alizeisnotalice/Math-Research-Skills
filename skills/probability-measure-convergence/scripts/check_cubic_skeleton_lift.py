#!/usr/bin/env python3
"""Check a finite cubic-skeleton lifting witness by exact graph operations."""
from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path


def name(value: object, label: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{label} must be a nonempty string")
    return value


def edge(a: str, b: str) -> tuple[str, str]:
    if a == b:
        raise ValueError("loops are not allowed")
    return tuple(sorted((a, b)))


def parse_edges(raw: object, allowed: set[str], label: str) -> list[tuple[str, str]]:
    if not isinstance(raw, list):
        raise ValueError(f"{label} must be a list")
    result, seen = [], set()
    for item in raw:
        if not isinstance(item, list) or len(item) != 2:
            raise ValueError(f"{label} entries must be vertex pairs")
        key = edge(name(item[0], label), name(item[1], label))
        if set(key) - allowed:
            raise ValueError(f"{label} uses an unknown vertex")
        if key in seen:
            raise ValueError(f"{label} repeats an edge")
        seen.add(key)
        result.append(key)
    return result


def graph(vertices: set[str], edges: list[tuple[str, str]]) -> dict[str, set[str]]:
    result = {vertex: set() for vertex in vertices}
    for a, b in edges:
        result[a].add(b)
        result[b].add(a)
    return result


def is_connected(adjacency: dict[str, set[str]]) -> bool:
    if not adjacency:
        return False
    seen = {next(iter(adjacency))}
    queue = deque(seen)
    while queue:
        for vertex in adjacency[queue.popleft()] - seen:
            seen.add(vertex)
            queue.append(vertex)
    return seen == set(adjacency)


def parse_tree(raw: object, label: str) -> tuple[set[str], dict[str, set[str]], dict[str, str]]:
    if not isinstance(raw, dict):
        raise ValueError(f"{label} must be an object")
    values = raw.get("vertices")
    if not isinstance(values, list) or not values:
        raise ValueError(f"{label} vertices must be a nonempty list")
    vertices = [name(value, f"{label} vertex") for value in values]
    if len(vertices) != len(set(vertices)):
        raise ValueError(f"{label} vertices must be distinct")
    vertex_set = set(vertices)
    edges = parse_edges(raw.get("edges"), vertex_set, f"{label} edges")
    adjacency = graph(vertex_set, edges)
    if len(edges) != len(vertices) - 1 or not is_connected(adjacency):
        raise ValueError(f"{label} must be a connected tree")
    ports = raw.get("ports")
    if not isinstance(ports, dict):
        raise ValueError(f"{label} ports must be an object")
    return vertex_set, adjacency, {name(k, "port neighbor"): name(v, "port") for k, v in ports.items()}


def prune(adjacency: dict[str, set[str]], ports: set[str]) -> dict[str, set[str]]:
    retained = {vertex: set(neighbors) for vertex, neighbors in adjacency.items()}
    pending = deque(vertex for vertex, neighbors in retained.items() if len(neighbors) == 1 and vertex not in ports)
    while pending:
        leaf = pending.popleft()
        if leaf not in retained or leaf in ports or len(retained[leaf]) != 1:
            continue
        neighbor = next(iter(retained[leaf]))
        retained[neighbor].remove(leaf)
        del retained[leaf]
        if len(retained[neighbor]) == 1 and neighbor not in ports:
            pending.append(neighbor)
    return retained


def certify(data: object) -> dict:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    raw_vertices = data.get("reference_vertices")
    if not isinstance(raw_vertices, list) or len(raw_vertices) < 4:
        raise ValueError("reference_vertices must have at least four entries")
    reference_vertices = [name(value, "reference vertex") for value in raw_vertices]
    if len(reference_vertices) != len(set(reference_vertices)):
        raise ValueError("reference vertices must be distinct")
    reference = set(reference_vertices)
    reference_edges = parse_edges(data.get("reference_edges"), reference, "reference_edges")
    reference_graph = graph(reference, reference_edges)
    if not is_connected(reference_graph) or any(len(neighbors) != 3 for neighbors in reference_graph.values()):
        raise ValueError("reference graph must be connected and cubic")

    raw_branches = data.get("branches")
    if not isinstance(raw_branches, dict) or set(raw_branches) != reference:
        raise ValueError("branches must have exactly the reference vertices as keys")
    branches, branch_vertices = {}, set()
    for base in reference_vertices:
        vertices, tree, ports = parse_tree(raw_branches[base], f"branch {base}")
        if vertices & branch_vertices:
            raise ValueError("branch vertex sets must be disjoint")
        if set(ports) != reference_graph[base] or set(ports.values()) - vertices or len(set(ports.values())) != 3:
            raise ValueError(f"branch {base} needs one distinct port for every reference neighbor")
        retained = prune(tree, set(ports.values()))
        junctions = [vertex for vertex, neighbors in retained.items() if len(neighbors) == 3]
        if len(junctions) != 1 or any(len(retained[port]) != 1 for port in ports.values()):
            raise ValueError(f"branch {base} does not prune to a three-port tree")
        branches[base] = {"tree": retained, "ports": ports, "junction": junctions[0]}
        branch_vertices |= vertices

    connectors = data.get("connectors")
    if not isinstance(connectors, list) or len(connectors) != len(reference_edges):
        raise ValueError("connectors must give each reference edge once")
    paths, connector_vertices = {}, set()
    for item in connectors:
        if not isinstance(item, dict) or not isinstance(item.get("edge"), list) or len(item["edge"]) != 2:
            raise ValueError("every connector needs an edge pair")
        a, b = (name(value, "connector endpoint") for value in item["edge"])
        key = edge(a, b)
        if key not in reference_edges or key in paths:
            raise ValueError("connector must represent one unused reference edge")
        values = item.get("path")
        if not isinstance(values, list) or len(values) < 2:
            raise ValueError("connector path must have at least two vertices")
        path = [name(value, "connector path vertex") for value in values]
        if len(path) != len(set(path)):
            raise ValueError("connector path must be simple")
        if {path[0], path[-1]} != {branches[a]["ports"][b], branches[b]["ports"][a]}:
            raise ValueError("connector endpoints must be designated ports")
        interior = set(path[1:-1])
        if interior & (branch_vertices | connector_vertices):
            raise ValueError("connector interiors must be mutually and branch disjoint")
        connector_vertices |= interior
        paths[key] = path

    union_vertices = set().union(*(set(branch["tree"]) for branch in branches.values()), connector_vertices)
    union_edges = []
    for branch in branches.values():
        union_edges.extend(edge(a, b) for a, neighbors in branch["tree"].items() for b in neighbors if a < b)
    for path in paths.values():
        union_edges.extend(edge(a, b) for a, b in zip(path, path[1:]))
    union = graph(union_vertices, union_edges)
    expected_junctions = {branch["junction"] for branch in branches.values()}
    actual_junctions = {vertex for vertex, neighbors in union.items() if len(neighbors) != 2}
    if not is_connected(union) or actual_junctions != expected_junctions:
        raise ValueError("union does not suppress to the requested cubic skeleton")
    if any(len(union[vertex]) != 3 for vertex in actual_junctions):
        raise ValueError("lifted junctions must have degree three")
    return {
        "status": "certified-finite-cubic-skeleton-subdivision",
        "reference_vertices": len(reference),
        "reference_edges": len(reference_edges),
        "retained_branch_vertices": sum(len(branch["tree"]) for branch in branches.values()),
        "connector_interior_vertices": len(connector_vertices),
        "lifted_vertices": len(union_vertices),
        "scope": "Supplied finite branch and connector witness only. It does not establish local joining, projection error, planarity, facial correspondence, measurable choices, or an FK scaling limit."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certify(json.loads(args.input.read_text())), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
