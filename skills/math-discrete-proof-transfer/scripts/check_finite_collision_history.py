#!/usr/bin/env python3
"""Exact finite checks for component partitions and Boolean inversion.

This deliberately checks only the finite combinatorics abstracted from the
two cited Boltzmann papers.  Edges are caller-supplied contact indicators;
they are not computed from a Hamiltonian flow.
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path


def _norm_block(block):
    return tuple(sorted(block))


def _norm_partition(parts):
    return tuple(sorted((_norm_block(x) for x in parts)))


def partitions(xs):
    """Yield each set partition of the ordered finite tuple exactly once."""
    if not xs:
        yield ()
        return
    first, *tail = xs
    for part in partitions(tuple(tail)):
        yield ((first,),) + part
        for index in range(len(part)):
            replacement = tuple(sorted((first,) + tuple(part[index])))
            yield part[:index] + (replacement,) + part[index + 1 :]


def connected(block, edges):
    if len(block) < 2:
        return True
    todo = [block[0]]
    seen = set(todo)
    allowed = set(block)
    while todo:
        x = todo.pop()
        for a, b in edges:
            if a == x and b in allowed and b not in seen:
                seen.add(b)
                todo.append(b)
            if b == x and a in allowed and a not in seen:
                seen.add(a)
                todo.append(a)
    return seen == allowed


def no_cross_contact(left, right, edges):
    left, right = set(left), set(right)
    return all(not ((a in left and b in right) or (a in right and b in left))
               for a, b in edges)


def graph_components(labels, edges):
    unseen = set(labels)
    out = []
    while unseen:
        seed = min(unseen)
        todo, component = [seed], {seed}
        unseen.remove(seed)
        while todo:
            x = todo.pop()
            for a, b in edges:
                y = b if a == x else a if b == x else None
                if y is not None and y in unseen:
                    unseen.remove(y)
                    component.add(y)
                    todo.append(y)
        out.append(tuple(sorted(component)))
    return _norm_partition(out)


def check_component_partition(spec):
    labels = tuple(spec["labels"])
    if len(set(labels)) != len(labels) or any(not isinstance(x, str) for x in labels):
        raise ValueError("labels must be distinct strings")
    edges = {tuple(sorted(edge)) for edge in spec["contact_edges"]}
    if any(len(edge) != 2 or edge[0] == edge[1] for edge in edges):
        raise ValueError("contact_edges must be pairs of distinct labels")
    if any(x not in labels for edge in edges for x in edge):
        raise ValueError("contact_edges contains an unknown label")
    actual = graph_components(labels, edges)
    expected = _norm_partition(spec["expected_components"])
    if actual != expected:
        raise ValueError(f"expected_components is {expected}, but the contact graph gives {actual}")

    nonzero = []
    for part in partitions(labels):
        part = _norm_partition(part)
        kappa = all(connected(block, edges) for block in part)
        chi = all(no_cross_contact(a, b, edges)
                  for a, b in itertools.combinations(part, 2))
        if kappa and chi:
            nonzero.append(part)
    if nonzero != [actual]:
        raise AssertionError(f"partition identity failed; nonzero terms are {nonzero}")
    return {"partition_terms": len(list(partitions(labels))), "surviving_partition": actual}


def key(subset):
    return ",".join(sorted(subset))


def check_boolean_inversion(spec):
    blocks = tuple(spec["blocks"])
    if len(set(blocks)) != len(blocks) or any(not isinstance(x, str) for x in blocks):
        raise ValueError("blocks must be distinct strings")
    values = spec["values"]
    all_subsets = [frozenset(s) for n in range(len(blocks) + 1)
                   for s in itertools.combinations(blocks, n)]
    required = {key(s) for s in all_subsets}
    if set(values) != required:
        raise ValueError("values must contain exactly one entry for every block subset")
    if any(not isinstance(values[key(s)], int) for s in all_subsets):
        raise ValueError("values must be exact integers")
    kernels = {}
    for subset in all_subsets:
        kernels[key(subset)] = sum(((-1) ** (len(subset) - len(small))) * values[key(small)]
                                   for n in range(len(subset) + 1)
                                   for small in itertools.combinations(sorted(subset), n))
    reconstructed = {}
    for subset in all_subsets:
        reconstructed[key(subset)] = sum(kernels[key(small)]
                                         for n in range(len(subset) + 1)
                                         for small in itertools.combinations(sorted(subset), n))
    if reconstructed != values:
        raise AssertionError("Boolean inversion did not reconstruct the supplied values")
    return {"boolean_coefficients": kernels, "subsets": len(all_subsets)}


def run_file(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {
        "component_partition": check_component_partition(data["component_partition"]),
        "boolean_inversion": check_boolean_inversion(data["boolean_inversion"]),
    }


def self_test():
    labels = ("0", "1", "2", "3")
    possible = list(itertools.combinations(labels, 2))
    for chosen in range(1 << len(possible)):
        edges = [list(possible[i]) for i in range(len(possible)) if chosen & (1 << i)]
        check_component_partition({"labels": list(labels), "contact_edges": edges,
                                   "expected_components": [list(x) for x in graph_components(labels, {tuple(x) for x in edges})]})
    for n in range(5):
        blocks = [str(i) for i in range(n)]
        values = {key(s): sum((i + 2) ** 2 for i in range(len(s) + 1)) - 3 * len(s)
                  for r in range(n + 1) for s in itertools.combinations(blocks, r)}
        check_boolean_inversion({"blocks": blocks, "values": values})
    return {"graphs_checked": 64, "boolean_universes_checked": 5}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON finite contact/Boolean record")
    parser.add_argument("--self-test", action="store_true", help="exhaust all graphs on four labels")
    args = parser.parse_args()
    if bool(args.input) == bool(args.self_test):
        parser.error("supply exactly one of INPUT or --self-test")
    try:
        result = self_test() if args.self_test else run_file(args.input)
    except (ValueError, AssertionError, KeyError, json.JSONDecodeError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
