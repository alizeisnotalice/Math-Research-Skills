#!/usr/bin/env python3
"""Certify finite systems of distinct representatives for two-endpoint rows.

The rows are edges of a finite loop-free endpoint multigraph. Hall holds
exactly when every connected component has at most as many edges as vertices.
Each valid component is therefore a tree or a unicyclic multigraph. The
checker uses leaf peeling and a cycle orientation to construct representatives
without enumerating row subsets.
"""

from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path


def components(rows):
    seen = set()
    by_endpoint = {}
    for row, endpoints in rows.items():
        for endpoint in endpoints:
            by_endpoint.setdefault(endpoint, []).append(row)
    answer = []
    for seed in rows:
        if seed in seen:
            continue
        component_rows, component_endpoints = [], []
        endpoint_seen = set()
        todo = deque([seed])
        seen.add(seed)
        while todo:
            row = todo.popleft()
            component_rows.append(row)
            for endpoint in rows[row]:
                if endpoint not in endpoint_seen:
                    endpoint_seen.add(endpoint)
                    component_endpoints.append(endpoint)
                for neighbour in by_endpoint[endpoint]:
                    if neighbour not in seen:
                        seen.add(neighbour)
                        todo.append(neighbour)
        answer.append((tuple(component_rows), tuple(component_endpoints)))
    return answer


def component_records(parts):
    return [
        {"rows": list(row_names), "endpoints": list(endpoint_names),
         "excess_edges": len(row_names) - len(endpoint_names)}
        for row_names, endpoint_names in parts
    ]


def component_matching(rows, row_names, endpoint_names):
    """Match a tree or unicyclic loop-free multigraph in linear time."""
    alive_rows = set(row_names)
    degree = {endpoint: 0 for endpoint in endpoint_names}
    incident = {endpoint: [] for endpoint in endpoint_names}
    for row in row_names:
        for endpoint in rows[row]:
            degree[endpoint] += 1
            incident[endpoint].append(row)
    leaves = deque(endpoint for endpoint in endpoint_names if degree[endpoint] == 1)
    assigned = {}

    while leaves:
        endpoint = leaves.popleft()
        row = next((item for item in incident[endpoint] if item in alive_rows), None)
        if row is None:
            continue
        assigned[row] = endpoint
        alive_rows.remove(row)
        for neighbour in rows[row]:
            degree[neighbour] -= 1
            if degree[neighbour] == 1:
                leaves.append(neighbour)

    if not alive_rows:
        return assigned

    cycle_vertices = {endpoint for row in alive_rows for endpoint in rows[row]}
    if len(alive_rows) != len(cycle_vertices):
        raise AssertionError("valid component did not reduce to one cycle")
    start = next(endpoint for endpoint in endpoint_names if endpoint in cycle_vertices)
    current = start
    while alive_rows:
        row = next((item for item in incident[current] if item in alive_rows), None)
        if row is None:
            raise AssertionError("cycle traversal reached a dead end")
        assigned[row] = current
        alive_rows.remove(row)
        left, right = rows[row]
        current = right if left == current else left
    if current != start:
        raise AssertionError("remaining edges did not form a cycle")
    return assigned


def matching(rows, parts):
    result = {}
    for row_names, endpoint_names in parts:
        result.update(component_matching(rows, row_names, endpoint_names))
    if len(result) != len(rows) or len(set(result.values())) != len(rows):
        raise AssertionError("component constructions did not produce an SDR")
    return result


def check(data):
    if not isinstance(data, dict) or set(data) - {"rows", "claimed_matching"}:
        raise ValueError("input must contain rows and optional claimed_matching")
    raw_rows = data.get("rows")
    if not isinstance(raw_rows, dict) or not raw_rows:
        raise ValueError("rows must be a nonempty object")
    rows = {}
    for name, endpoints in raw_rows.items():
        if not isinstance(name, str) or not name:
            raise ValueError("each row name must be a nonempty string")
        if (not isinstance(endpoints, list) or len(endpoints) != 2
                or any(not isinstance(value, str) or not value for value in endpoints)
                or endpoints[0] == endpoints[1]):
            raise ValueError(f"row {name!r} must have two distinct nonempty endpoint labels")
        rows[name] = tuple(sorted(endpoints))

    parts = components(rows)
    grouped = component_records(parts)
    for row_names, endpoint_names in parts:
        if len(row_names) > len(endpoint_names):
            return {"valid": False,
                    "obstruction": {"rows": list(row_names),
                                    "endpoints": list(endpoint_names)},
                    "components": grouped}

    found = matching(rows, parts)
    claimed = data.get("claimed_matching")
    if claimed is not None:
        if not isinstance(claimed, dict) or set(claimed) != set(rows):
            raise ValueError("claimed_matching must name every row exactly once")
        if (any(claimed[row] not in rows[row] for row in rows)
                or len(set(claimed.values())) != len(rows)):
            raise ValueError("claimed_matching is not an injective endpoint choice")
    return {"valid": True, "components": grouped, "matching": found}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
