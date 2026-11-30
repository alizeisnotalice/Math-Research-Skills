#!/usr/bin/env python3
"""Construct a small finite exceptional-family cover by conditional expectation."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("rational data must use integers or exact strings")
    return Fraction(value)


def build(data):
    keys = {"edges", "rho", "degree_threshold", "min_edges", "pair_probability"}
    if not isinstance(data, dict) or set(data) != keys:
        raise ValueError("input needs edges, rho, degree_threshold, min_edges, and pair_probability")
    rho = rational(data["rho"])
    threshold = rational(data["degree_threshold"])
    sample_probability = rational(data["pair_probability"])
    target = data["min_edges"]
    if not 0 < rho < 1 or threshold < 0 or not 0 < sample_probability < 1:
        raise ValueError("require rho and pair_probability in (0,1) and a nonnegative degree threshold")
    if type(target) is not int or target < 1:
        raise ValueError("min_edges must be a positive integer")
    raw_edges = data["edges"]
    if not isinstance(raw_edges, list) or not raw_edges:
        raise ValueError("edges must be a nonempty list")
    edges = []
    width = len(raw_edges[0]) if isinstance(raw_edges[0], list) else 0
    for row in raw_edges:
        if not width or not isinstance(row, list) or len(row) != width or any(type(label) is not int for label in row):
            raise ValueError("edges must have a fixed positive size and integer labels")
        edge = tuple(sorted(set(row)))
        if len(edge) != width:
            raise ValueError("an edge repeats a label")
        edges.append(edge)
    if len(set(edges)) != len(edges):
        raise ValueError("edges must be distinct")

    counts = Counter(subset for edge in edges for size in range(width+1) for subset in combinations(edge, size))
    large = {
        frozenset(subset) for subset, count in counts.items()
        if count * rho**(width-len(subset)) > threshold
    }
    regular = [frozenset(edge) for edge in edges if not any(part <= set(edge) for part in large)]
    pair_cost = {(i,j): rho**len(a|b) for (i,a),(j,b) in product(enumerate(regular), repeat=2)}
    groups = list(combinations(range(len(regular)), target))
    residual_unions = [frozenset.union(*(regular[i] for i in group)) for group in groups]
    remaining = [target * target for _ in groups]
    miss = 1 - sample_probability
    residual_cost = [rho**len(union) * miss**(target*target) for union in residual_unions]
    pair_groups = defaultdict(list)
    for index, group in enumerate(groups):
        for pair in product(group, repeat=2):
            pair_groups[pair].append(index)

    fixed = sum((rho**len(subset) for subset in large), Fraction())
    expected = fixed + sample_probability * sum(pair_cost.values()) + sum(residual_cost)
    selected = set()
    pair_indices = []
    for (i,j), cost in pair_cost.items():
        active = [index for index in pair_groups[(i,j)] if remaining[index]]
        # Compare the two conditional expectations after cancelling the common terms.
        if cost * miss <= sum((residual_cost[index] for index in active), Fraction()):
            selected.add(regular[i] | regular[j])
            pair_indices.append([i,j])
            for index in active:
                residual_cost[index] = Fraction()
                remaining[index] = 0
        else:
            for index in active:
                residual_cost[index] /= miss
                remaining[index] -= 1

    # At completion remaining is zero both for eliminated and uncovered groups.
    residual = {union for union, cost in zip(residual_unions, residual_cost, strict=True) if cost}
    cover = large | selected | residual
    cost = sum((rho**len(subset) for subset in cover), Fraction())
    if cost > expected:
        raise ArithmeticError("the exact cover cost exceeds the initial expectation")
    if any(not any(generator <= union for generator in selected | residual) for union in residual_unions):
        raise ArithmeticError("an m-edge regular union has no covering witness")
    return {
        "rho": str(rho),
        "regular_edge_count": len(regular),
        "regular_edges": [sorted(edge) for edge in regular],
        "high_degree_count": len(large),
        "selected_ordered_pairs": pair_indices,
        "remaining_generators": len(residual),
        "initial_expected_cost_upper": str(expected),
        "cover_cost": str(cost),
        "cover": [list(row) for row in sorted(tuple(sorted(item)) for item in cover)],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = build(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
