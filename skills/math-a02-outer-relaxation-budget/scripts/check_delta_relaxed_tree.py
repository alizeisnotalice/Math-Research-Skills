#!/usr/bin/env python3
"""Check an exact finite refinement-tree certificate for delta-relaxed POA."""

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not rational") from error


def vector(raw, dimension, label):
    if not isinstance(raw, list) or len(raw) != dimension:
        raise ValueError(f"{label} must have dimension {dimension}")
    return tuple(rational(value, f"{label}[{index}]") for index, value in enumerate(raw))


def display(value):
    return str(value.numerator) if value.denominator == 1 else str(value)


def check(document):
    required = {"lower", "upper", "delta", "root", "nodes", "edges", "claimed_iteration_nodes"}
    if not isinstance(document, dict) or set(document) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    if not isinstance(document["lower"], list) or not document["lower"]:
        raise ValueError("lower must be a nonempty vector")
    dimension = len(document["lower"])
    lower = vector(document["lower"], dimension, "lower")
    upper = vector(document["upper"], dimension, "upper")
    if any(a > b for a, b in zip(lower, upper)):
        raise ValueError("lower must be componentwise at most upper")
    delta = rational(document["delta"], "delta")
    if delta <= 0:
        raise ValueError("delta must be positive")
    if not isinstance(document["root"], str) or not document["root"]:
        raise ValueError("root must be a nonempty node id")
    if not isinstance(document["nodes"], list) or not document["nodes"]:
        raise ValueError("nodes must be a nonempty list")

    nodes = {}
    for raw in document["nodes"]:
        if not isinstance(raw, dict) or set(raw) != {"id", "point"}:
            raise ValueError("each node needs exactly id and point")
        ident = raw["id"]
        if not isinstance(ident, str) or not ident or ident in nodes:
            raise ValueError("node ids must be distinct nonempty strings")
        point = vector(raw["point"], dimension, f"node {ident}")
        if any(value < a or value > b for value, a, b in zip(point, lower, upper)):
            raise ValueError(f"node {ident} lies outside the stated box")
        nodes[ident] = point
    root = document["root"]
    if root not in nodes or nodes[root] != upper:
        raise ValueError("the root must be the upper corner b")

    if not isinstance(document["edges"], list) or len(document["edges"]) != len(nodes) - 1:
        raise ValueError("a rooted tree needs exactly nodes minus one edges")
    parents = {}
    children = {ident: [] for ident in nodes}
    edge_losses = {}
    for raw in document["edges"]:
        if not isinstance(raw, dict) or set(raw) != {"parent", "child", "projection"}:
            raise ValueError("each edge needs exactly parent, child, and projection")
        parent, child = raw["parent"], raw["child"]
        if parent not in nodes or child not in nodes or parent == child:
            raise ValueError("edge endpoints must be distinct declared nodes")
        if child == root or child in parents:
            raise ValueError("every nonroot node must have one parent")
        projection = vector(raw["projection"], dimension, f"edge {parent}->{child} projection")
        changed = [index for index in range(dimension) if nodes[parent][index] != nodes[child][index]]
        if len(changed) != 1:
            raise ValueError(f"edge {parent}->{child} must alter exactly one coordinate")
        axis = changed[0]
        if any(nodes[parent][index] != nodes[child][index] for index in range(dimension) if index != axis):
            raise ValueError(f"edge {parent}->{child} has an invalid unchanged coordinate")
        if nodes[child][axis] != projection[axis]:
            raise ValueError(f"edge {parent}->{child} child coordinate must equal its projection")
        if any(projection[index] != nodes[parent][index] for index in range(dimension) if index != axis):
            raise ValueError(f"edge {parent}->{child} projection must agree off its refined axis")
        loss = nodes[parent][axis] - projection[axis]
        if loss <= delta:
            raise ValueError(f"edge {parent}->{child} loses {display(loss)}, requiring a strict loss above delta={display(delta)}")
        parents[child] = parent
        children[parent].append(child)
        edge_losses[child] = loss
    if set(parents) != set(nodes) - {root}:
        raise ValueError("edges do not reach every nonroot node from the root")
    for ident in nodes:
        path = set()
        current = ident
        while current != root:
            if current in path:
                raise ValueError("edges contain a cycle")
            path.add(current)
            current = parents.get(current)
            if current is None:
                raise ValueError("a node is disconnected from the root")

    span = sum(b - a for a, b in zip(lower, upper))
    depth_limit = span.numerator // (span.denominator * delta) + 1
    if dimension == 1:
        node_limit = depth_limit
    else:
        node_limit = (dimension ** depth_limit - 1) // (dimension - 1)
    leaves = []
    path_records = []
    for ident in nodes:
        if children[ident]:
            continue
        leaves.append(ident)
        route = []
        current = ident
        while current != root:
            route.append(current)
            current = parents[current]
        route.append(root)
        route.reverse()
        loss = sum((edge_losses[name] for name in route[1:]), Fraction())
        direct = sum(nodes[root][i] - nodes[ident][i] for i in range(dimension))
        if loss != direct or loss <= delta * (len(route) - 1):
            raise AssertionError("the path-loss identity failed")
        if len(route) > depth_limit:
            raise AssertionError("a path exceeds the certified depth")
        path_records.append({"leaf": ident, "nodes": len(route), "coordinate_loss": display(loss)})
    if len(nodes) > node_limit:
        raise AssertionError("the supplied tree exceeds the source node budget")
    visits = document["claimed_iteration_nodes"]
    if not isinstance(visits, list) or any(not isinstance(name, str) for name in visits):
        raise ValueError("claimed_iteration_nodes must be a list of node ids")
    if len(set(visits)) != len(visits) or any(name not in nodes for name in visits):
        raise ValueError("claimed iteration nodes must be distinct declared nodes")
    if len(visits) > node_limit:
        raise AssertionError("claimed iterations exceed the source node budget")
    return {
        "status": "certified-finite-tree",
        "dimension": dimension,
        "delta": display(delta),
        "depth_limit": depth_limit,
        "node_limit": node_limit,
        "tree_nodes": len(nodes),
        "claimed_iterations": len(visits),
        "minimum_edge_coordinate_loss": display(min(edge_losses.values()) if edge_losses else Fraction()),
        "leaf_paths": path_records,
        "scope": "A finite exact trace of the Lemma 2 and Theorem 2 counting argument only.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
