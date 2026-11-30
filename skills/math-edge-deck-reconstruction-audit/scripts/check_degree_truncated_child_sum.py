#!/usr/bin/env python3
"""Certify the exact integral subcase of Cogentic Lemma 2.2(3).

The source bounds a degree-weighted child sum in a rooted spanning tree.  For
an integer cutoff D2 dividing 2*m*D1, exponentiation turns that logarithmic
inequality into an entirely integer comparison.  This program checks that
finite subcase for one supplied graph, tree, vertex permutation, and subset.
"""

from __future__ import annotations

import argparse
import json
from collections import deque
from itertools import combinations
from pathlib import Path


def normalized_edge(raw: object, order: int, name: str) -> tuple[int, int]:
    if not isinstance(raw, list) or len(raw) != 2 or not all(type(item) is int for item in raw):
        raise ValueError(f"every {name} entry must be a pair of integers")
    left, right = raw
    if not 0 <= left < order or not 0 <= right < order or left == right:
        raise ValueError(f"{name} endpoints must be distinct vertices in range")
    return tuple(sorted((left, right)))


def parse_edges(raw: object, order: int, name: str) -> frozenset[tuple[int, int]]:
    if not isinstance(raw, list):
        raise ValueError(f"{name} must be an edge list")
    result = {normalized_edge(item, order, name) for item in raw}
    if len(result) != len(raw):
        raise ValueError(f"{name} may not contain duplicate edges")
    return frozenset(result)


def adjacency(order: int, edges: frozenset[tuple[int, int]]) -> list[set[int]]:
    result = [set() for _ in range(order)]
    for left, right in edges:
        result[left].add(right)
        result[right].add(left)
    return result


def rooted_children(order: int, tree: frozenset[tuple[int, int]], root: int) -> list[int]:
    graph = adjacency(order, tree)
    parent = [-1] * order
    parent[root] = root
    queue = deque([root])
    while queue:
        current = queue.popleft()
        for next_vertex in graph[current]:
            if parent[next_vertex] == -1:
                parent[next_vertex] = current
                queue.append(next_vertex)
    if -1 in parent:
        raise ValueError("tree_edges must connect every vertex to root")
    child_counts = [0] * order
    for vertex, parent_vertex in enumerate(parent):
        if vertex != root:
            child_counts[parent_vertex] += 1
    return child_counts


def read_instance(path: str) -> tuple[int, frozenset[tuple[int, int]], frozenset[tuple[int, int]], int, tuple[int, ...], tuple[int, ...], int, int]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or type(raw.get("n")) is not int or not 3 <= raw["n"] <= 7:
        raise ValueError("n must be an integer from 3 through 7")
    order = raw["n"]
    graph = parse_edges(raw.get("edges"), order, "edges")
    tree = parse_edges(raw.get("tree_edges"), order, "tree_edges")
    if len(tree) != order - 1 or not tree <= graph:
        raise ValueError("tree_edges must be an n-1 edge subset of edges")
    root = raw.get("root")
    if type(root) is not int or not 0 <= root < order:
        raise ValueError("root must be a vertex in range")
    rooted_children(order, tree, root)
    permutation = raw.get("permutation")
    if not isinstance(permutation, list) or any(type(item) is not int for item in permutation) or sorted(permutation) != list(range(order)):
        raise ValueError("permutation must be a bijection of 0,...,n-1")
    subset = raw.get("subset")
    if not isinstance(subset, list) or any(type(item) is not int for item in subset) or len(set(subset)) != len(subset) or any(not 0 <= item < order for item in subset):
        raise ValueError("subset must list distinct vertices in range")
    d1, d2 = raw.get("D1"), raw.get("D2")
    if type(d1) is not int or d1 < 1:
        raise ValueError("D1 must be a positive integer")
    if type(d2) is not int or d2 < 3:
        raise ValueError("D2 must be an integer at least 3, hence at least e")
    return order, graph, tree, root, tuple(permutation), tuple(subset), d1, d2


def certify(order: int, graph: frozenset[tuple[int, int]], tree: frozenset[tuple[int, int]], root: int,
            permutation: tuple[int, ...], subset: tuple[int, ...], d1: int, d2: int) -> dict[str, object]:
    child_counts = rooted_children(order, tree, root)
    degrees = [len(items) for items in adjacency(order, graph)]
    if any(count > d1 for count in (child_counts[vertex] for vertex in subset)):
        raise ValueError("each selected vertex must have child count at most D1")
    if any(child_counts[vertex] > degrees[permutation[vertex]] for vertex in subset):
        raise ValueError("the supplied permutation fails c(u) <= d_G(tau(u)) on the subset")
    edge_count = len(graph)
    numerator = d1 * 2 * edge_count
    quotient, remainder = divmod(numerator, d2)
    if remainder:
        raise ValueError("this exact integral adapter requires D2 to divide D1*2*m")
    child_sum = sum(child_counts[vertex] for vertex in subset)
    lhs = 1
    for vertex in subset:
        lhs *= degrees[permutation[vertex]] ** child_counts[vertex]
    exponent = child_sum + quotient
    rhs = d2 ** exponent
    if lhs > rhs:
        raise AssertionError("the exponentiated Lemma 2.2(3) inequality failed")
    return {
        "status": "DEGREE_TRUNCATED_CHILD_SUM_CERTIFIED",
        "n": order,
        "m": edge_count,
        "root": root,
        "child_counts": child_counts,
        "degree_sequence": degrees,
        "permutation": list(permutation),
        "subset": list(subset),
        "D1": d1,
        "D2": d2,
        "selected_child_sum": child_sum,
        "tail_budget_exact": quotient,
        "exponent": exponent,
        "left_product": str(lhs),
        "right_product": str(rhs),
        "bound_holds": True,
        "scope": "Exact integer exponentiation of Lemma 2.2(3) for a supplied finite simple graph, rooted spanning tree, permutation, and selected child-count-bounded vertices. It does not infer edge-deck equality, non-reconstructibility, or the paper's density theorem.",
    }


def connected(order: int, edges: frozenset[tuple[int, int]]) -> bool:
    seen = {0}
    queue = deque([0])
    graph = adjacency(order, edges)
    while queue:
        current = queue.popleft()
        for vertex in graph[current] - seen:
            seen.add(vertex)
            queue.append(vertex)
    return len(seen) == order


def breadth_first_tree(order: int, edges: frozenset[tuple[int, int]], root: int) -> frozenset[tuple[int, int]]:
    graph = adjacency(order, edges)
    seen = {root}
    queue = deque([root])
    tree: set[tuple[int, int]] = set()
    while queue:
        current = queue.popleft()
        for vertex in sorted(graph[current] - seen):
            seen.add(vertex)
            tree.add(tuple(sorted((current, vertex))))
            queue.append(vertex)
    return frozenset(tree)


def self_test() -> dict[str, object]:
    checked = 0
    for order in range(3, 6):
        pairs = list(combinations(range(order), 2))
        for mask in range(1 << len(pairs)):
            edges = frozenset(edge for index, edge in enumerate(pairs) if mask & (1 << index))
            if not connected(order, edges):
                continue
            for root in range(order):
                tree = breadth_first_tree(order, edges, root)
                child_counts = rooted_children(order, tree, root)
                d1 = max(child_counts)
                certify(order, edges, tree, root, tuple(range(order)), tuple(range(order)), d1, 2 * len(edges) * d1)
                checked += 1
    return {"status": "SELF_TEST_PASSED", "rooted_connected_graphs_checked": checked, "orders": [3, 4, 5]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON finite graph and Lemma 2.2(3) data")
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input:
                raise ValueError("--self-test does not accept an input file")
            result = self_test()
        elif arguments.input:
            result = certify(*read_instance(arguments.input))
        else:
            raise ValueError("supply an input file or --self-test")
    except (OSError, ValueError, AssertionError, json.JSONDecodeError) as error:
        parser.error(str(error))
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
