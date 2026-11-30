#!/usr/bin/env python3
"""Exactly count linear extensions of a finite acyclic prerequisite relation.

Input is a JSON object with distinct string ``elements`` and optional
``precedence_edges``.  Each edge [lower, higher] is the strict requirement
lower < higher.  The representation need not be a Hasse diagram or be
transitively closed.
"""

from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
import sys


class InputError(ValueError):
    """Raised for a malformed relation or a failed exact claim."""


MAX_ELEMENTS = 24


def _elements(value: object) -> list[str]:
    if not isinstance(value, list) or not value:
        raise InputError("elements must be a nonempty list of distinct strings")
    if len(value) > MAX_ELEMENTS:
        raise InputError(f"at most {MAX_ELEMENTS} elements are allowed for this exact tool")
    if any(not isinstance(item, str) or not item for item in value):
        raise InputError("elements must contain nonempty strings only")
    if len(set(value)) != len(value):
        raise InputError("elements must be distinct")
    return value


def _edges(value: object, index: dict[str, int]) -> list[tuple[int, int]]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise InputError("precedence_edges must be a list of [lower, higher] pairs")
    result: list[tuple[int, int]] = []
    seen: set[tuple[int, int]] = set()
    for position, edge in enumerate(value):
        if not isinstance(edge, list) or len(edge) != 2 or not all(isinstance(x, str) for x in edge):
            raise InputError(f"precedence_edges[{position}] must be [lower, higher]")
        lower, higher = edge
        if lower not in index or higher not in index:
            raise InputError(f"precedence_edges[{position}] names an element outside elements")
        pair = (index[lower], index[higher])
        if pair[0] == pair[1]:
            raise InputError("a strict precedence edge cannot be a loop")
        if pair in seen:
            raise InputError("precedence_edges must not repeat an edge")
        seen.add(pair)
        result.append(pair)
    return result


def _topological_order(size: int, edges: list[tuple[int, int]]) -> list[int] | None:
    successors = [[] for _ in range(size)]
    indegree = [0] * size
    for lower, higher in edges:
        successors[lower].append(higher)
        indegree[higher] += 1
    ready = [item for item, degree in enumerate(indegree) if degree == 0]
    order: list[int] = []
    while ready:
        item = ready.pop()
        order.append(item)
        for successor in successors[item]:
            indegree[successor] -= 1
            if indegree[successor] == 0:
                ready.append(successor)
    return order if len(order) == size else None


def certify(payload: dict[str, object]) -> dict[str, object]:
    elements = _elements(payload.get("elements"))
    index = {label: position for position, label in enumerate(elements)}
    edges = _edges(payload.get("precedence_edges"), index)
    topo = _topological_order(len(elements), edges)
    if topo is None:
        raise InputError("precedence_edges contains a directed cycle; no strict partial order was supplied")

    predecessors = [0] * len(elements)
    for lower, higher in edges:
        predecessors[higher] |= 1 << lower
    full = (1 << len(elements)) - 1
    states = 0

    @lru_cache(maxsize=None)
    def count(ideal: int) -> int:
        nonlocal states
        states += 1
        if ideal == full:
            return 1
        total = 0
        for item in range(len(elements)):
            bit = 1 << item
            if not ideal & bit and predecessors[item] & ~ideal == 0:
                total += count(ideal | bit)
        return total

    extensions = count(0)
    claimed = payload.get("claimed_extensions")
    if claimed is not None:
        if not isinstance(claimed, int) or isinstance(claimed, bool) or claimed < 0:
            raise InputError("claimed_extensions must be a nonnegative integer")
        if claimed != extensions:
            raise InputError(f"claimed_extensions={claimed} disagrees with exact value {extensions}")
    return {
        "status": "PASS",
        "elements": elements,
        "precedence_edges": [[elements[lower], elements[higher]] for lower, higher in edges],
        "one_topological_order": [elements[item] for item in topo],
        "linear_extensions": extensions,
        "ideal_states_visited": states,
        "complexity_scope": "exact finite ideal DP; at most 2^n states and O(n 2^n) availability checks",
    }


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: count_finite_poset_linear_extensions.py INPUT.json", file=sys.stderr)
        return 2
    try:
        payload = json.loads(Path(args[0]).read_text())
        if not isinstance(payload, dict):
            raise InputError("input must be a JSON object")
        print(json.dumps(certify(payload), ensure_ascii=False, sort_keys=True))
        return 0
    except (InputError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "REJECT", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
