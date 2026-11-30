#!/usr/bin/env python3
"""Search rational A/BA orbits and replay a complete branch-bound certificate."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from heapq import heappop, heappush
from itertools import pairwise
import json
from pathlib import Path

ZERO = Fraction(0)
HALF = Fraction(1, 2)
ONE = Fraction(1)
TRIANGLE = ((HALF, HALF), (ZERO, ONE), (ZERO, HALF))
IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
MAPS = (((1, 0, 0), (1, 1, 1), (2, 0, 2)),
        ((0, 1, 0), (2, 0, 1), (2, 0, 2)))


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("supply integers or rational strings")
    return Fraction(value)


def vector(values, length):
    if not isinstance(values, list) or len(values) != length:
        raise ValueError(f"expected a list of {length} rational entries")
    return tuple(map(rational, values))


def affine(form, point):
    return form[0] * point[0] + form[1] * point[1] + form[2]


def matmul(left, right):
    columns = tuple(zip(*right))
    return tuple(tuple(sum(a * b for a, b in zip(row, column))
                       for column in columns) for row in left)


def image(matrix, point):
    k, l, w = (affine(row, point) for row in matrix)
    return k / w, l / w


def in_triangle(point):
    k, l = point
    return k >= 0 and l >= HALF and k + l <= ONE


@dataclass(frozen=True)
class Problem:
    seeds: tuple
    constraints: tuple
    objective: tuple
    tolerance: Fraction
    node_budget: int

    @classmethod
    def from_json(cls, data):
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        seeds = tuple(vector(row, 2) for row in data.get("seeds", [[0, 1]]))
        if not seeds or not all(map(in_triangle, seeds)):
            raise ValueError("seeds must be a nonempty list of points inside T")
        constraints = []
        for row in data.get("constraints", []):
            strict = row.get("strict", False)
            if type(strict) is not bool:
                raise ValueError("strict must be a Boolean")
            constraints.append((vector(row["form"], 3), strict))
        objective = tuple((vector(row["numerator"], 3), vector(row["denominator"], 3))
                          for row in data["objective"])
        if not objective or any(affine(den, v) <= 0 for _, den in objective for v in TRIANGLE):
            raise ValueError("provide at least one ratio with denominator positive throughout T")
        tolerance = rational(data.get("tolerance", "1/1000"))
        budget = data.get("node_budget", 1000)
        if tolerance < 0 or type(budget) is not int or budget < 0:
            raise ValueError("use nonnegative tolerance and integer node_budget")
        return cls(seeds, tuple(constraints), objective, tolerance, budget)

    def feasible(self, point):
        for form, strict in self.constraints:
            value = affine(form, point)
            if value < 0 or (strict and value == 0):
                return False
        return True

    def value(self, point):
        return max(affine(num, point) / affine(den, point) for num, den in self.objective)


def clip(polygon, form):
    if not polygon:
        return ()
    result = []
    for first, second in pairwise((*polygon, polygon[0])):
        x, y = affine(form, first), affine(form, second)
        if x >= 0:
            result.append(first)
        if (x < 0 < y) or (y < 0 < x):
            alpha = x / (x - y)
            result.append(tuple(a + alpha * (b - a) for a, b in zip(first, second)))
    return tuple(dict.fromkeys(result))


def node_lower_bound(problem, matrix):
    vertices = tuple(image(matrix, v) for v in TRIANGLE)
    for form, _ in problem.constraints:
        vertices = clip(vertices, form)
        if not vertices:
            return None
    if any(strict and all(affine(form, v) <= 0 for v in vertices)
           for form, strict in problem.constraints):
        return None
    return max(min(affine(num, v) / affine(den, v) for v in vertices)
               for num, den in problem.objective)


def best_at_node(problem, word, matrix, incumbent):
    for index, seed in enumerate(problem.seeds):
        point = image(matrix, seed)
        if problem.feasible(point):
            candidate = (problem.value(point), word, index, point)
            if incumbent is None or candidate < incumbent:
                incumbent = candidate
    return incumbent


def result_summary(problem, incumbent, leaves, expanded):
    live = [rational(leaf["lower"]) for leaf in leaves if leaf["reason"] == "frontier"]
    lower = min(live) if live else None
    upper = None
    witness = None
    if incumbent is not None:
        upper, word, index, point = incumbent
        lower = upper if lower is None else min(lower, upper)
        witness = {"path": word, "seed_index": index, "point": [str(x) for x in point]}
    if lower is None:
        status = "infeasible"
    elif upper is None:
        status = "lower-bound-only"
    elif lower == upper:
        status = "exact"
    else:
        status = "bounded"
    return {"status": status,
            "lower": None if lower is None else str(lower),
            "upper": None if upper is None else str(upper),
            "tolerance_met": upper is not None and upper - lower <= problem.tolerance,
            "incumbent": witness, "expanded": expanded, "frontier_count": len(live)}


def search(problem):
    queue = []
    leaves = {}
    incumbent = None

    def add(word, matrix):
        nonlocal incumbent
        bound = node_lower_bound(problem, matrix)
        if bound is None:
            leaves[word] = {"path": word, "reason": "infeasible", "lower": None}
        else:
            incumbent = best_at_node(problem, word, matrix, incumbent)
            heappush(queue, (bound, len(word), word, matrix))

    add("", IDENTITY)
    expanded = 0
    while queue and expanded < problem.node_budget:
        if incumbent is not None and incumbent[0] - queue[0][0] <= problem.tolerance:
            break
        _, _, word, matrix = heappop(queue)
        expanded += 1
        for symbol, operation in enumerate(MAPS):
            add(word + str(symbol), matmul(matrix, operation))

    for bound, _, word, _ in queue:
        reason = "dominated" if incumbent is not None and bound >= incumbent[0] else "frontier"
        leaves[word] = {"path": word, "reason": reason, "lower": str(bound)}
    ordered_leaves = [leaves[word] for word in sorted(leaves)]
    result = result_summary(problem, incumbent, ordered_leaves, expanded)
    return {**result, "leaves": ordered_leaves}


def verify(problem, certificate):
    terminals = {}
    splits = set()
    for leaf in certificate["leaves"]:
        word = leaf["path"]
        if not isinstance(word, str) or set(word) - {"0", "1"} or word in terminals:
            raise ValueError("duplicate or invalid leaf path")
        terminals[word] = leaf
        splits.update(word[:i] for i in range(len(word)))
    if terminals.keys() & splits:
        raise ValueError("a leaf also has descendants")

    best = None
    evaluated = []
    pending = [("", IDENTITY)]
    while pending:
        word, matrix = pending.pop()
        best = best_at_node(problem, word, matrix, best)
        if word in splits:
            for symbol, operation in enumerate(MAPS):
                pending.append((word + str(symbol), matmul(matrix, operation)))
        else:
            if word not in terminals:
                raise ValueError(f"coverage gap at path {word!r}")
            evaluated.append((terminals[word], node_lower_bound(problem, matrix)))

    for leaf, bound in evaluated:
        if bound is None:
            expected_reason, expected_bound = "infeasible", None
        else:
            expected_reason = "dominated" if best is not None and bound >= best[0] else "frontier"
            expected_bound = str(bound)
        if leaf["reason"] != expected_reason or leaf["lower"] != expected_bound:
            raise ValueError(f"invalid leaf decision or lower bound at path {leaf['path']!r}")
    result = result_summary(problem, best, list(terminals.values()), len(splits))
    if any(result[key] != certificate.get(key) for key in result):
        raise ValueError("reported global bound, witness, or count differs from replay")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="rational problem JSON")
    parser.add_argument("--verify", type=Path, help="replay a previously emitted certificate")
    args = parser.parse_args()
    try:
        problem = Problem.from_json(json.loads(args.input.read_text()))
        if args.verify is None:
            result = search(problem)
        else:
            result = verify(problem, json.loads(args.verify.read_text()))
            result["replayed"] = True
    except (OSError, KeyError, TypeError, AttributeError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
