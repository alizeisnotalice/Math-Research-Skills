#!/usr/bin/env python3
"""Certify the finite spanning-tree bound in Cogentic Lemma 2.2(2).

The input is a connected labelled simple graph and a supplied rooted spanning
tree. For the small enumerative domain, the program counts every bijection
that sends every tree edge into the graph, then compares that count with the
degree-product upper bound from the lemma. It is a check of the finite
counting inequality, not a test for edge reconstructibility.
"""

from __future__ import annotations

import argparse
import itertools
import json
from collections import deque
from pathlib import Path


def edge(left: int, right: int) -> tuple[int, int]:
    return tuple(sorted((left, right)))


def read_instance(path: str) -> tuple[int, frozenset[tuple[int, int]], int, frozenset[tuple[int, int]]]:
    raw = json.loads(Path(path).read_text())
    if not isinstance(raw, dict) or type(raw.get("n")) is not int or not 3 <= raw["n"] <= 8:
        raise ValueError("input requires integer n in 3,...,8")
    n = raw["n"]

    def parse_edges(name: str) -> frozenset[tuple[int, int]]:
        items = raw.get(name)
        if not isinstance(items, list):
            raise ValueError(f"{name} must be an edges list")
        result = set()
        for item in items:
            if not isinstance(item, list) or len(item) != 2 or not all(type(vertex) is int for vertex in item):
                raise ValueError(f"every {name} entry must be a two-integer edge")
            left, right = item
            if not 0 <= left < n or not 0 <= right < n or left == right:
                raise ValueError(f"{name} edges must join distinct vertices in range")
            result.add(edge(left, right))
        if len(result) != len(items):
            raise ValueError(f"{name} may not contain duplicate edges")
        return frozenset(result)

    graph = parse_edges("edges")
    tree = parse_edges("tree_edges")
    root = raw.get("root")
    if type(root) is not int or not 0 <= root < n:
        raise ValueError("root must be a vertex in range")
    if not tree <= graph:
        raise ValueError("tree_edges must be edges of the graph")
    if len(tree) != n - 1:
        raise ValueError("tree_edges must contain n-1 edges")
    adjacency = neighbours(n, graph)
    if len(component(root, adjacency)) != n:
        raise ValueError("the source lemma requires a connected graph")
    tree_adjacency = neighbours(n, tree)
    if len(component(root, tree_adjacency)) != n:
        raise ValueError("tree_edges must be connected")
    return n, graph, root, tree


def neighbours(n: int, edges: frozenset[tuple[int, int]]) -> list[set[int]]:
    answer = [set() for _ in range(n)]
    for left, right in edges:
        answer[left].add(right)
        answer[right].add(left)
    return answer


def component(root: int, adjacency: list[set[int]]) -> set[int]:
    reached = {root}
    queue = deque([root])
    while queue:
        current = queue.popleft()
        for next_vertex in adjacency[current] - reached:
            reached.add(next_vertex)
            queue.append(next_vertex)
    return reached


def rooted_children(n: int, tree: frozenset[tuple[int, int]], root: int) -> tuple[list[int], list[int]]:
    adjacency = neighbours(n, tree)
    parent = [-1] * n
    parent[root] = root
    queue = deque([root])
    order = [root]
    while queue:
        current = queue.popleft()
        for next_vertex in sorted(adjacency[current]):
            if parent[next_vertex] == -1:
                parent[next_vertex] = current
                queue.append(next_vertex)
                order.append(next_vertex)
    children = [0] * n
    for vertex in range(n):
        if vertex != root:
            children[parent[vertex]] += 1
    return order, children


def recursive_embeddings(n: int, graph: frozenset[tuple[int, int]], root: int,
                         tree: frozenset[tuple[int, int]]) -> int:
    """Independently count injective rooted-tree images by recursive extension."""
    tree_adjacency = neighbours(n, tree)
    total = 0
    for image_root in range(n):
        assigned = {root: image_root}
        used = {image_root}

        def grow(frontier: list[tuple[int, int]]) -> None:
            nonlocal total
            if not frontier:
                total += 1
                return
            parent, child = frontier[-1]
            rest = frontier[:-1]
            for image_child in range(n):
                if image_child not in used and edge(assigned[parent], image_child) in graph:
                    assigned[child] = image_child
                    used.add(image_child)
                    additions = [(child, grandchild) for grandchild in tree_adjacency[child] if grandchild != parent]
                    grow(rest + additions)
                    used.remove(image_child)
                    assigned.pop(child)

        grow([(root, child) for child in tree_adjacency[root]])
    return total


def certify(n: int, graph: frozenset[tuple[int, int]], root: int,
            tree: frozenset[tuple[int, int]]) -> dict:
    order, children = rooted_children(n, tree, root)
    degrees = [len(items) for items in neighbours(n, graph)]
    valid_degree_images = []
    preserving = 0
    for permutation in itertools.permutations(range(n)):
        if all(children[vertex] <= degrees[permutation[vertex]] for vertex in range(n)):
            product = 1
            for vertex, count in enumerate(children):
                product *= degrees[permutation[vertex]] ** count
            valid_degree_images.append((permutation, product))
        if all(edge(permutation[left], permutation[right]) in graph for left, right in tree):
            preserving += 1
    if not valid_degree_images:
        raise AssertionError("identity is a valid degree image for a spanning tree in its host graph")
    maximum = max(product for _, product in valid_degree_images)
    upper = n * maximum
    recursive = recursive_embeddings(n, graph, root, tree)
    if recursive != preserving:
        raise AssertionError("recursive tree-image count disagrees with permutation enumeration")
    if preserving > upper:
        raise AssertionError("spanning-tree image count exceeds the degree-product bound")
    return {
        "status": "SPANNING_TREE_DEGREE_PRODUCT_CERTIFIED",
        "n": n,
        "m": len(graph),
        "root": root,
        "tree_edges": [list(item) for item in sorted(tree)],
        "breadth_first_order": order,
        "child_counts": children,
        "degree_sequence": degrees,
        "tree_edge_preserving_bijections": preserving,
        "recursive_embedding_count": recursive,
        "degree_feasible_bijections": len(valid_degree_images),
        "maximum_degree_product": maximum,
        "lemma_upper_bound": upper,
        "bound_holds": True,
        "scope": "Exact finite replay of Lemma 2.2(2) for the supplied connected graph and rooted spanning tree. It does not provide the non-reconstructibility premise, the Möbius lower bound, or a general reconstruction theorem.",
    }


def self_test() -> dict:
    checked = 0
    for n in range(3, 6):
        pairs = [edge(left, right) for left in range(n) for right in range(left + 1, n)]
        for mask in range(1 << len(pairs)):
            graph = frozenset(item for bit, item in enumerate(pairs) if mask & (1 << bit))
            adjacency = neighbours(n, graph)
            if len(component(0, adjacency)) != n:
                continue
            parent = [-1] * n
            parent[0] = 0
            queue = deque([0])
            tree = set()
            while queue:
                current = queue.popleft()
                for child in sorted(adjacency[current]):
                    if parent[child] == -1:
                        parent[child] = current
                        tree.add(edge(current, child))
                        queue.append(child)
            certify(n, graph, 0, frozenset(tree))
            checked += 1
    return {"status": "SELF_TEST_PASSED", "connected_labelled_graphs_checked": checked, "orders": [3, 4, 5]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON graph with n, edges, root and tree_edges")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            if args.input:
                raise ValueError("--self-test accepts no graph input")
            result = self_test()
        elif args.input:
            result = certify(*read_instance(args.input))
        else:
            raise ValueError("supply an input JSON file or --self-test")
        print(json.dumps(result, indent=2, sort_keys=True))
    except (OSError, ValueError, AssertionError, json.JSONDecodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
