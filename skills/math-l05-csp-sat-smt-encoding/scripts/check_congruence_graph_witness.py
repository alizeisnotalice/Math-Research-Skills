#!/usr/bin/env python3
"""Certify a supplied finite colored graph by principal and binary-join checks."""

import argparse
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path


def lattice_operations(order):
    if not isinstance(order, list) or not order:
        raise ValueError("order must be a nonempty Boolean matrix")
    size = len(order)
    labels = range(size)
    if any(not isinstance(row, list) or len(row) != size
           or any(type(value) is not bool for value in row) for row in order):
        raise ValueError("order must be a square Boolean matrix")
    if any(not order[a][a] for a in labels):
        raise ValueError("order must be reflexive")
    if any(order[a][b] and order[b][a] for a, b in combinations(labels, 2)):
        raise ValueError("order must be antisymmetric")
    if any(order[a][b] and order[b][c] and not order[a][c] for a,b,c in product(labels, repeat=3)):
        raise ValueError("order must be transitive")

    bottoms = [a for a in labels if all(order[a])]
    if len(bottoms) != 1:
        raise ValueError("order must have a least element")
    joins = [[0] * size for _ in labels]
    for a, b in combinations_with_replacement(labels, 2):
        upper = [x for x in labels if order[a][x] and order[b][x]]
        least = [x for x in upper if all(order[x][y] for y in upper)]
        if len(least) != 1:
            raise ValueError(f"labels {a}, {b} have no join")
        joins[a][b] = joins[b][a] = least[0]
    return bottoms[0], joins


def connected_pairs(count, edges):
    adjacency = [set() for _ in range(count)]
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    remaining = set(range(count))
    pairs = set()
    while remaining:
        start = remaining.pop()
        component = [start]
        for point in component:
            neighbours = adjacency[point] & remaining
            remaining.difference_update(neighbours)
            component.extend(neighbours)
        pairs.update(combinations(sorted(component), 2))
    return pairs


def rejected(condition, detail):
    return {"verified": False, "condition": condition, "detail": detail}


def verify(payload):
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    order = payload.get("order")
    bottom, joins = lattice_operations(order)
    colors = payload.get("colors")
    if not isinstance(colors, list) or not colors:
        raise ValueError("colors must be a nonempty square integer matrix")
    n = len(colors)
    vertices = range(n)
    labels = range(len(order))
    if any(not isinstance(row, list) or len(row) != n
           or any(type(color) is not int or color not in labels for color in row)
           for row in colors):
        raise ValueError("color entries must be lattice element indices")
    if any(colors[p][p] != bottom for p in vertices):
        raise ValueError("diagonal colors must equal the least element")
    edges = list(combinations(vertices, 2))
    if any(colors[p][q] != colors[q][p] for p,q in edges):
        raise ValueError("color matrix must be symmetric")
    if any(colors[p][q] == bottom for p,q in edges):
        return rejected("i", "an off-diagonal edge has the least color")
    for p, q, u in product(vertices, repeat=3):
        if not order[colors[p][q]][joins[colors[p][u]][colors[u][q]]]:
            return rejected("i", {"triangle": [p,u,q]})

    used_colors = {bottom} | {colors[p][q] for p,q in edges}
    for a, b in product(labels, repeat=2):
        if not order[a][b] and not any(order[c][a] and not order[c][b] for c in used_colors):
            return rejected("ii", {"distinguishing_labels": [a,b]})

    relations = [{(p,q) for p,q in edges if order[colors[p][q]][a]} for a in labels]
    images = {edge: set() for edge in edges}
    admissible = 0
    for placement in product(vertices, repeat=n):
        if not all(order[colors[placement[p]][placement[q]]][colors[p][q]] for p,q in edges):
            continue
        admissible += 1
        for p,q in edges:
            if placement[p] != placement[q]:
                images[p,q].add(tuple(sorted((placement[p],placement[q]))))

    for p,q in edges:
        actual = connected_pairs(n, images[p,q])
        if actual != relations[colors[p][q]]:
            return rejected("iii-principal", {"source_edge": [p,q]})
    for a,b in combinations_with_replacement(labels, 2):
        actual = connected_pairs(n, relations[a] | relations[b])
        if actual != relations[joins[a][b]]:
            return rejected("iii-binary-join", {"join_labels": [a,b], "join": joins[a][b]})
    return {"verified": True, "vertices": n, "lattice_elements": len(order),
            "admissible_placements": admissible, "principal_edges_checked": len(edges),
            "binary_joins_checked": len(order)*(len(order)+1)//2}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture",type=Path)
    args = parser.parse_args()
    try:
        answer = verify(json.loads(args.fixture.read_text()))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(answer,sort_keys=True))
    return 0 if answer["verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
