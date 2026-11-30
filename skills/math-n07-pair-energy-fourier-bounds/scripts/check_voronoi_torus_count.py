#!/usr/bin/env python3
"""Exact integer audit for the torus Voronoi incidence count in Lemma 4.1.

The input ledger must have faces, vertices, edges, and face_edge_incidences.
vertex_degrees is optional.  It is deliberately a ledger checker, not a Voronoi
constructor or a Coulomb-energy verifier.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED = ("faces", "vertices", "edges", "face_edge_incidences")


def nonnegative_int(data: dict, key: str) -> int:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{key} must be a nonnegative JSON integer")
    return value


def check(data: dict) -> dict:
    missing = [key for key in REQUIRED if key not in data]
    if missing:
        raise ValueError("missing required keys: " + ", ".join(missing))
    n = nonnegative_int(data, "faces")
    vertices = nonnegative_int(data, "vertices")
    edges = nonnegative_int(data, "edges")
    incidences = nonnegative_int(data, "face_edge_incidences")
    if n < 1:
        raise ValueError("faces must be positive")
    degree_sum = None
    min_degree = None
    if "vertex_degrees" in data:
        degrees = data["vertex_degrees"]
        if not isinstance(degrees, list) or len(degrees) != vertices:
            raise ValueError("vertex_degrees must be a list with one entry per vertex")
        if any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in degrees):
            raise ValueError("vertex_degrees must contain nonnegative JSON integers")
        degree_sum = sum(degrees)
        min_degree = min(degrees) if degrees else None
    checks = {
        "torus_euler": vertices - edges + n == 0,
        "vertex_degree_lower_bound": 3 * vertices <= 2 * edges,
        "face_edge_incidences_equal_2E": incidences == 2 * edges,
        "incidence_bound": incidences <= 6 * n,
    }
    if degree_sum is not None:
        checks["degree_sum_equal_2E"] = degree_sum == 2 * edges
        checks["every_vertex_degree_at_least_3"] = min_degree is not None and min_degree >= 3
    return {
        "status": "pass" if all(checks.values()) else "reject",
        "input": {"faces": n, "vertices": vertices, "edges": edges,
                  "face_edge_incidences": incidences},
        "derived": {"six_faces": 6 * n, "two_edges": 2 * edges,
                    "euler_residual": vertices - edges + n,
                    "degree_sum": degree_sum},
        "checks": checks,
        "scope": "exact finite combinatorial ledger only; it does not certify Voronoi geometry or a Coulomb-energy inequality",
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {argv[0]} INPUT.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        result = check(data)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "reject", "error": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
