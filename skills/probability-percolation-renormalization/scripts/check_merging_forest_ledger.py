#!/usr/bin/env python3
"""Certify the finite Kruskal life ledger used in merging-forest estimates."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, label: str) -> Fraction:
    if not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    return Fraction(value)


def point(value: object, label: str) -> tuple[Fraction, Fraction]:
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{label} must be a two-coordinate list")
    return rational(value[0], f"{label}[0]"), rational(value[1], f"{label}[1]")


class UnionFind:
    def __init__(self, count: int) -> None:
        self.parent = list(range(count))

    def find(self, vertex: int) -> int:
        while self.parent[vertex] != vertex:
            self.parent[vertex] = self.parent[self.parent[vertex]]
            vertex = self.parent[vertex]
        return vertex

    def union(self, first: int, second: int) -> bool:
        first, second = self.find(first), self.find(second)
        if first == second:
            return False
        self.parent[second] = first
        return True


def squared_distance(first: tuple[Fraction, Fraction], second: tuple[Fraction, Fraction]) -> Fraction:
    return sum((a - b) ** 2 for a, b in zip(first, second))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("input must be an object")
        sites_data, roots_data = data.get("sites"), data.get("roots")
        if not isinstance(sites_data, list) or not sites_data:
            raise ValueError("sites must be a nonempty list")
        if not isinstance(roots_data, list):
            raise ValueError("roots must be a list")
        sites = [point(value, f"sites[{index}]") for index, value in enumerate(sites_data)]
        roots = [point(value, f"roots[{index}]") for index, value in enumerate(roots_data)]
        if len(set(sites)) != len(sites):
            raise ValueError("site positions must be distinct")
        lower, upper = rational(data.get("b"), "b"), rational(data.get("L"), "L")
        if not 0 < lower < upper:
            raise ValueError("require 0 < b < L")

        # Roots are a virtual sink.  Accepted site edges form the exact ledger.
        count, sink = len(sites), len(sites) + len(roots)
        union_find = UnionFind(sink + 1)
        for root in range(len(roots)):
            union_find.union(sink, count + root)
        candidates: list[tuple[Fraction, int, int, int]] = []
        for left in range(count):
            for right in range(left + 1, count):
                candidates.append((squared_distance(sites[left], sites[right]), 0, left, right))
            for root, root_point in enumerate(roots):
                candidates.append((squared_distance(sites[left], root_point), 1, left, count + root))
        candidates.sort(key=lambda row: (row[0], row[1], row[2], row[3]))
        ceiling_squared = upper * upper
        recorded = []
        for distance_squared, kind, left, right in candidates:
            if distance_squared > ceiling_squared:
                break
            if union_find.union(left, right):
                clipped_squared = max(distance_squared, lower * lower)
                recorded.append(
                    {
                        "kind": "site-root" if kind else "site-site",
                        "left": left,
                        "right": "sink" if right >= count else right,
                        "length_squared": str(distance_squared),
                        "clipped_length_squared": str(clipped_squared),
                    }
                )

        expected = data.get("claimed_recorded_edges")
        actual = len(recorded)
        passed = expected is None or expected == actual
        certificate = {
            "status": "passed" if passed else "failed",
            "site_count": count,
            "root_count": len(roots),
            "scale_window": {"b": str(lower), "L": str(upper)},
            "recorded_edges": recorded,
            "recorded_edge_count": actual,
            "formal_arm_ledger": {
                "initial_A_b_L_factors": count,
                "inverse_A_ell_L_factors": actual,
                "identity": "product_over_lives A(u,v) = A(b,L)^k * product_over_recorded_edges A(ell,L)^(-1)",
            },
            "claimed_recorded_edges": expected,
            "boundary": (
                "This checks the finite Kruskal forest and its telescoping ledger. "
                "Arm probabilities, disjoint-buffer estimates, integration, and any "
                "critical or near-critical limit require their separate hypotheses."
            ),
        }
        print(json.dumps(certificate, indent=2, sort_keys=True))
        return 0 if passed else 1
    except (OSError, ValueError, TypeError, ZeroDivisionError, json.JSONDecodeError) as error:
        parser.error(str(error))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
