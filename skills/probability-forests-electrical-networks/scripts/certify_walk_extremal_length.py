#!/usr/bin/env python3
"""Exact finite certificate for the port identity in FK--Ising Lemma 4.1.

The input graph is an unweighted undirected multigraph: each edge occurrence is
kept, while loops contribute zero to the Dirichlet energy.  The program uses
only Fraction arithmetic and makes no infinite-volume or spectral-limit claim.
"""

from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import sys


def fjson(value):
    return str(value) if isinstance(value, Fraction) else value


def solve(matrix, rhs):
    """Return the exact solution of a nonsingular square rational system."""
    size = len(rhs)
    augmented = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if augmented[row][column]), None)
        if pivot is None:
            raise ValueError("singular Dirichlet system")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [entry / scale for entry in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            multiple = augmented[row][column]
            if multiple:
                augmented[row] = [augmented[row][j] - multiple * augmented[column][j] for j in range(size + 1)]
    return [augmented[row][-1] for row in range(size)]


def components(vertices, edges):
    adjacent = {x: set() for x in vertices}
    for x, y in edges:
        if x != y:
            adjacent[x].add(y)
            adjacent[y].add(x)
    found = []
    unseen = set(vertices)
    while unseen:
        root = next(iter(unseen))
        component, stack = {root}, [root]
        unseen.remove(root)
        while stack:
            x = stack.pop()
            for y in adjacent[x]:
                if y not in component:
                    component.add(y)
                    unseen.remove(y)
                    stack.append(y)
        found.append(component)
    return found


def decompose_paths(edges, potential, a_ports, b_ports, conductance):
    """Decompose positive gradient current into A--B paths exactly."""
    arcs, residual = {}, {}
    for index, (x, y) in enumerate(edges):
        difference = potential[y] - potential[x]
        if difference > 0:
            arcs[index], residual[index] = (x, y), difference
        elif difference < 0:
            arcs[index], residual[index] = (y, x), -difference
    initial = residual.copy()
    paths = []

    def find_path(x, seen):
        if x in b_ports:
            return []
        for index, (tail, head) in arcs.items():
            if tail == x and residual[index] > 0 and head not in seen:
                suffix = find_path(head, seen | {head})
                if suffix is not None:
                    return [index] + suffix
        return None

    while True:
        start = next((tail for index, (tail, _head) in arcs.items() if residual[index] > 0 and tail in a_ports), None)
        if start is None:
            break
        edge_path = find_path(start, {start})
        if not edge_path:
            raise AssertionError("positive source flow did not reach B")
        amount = min(residual[index] for index in edge_path)
        for index in edge_path:
            residual[index] -= amount
        paths.append({"edge_occurrences": edge_path, "weight": fjson(amount / conductance)})
    if any(residual.values()):
        raise AssertionError("gradient flow decomposition left positive current")
    traffic = [initial.get(index, Fraction()) / conductance for index in range(len(edges))]
    return paths, traffic


def certify(path):
    raw = json.loads(Path(path).read_text())
    vertices, edges, a_raw, b_raw = raw.get("vertices"), raw.get("edges"), raw.get("A"), raw.get("B")
    if not isinstance(vertices, list) or not vertices or len(set(vertices)) != len(vertices):
        raise ValueError("vertices must be a nonempty duplicate-free list")
    vertex_set = set(vertices)
    if not isinstance(edges, list):
        raise ValueError("edges must be a list of endpoint pairs")
    if any(not isinstance(edge, list) or len(edge) != 2 or edge[0] not in vertex_set or edge[1] not in vertex_set for edge in edges):
        raise ValueError("each edge must be an endpoint pair drawn from vertices")
    if not isinstance(a_raw, list) or not a_raw or not isinstance(b_raw, list) or not b_raw:
        raise ValueError("A and B must be nonempty vertex lists")
    if any(x not in vertex_set for x in a_raw + b_raw):
        raise ValueError("every port must be a listed vertex")
    a_ports, b_ports = set(a_raw), set(b_raw)
    if len(a_ports) != len(a_raw) or len(b_ports) != len(b_raw):
        raise ValueError("each port list must be duplicate-free")
    if a_ports & b_ports:
        raise ValueError("A and B must be disjoint separately wired ports")
    parsed_edges = [(edge[0], edge[1]) for edge in edges]
    component_list = components(vertices, parsed_edges)
    connected = any(component & a_ports and component & b_ports for component in component_list)
    if not connected:
        return {
            "accepted": True,
            "connected_ports": False,
            "energy_infimum_E0": "0",
            "effective_resistance": "infinity",
            "path_decomposition": [],
            "scope": "separated ports: Lemma 4.1 reciprocal convention",
        }
    anchored = set().union(*(component for component in component_list if component & (a_ports | b_ports)))
    free = [x for x in vertices if x in anchored and x not in a_ports and x not in b_ports]
    free_index = {x: i for i, x in enumerate(free)}
    matrix = [[Fraction() for _ in free] for _ in free]
    rhs = [Fraction() for _ in free]
    for x, y in parsed_edges:
        if x == y:
            continue
        for tail, head in ((x, y), (y, x)):
            if tail in free_index:
                row = free_index[tail]
                matrix[row][row] += 1
                if head in free_index:
                    matrix[row][free_index[head]] -= 1
                elif head in b_ports:
                    rhs[row] += 1
    solution = solve(matrix, rhs) if free else []
    potential = {x: Fraction() for x in vertices}
    for x in b_ports:
        potential[x] = Fraction(1)
    for x, value in zip(free, solution):
        potential[x] = value
    energy = sum((potential[y] - potential[x]) ** 2 for x, y in parsed_edges)
    if energy <= 0:
        raise AssertionError("connected separated ports must have positive energy")
    resistance = 1 / energy
    path_decomposition, traffic = decompose_paths(parsed_edges, potential, a_ports, b_ports, energy)
    traffic_square_sum = sum((value * value for value in traffic), Fraction())
    weights = sum((Fraction(item["weight"]) for item in path_decomposition), Fraction())
    source_current = sum(abs(potential[y] - potential[x]) for x, y in parsed_edges if x in a_ports or y in a_ports)
    return {
        "accepted": traffic_square_sum == resistance and weights == 1 and source_current == energy,
        "connected_ports": True,
        "potential": {str(x): fjson(potential[x]) for x in vertices},
        "energy_infimum_E0": fjson(energy),
        "effective_resistance": fjson(resistance),
        "source_current": fjson(source_current),
        "path_decomposition": path_decomposition,
        "edge_traffic": [fjson(value) for value in traffic],
        "traffic_square_sum": fjson(traffic_square_sum),
        "generator_conversion": "E0 = 2 <u, G_n u>_{L2(mu)} for G_n=n(I-P)",
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: certify_walk_extremal_length.py FIXTURE.json")
    result = certify(sys.argv[1])
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["accepted"]:
        raise SystemExit(1)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, json.JSONDecodeError) as error:
        print(f"rejected input: {error}", file=sys.stderr)
        raise SystemExit(2)
