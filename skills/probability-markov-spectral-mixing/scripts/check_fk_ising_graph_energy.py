#!/usr/bin/env python3
"""Exactly check the finite multigraph convention in FK--Ising Lemma 2.1."""

import json
import sys
from fractions import Fraction


def parse_fraction(value):
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError("vertex functions must use integers or exact rational strings")


def as_json(value):
    return str(value) if isinstance(value, Fraction) else value


def main(path):
    with open(path, encoding="utf-8") as stream:
        fixture = json.load(stream)
    edges = fixture.get("edges")
    raw_u = fixture.get("u")
    raw_v = fixture.get("v")
    if not isinstance(edges, list) or not edges:
        raise ValueError("edges must be a nonempty list of endpoint pairs")
    if not isinstance(raw_u, list) or not isinstance(raw_v, list) or len(raw_u) != len(raw_v):
        raise ValueError("u and v must be equally long vertex-function lists")
    vertex_count = len(raw_u)
    if vertex_count == 0:
        raise ValueError("at least one vertex is required")
    if any(not isinstance(edge, list) or len(edge) != 2 for edge in edges):
        raise ValueError("each edge must be a two-element endpoint list")
    if any(not isinstance(x, int) or not 0 <= x < vertex_count for edge in edges for x in edge):
        raise ValueError("edge endpoints must be valid integer vertex indices")
    u = [parse_fraction(x) for x in raw_u]
    v = [parse_fraction(x) for x in raw_v]
    degrees = [0] * vertex_count
    neighbors = [[0] * vertex_count for _ in range(vertex_count)]
    adjacency = [set() for _ in range(vertex_count)]
    for x, y in edges:
        if x == y:
            degrees[x] += 2
            neighbors[x][x] += 2
        else:
            degrees[x] += 1
            degrees[y] += 1
            neighbors[x][y] += 1
            neighbors[y][x] += 1
            adjacency[x].add(y)
            adjacency[y].add(x)
    if any(degree == 0 for degree in degrees):
        raise ValueError("the degree-stationary walk requires no isolated vertex")
    seen, stack = {0}, [0]
    while stack:
        x = stack.pop()
        for y in adjacency[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    if len(seen) != vertex_count:
        raise ValueError("the multigraph must be connected after loops are ignored")
    edge_count = len(edges)
    mu = [Fraction(degree, 2 * edge_count) for degree in degrees]
    transition = [[Fraction(neighbors[x][y], degrees[x]) for y in range(vertex_count)] for x in range(vertex_count)]
    generator = [[edge_count * ((1 if x == y else 0) - transition[x][y]) for y in range(vertex_count)] for x in range(vertex_count)]
    stationary = [sum(mu[x] * transition[x][y] for x in range(vertex_count)) for y in range(vertex_count)]
    detailed_balance = all(mu[x] * transition[x][y] == mu[y] * transition[y][x] for x in range(vertex_count) for y in range(vertex_count))
    gv = [sum(generator[x][y] * v[y] for y in range(vertex_count)) for x in range(vertex_count)]
    form = sum(mu[x] * u[x] * gv[x] for x in range(vertex_count))
    edge_form = sum((u[y] - u[x]) * (v[y] - v[x]) for x, y in edges) / 2
    constants = [sum(generator[x][y] for y in range(vertex_count)) for x in range(vertex_count)]
    output = {
        "edge_count": edge_count,
        "degrees": degrees,
        "stationary_measure": [as_json(x) for x in mu],
        "stationary_check": [as_json(x) for x in stationary],
        "detailed_balance": detailed_balance,
        "dirichlet_form": as_json(form),
        "edge_sum_half": as_json(edge_form),
        "constant_kernel_check": [as_json(x) for x in constants],
        "accepted": stationary == mu and detailed_balance and form == edge_form and constants == [0] * vertex_count,
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    if not output["accepted"]:
        raise SystemExit(1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_fk_ising_graph_energy.py FIXTURE.json")
    main(sys.argv[1])
