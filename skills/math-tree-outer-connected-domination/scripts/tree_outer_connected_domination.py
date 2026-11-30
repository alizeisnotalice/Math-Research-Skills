#!/usr/bin/env python3
"""Exact dynamic program for total outer-connected domination of a finite tree."""

from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from pathlib import Path


OUTSIDE = 0
DOMINATING = 1


@dataclass(frozen=True)
class Decision:
    """One child choice, linked to its previous sibling choice."""

    previous: Decision | None
    child: int
    state: int


@dataclass(frozen=True)
class Entry:
    cost: int
    color: int
    decision: Decision | None


def fail(message: str) -> None:
    raise ValueError(message)


def parse_tree(payload: object) -> list[list[int]]:
    if not isinstance(payload, dict):
        fail("input must be a JSON object")
    n = payload.get("n")
    edges = payload.get("edges")
    if type(n) is not int or n < 2:
        fail("n must be an integer at least 2")
    if not isinstance(edges, list) or len(edges) != n - 1:
        fail("a tree on n vertices must provide exactly n-1 edges")
    adjacency = [[] for _ in range(n)]
    seen: set[tuple[int, int]] = set()
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 2 or any(type(v) is not int for v in edge):
            fail("each edge must be a pair of integer vertices")
        first, second = edge
        if not 0 <= first < n or not 0 <= second < n or first == second:
            fail("each edge must join two distinct vertices in range")
        key = (min(first, second), max(first, second))
        if key in seen:
            fail("edges must be distinct")
        seen.add(key)
        adjacency[first].append(second)
        adjacency[second].append(first)
    visited = {0}
    frontier = [0]
    while frontier:
        vertex = frontier.pop()
        for neighbour in adjacency[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                frontier.append(neighbour)
    if len(visited) != n:
        fail("edges must form a connected tree")
    return adjacency


def rooted_order(adjacency: list[list[int]]) -> tuple[list[int], list[list[int]]]:
    parent = [-1] * len(adjacency)
    order = [0]
    for vertex in order:
        for neighbour in adjacency[vertex]:
            if neighbour != parent[vertex]:
                parent[neighbour] = vertex
                order.append(neighbour)
    children = [[] for _ in adjacency]
    for vertex in order[1:]:
        children[parent[vertex]].append(vertex)
    return order, children


def better(target: dict[int, Entry], state: int, candidate: Entry) -> None:
    current = target.get(state)
    if current is None or candidate.cost < current.cost:
        target[state] = candidate


def node_entries(
    vertex: int,
    parent_color: int | None,
    children: list[list[int]],
    dynamic: dict[tuple[int, int], dict[int, Entry]],
) -> dict[int, Entry]:
    result: dict[int, Entry] = {}

    # If vertex is outside D, every descendant outside D must attach through it.
    partial: dict[bool, tuple[int, Decision | None]] = {False: (0, None)}
    for child in children[vertex]:
        next_partial: dict[bool, tuple[int, Decision | None]] = {}
        for has_d_neighbour, (cost, decision) in partial.items():
            for state in (0, 1):
                entry = dynamic[(child, OUTSIDE)].get(state)
                if entry is None:
                    continue
                key = has_d_neighbour or state == 0
                candidate = (entry.cost + cost, Decision(decision, child, state))
                if key not in next_partial or candidate[0] < next_partial[key][0]:
                    next_partial[key] = candidate
        partial = next_partial
    for has_d_neighbour, (cost, decision) in partial.items():
        if parent_color == DOMINATING or has_d_neighbour:
            better(result, 1, Entry(cost, OUTSIDE, decision))

    # If vertex is in D, at most one child subtree may contain the connected complement.
    partial_d: dict[tuple[int, bool], tuple[int, Decision | None]] = {(0, False): (1, None)}
    for child in children[vertex]:
        next_partial_d: dict[tuple[int, bool], tuple[int, Decision | None]] = {}
        for (components, has_d_neighbour), (cost, decision) in partial_d.items():
            for state in (0, 1, 2):
                entry = dynamic[(child, DOMINATING)].get(state)
                if entry is None:
                    continue
                new_components = components + (state != 0)
                if new_components > 1:
                    continue
                key = (new_components, has_d_neighbour or state != 1)
                candidate = (entry.cost + cost, Decision(decision, child, state))
                if key not in next_partial_d or candidate[0] < next_partial_d[key][0]:
                    next_partial_d[key] = candidate
        partial_d = next_partial_d
    for (components, has_d_neighbour), (cost, decision) in partial_d.items():
        if parent_color == DOMINATING or has_d_neighbour:
            better(result, 0 if components == 0 else 2, Entry(cost, DOMINATING, decision))
    return result


def solve(adjacency: list[list[int]]) -> tuple[set[int], set[int]]:
    order, children = rooted_order(adjacency)
    dynamic: dict[tuple[int, int], dict[int, Entry]] = {}
    for vertex in reversed(order):
        dynamic[(vertex, OUTSIDE)] = node_entries(vertex, OUTSIDE, children, dynamic)
        dynamic[(vertex, DOMINATING)] = node_entries(vertex, DOMINATING, children, dynamic)
    root_entries = node_entries(0, None, children, dynamic)
    if not root_entries:
        fail("tree has no total outer-connected dominating set")
    root_entry = min(root_entries.values(), key=lambda entry: entry.cost)
    dominating: set[int] = set()

    stack = [(0, root_entry)]
    while stack:
        vertex, entry = stack.pop()
        if entry.color == DOMINATING:
            dominating.add(vertex)
        decision = entry.decision
        while decision is not None:
            child_entry = dynamic[(decision.child, entry.color)][decision.state]
            stack.append((decision.child, child_entry))
            decision = decision.previous
    return dominating, set(range(len(adjacency))) - dominating


def connected(adjacency: list[list[int]], vertices: set[int]) -> bool:
    # Cyman's convention treats the empty induced graph as connected.
    if not vertices:
        return True
    seen = {next(iter(vertices))}
    frontier = list(seen)
    while frontier:
        vertex = frontier.pop()
        for neighbour in adjacency[vertex]:
            if neighbour in vertices and neighbour not in seen:
                seen.add(neighbour)
                frontier.append(neighbour)
    return seen == vertices


def validate_witness(adjacency: list[list[int]], dominating: set[int]) -> None:
    vertices = set(range(len(adjacency)))
    if any(not (set(adjacency[vertex]) & dominating) for vertex in vertices):
        fail("reported set is not total dominating")
    if not connected(adjacency, vertices - dominating):
        fail("reported complement is not connected")


def brute_force(adjacency: list[list[int]]) -> int:
    n = len(adjacency)
    optimum = n + 1
    for bits in range(1 << n):
        dominating = {vertex for vertex in range(n) if bits & (1 << vertex)}
        if len(dominating) >= optimum:
            continue
        try:
            validate_witness(adjacency, dominating)
        except ValueError:
            continue
        optimum = len(dominating)
    if optimum == n + 1:
        fail("brute-force search found no feasible set")
    return optimum


def prufer_tree(code: tuple[int, ...], n: int) -> list[list[int]]:
    degree = [1] * n
    for vertex in code:
        degree[vertex] += 1
    edges: list[list[int]] = []
    for vertex in code:
        leaf = next(index for index, item in enumerate(degree) if item == 1)
        edges.append([leaf, vertex])
        degree[leaf] -= 1
        degree[vertex] -= 1
    leaves = [index for index, item in enumerate(degree) if item == 1]
    edges.append(leaves)
    return parse_tree({"n": n, "edges": edges})


def self_test(maximum: int) -> dict[str, int]:
    if not 2 <= maximum <= 7:
        fail("self-test maximum must lie between 2 and 7")
    checked = 0
    for n in range(2, maximum + 1):
        for code in itertools.product(range(n), repeat=n - 2):
            adjacency = prufer_tree(code, n)
            dominating, _ = solve(adjacency)
            validate_witness(adjacency, dominating)
            if len(dominating) != brute_force(adjacency):
                fail(f"dynamic program disagrees with enumeration for n={n}, code={code}")
            if len(dominating) < (2 * n + 2) // 3:
                fail(f"source lower bound fails for n={n}, code={code}")
            checked += 1
    return {"labelled_trees": checked, "maximum_n": maximum}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--maximum-n", type=int, default=6)
    arguments = parser.parse_args()
    if arguments.self_test:
        print(json.dumps(self_test(arguments.maximum_n), sort_keys=True))
        return
    if arguments.input is None:
        parser.error("supply an input JSON file or --self-test")
    adjacency = parse_tree(json.loads(arguments.input.read_text()))
    dominating, complement = solve(adjacency)
    validate_witness(adjacency, dominating)
    n = len(adjacency)
    lower_bound = (2 * n + 2) // 3
    print(json.dumps({
        "n": n,
        "gamma_tc": len(dominating),
        "dominating_set": sorted(dominating),
        "connected_complement": sorted(complement),
        "source_lower_bound": lower_bound,
        "lower_bound_holds": len(dominating) >= lower_bound,
        "algorithm": "tree dynamic program",
        "source_empty_complement_convention": True,
    }, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise SystemExit(str(error)) from error
