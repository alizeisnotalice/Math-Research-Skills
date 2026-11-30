#!/usr/bin/env python3
"""Exact finite obstruction to a proposed strong-inertia premise in a free group."""

import argparse
import json
import sys
from collections import deque


def fail(message):
    raise ValueError(message)


def parse_graph(raw, name, alphabet):
    vertices = raw.get("vertices")
    base = raw.get("base")
    edges = raw.get("edges")
    if not isinstance(vertices, list) or not vertices or len(set(vertices)) != len(vertices):
        fail(f"{name}.vertices must be a nonempty list of distinct names")
    if not all(isinstance(vertex, str) and vertex for vertex in vertices):
        fail(f"{name}.vertices must contain nonempty strings")
    if base not in vertices or not isinstance(edges, list):
        fail(f"{name} needs a base vertex and an edges list")
    out = {vertex: {} for vertex in vertices}
    for number, edge in enumerate(edges, 1):
        if not isinstance(edge, dict):
            fail(f"{name}.edges[{number}] is not an object")
        u, v, label = edge.get("u"), edge.get("v"), edge.get("label")
        if u not in out or v not in out or label not in alphabet:
            fail(f"{name}.edges[{number}] has an unknown endpoint or generator")
        for start, token, end in ((u, label, v), (v, label.upper(), u)):
            if token in out[start]:
                fail(f"{name} is not an immersion at {start!r} on {token!r}")
            out[start][token] = end
    reached, queue = {base}, deque([base])
    while queue:
        vertex = queue.popleft()
        for target in out[vertex].values():
            if target not in reached:
                reached.add(target)
                queue.append(target)
    if reached != set(vertices):
        fail(f"{name} is not connected from its base vertex")
    if len(vertices) > 1 and any(len(out[vertex]) < 2 for vertex in vertices):
        fail(f"{name} is not a core graph: it has a valence-zero or valence-one vertex")
    positive_edges = len(edges)
    rank = positive_edges - len(vertices) + 1
    if rank < 0:
        fail(f"{name} has impossible negative rank")
    return {"vertices": vertices, "out": out, "rank": rank}


def components(left, right, alphabet):
    unseen = {(u, v) for u in left["vertices"] for v in right["vertices"]}
    answer = []
    while unseen:
        first = next(iter(unseen))
        unseen.remove(first)
        component, queue = {first}, deque([first])
        while queue:
            u, v = queue.popleft()
            for token in [*alphabet, *(letter.upper() for letter in alphabet)]:
                if token in left["out"][u] and token in right["out"][v]:
                    target = (left["out"][u][token], right["out"][v][token])
                    if target not in component:
                        component.add(target)
                        unseen.discard(target)
                        queue.append(target)
        edge_count = sum(
            1
            for u, v in component
            for letter in alphabet
            if letter in left["out"][u] and letter in right["out"][v]
        )
        rank = edge_count - len(component) + 1
        answer.append({
            "vertices": sorted([f"{u}|{v}" for u, v in component]),
            "edges": edge_count,
            "rank": rank,
            "reduced_rank": max(rank - 1, 0),
        })
    return sorted(answer, key=lambda item: item["vertices"])


def check(raw):
    alphabet = raw.get("alphabet")
    if not isinstance(alphabet, list) or not alphabet or len(set(alphabet)) != len(alphabet):
        fail("alphabet must be a nonempty list of distinct generators")
    if not all(isinstance(letter, str) and len(letter) == 1 and letter.isascii() and letter.islower() for letter in alphabet):
        fail("alphabet generators must be distinct one-character lowercase ASCII letters")
    left = parse_graph(raw.get("E", {}), "E", alphabet)
    right = parse_graph(raw.get("S", {}), "S", alphabet)
    product = components(left, right, alphabet)
    ledger = sum(item["reduced_rank"] for item in product)
    budget = max(right["rank"] - 1, 0)
    return {
        "valid_fixed_witness": ledger <= budget,
        "E_rank": left["rank"],
        "S_rank": right["rank"],
        "S_reduced_rank_budget": budget,
        "product_components": product,
        "sum_component_reduced_ranks": ledger,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", help="JSON certificate with E and S Stallings core graphs")
    args = parser.parse_args()
    try:
        with open(args.certificate, encoding="utf-8") as handle:
            result = check(json.load(handle))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    if result["valid_fixed_witness"]:
        print("PASS: this finite S witness satisfies the strong-inertia ledger for E.")
        return 0
    print("REJECT: this S witness disproves strong inertia of E in the ambient free group.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
