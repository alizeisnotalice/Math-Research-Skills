#!/usr/bin/env python3
"""Certify a finite random-cluster conditional completion with exact rationals.

The input fixes some already revealed edges and a finite requested open/closed
completion.  All remaining edges are treated as an arbitrary exterior.  The
script enumerates the finite FK law and computes the minimum of the requested
completion probability over every exterior configuration.  It also checks the
standard finite-energy product lower bound.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path


class DSU:
    def __init__(self, size: int) -> None:
        self.parent = list(range(size))

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x != y:
            self.parent[y] = x

    def count(self) -> int:
        return len({self.find(x) for x in range(len(self.parent))})


def frac(value: object, label: str) -> Fraction:
    if not isinstance(value, (str, int)):
        raise ValueError(f"{label} must be an integer or rational string")
    out = Fraction(value)
    if out <= 0:
        raise ValueError(f"{label} must be positive")
    return out


def bit_map(value: object, label: str, m: int) -> dict[int, bool]:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    out: dict[int, bool] = {}
    for key, state in value.items():
        try:
            edge = int(key)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{label} has a non-integer edge index") from exc
        if str(edge) != key or not 0 <= edge < m:
            raise ValueError(f"{label} has an invalid edge index")
        if state not in ("open", "closed"):
            raise ValueError(f"{label} values must be 'open' or 'closed'")
        out[edge] = state == "open"
    return out


def parse(data: object) -> tuple[int, Fraction, list[tuple[int, int, Fraction]], list[list[int]], dict[int, bool], dict[int, bool], Fraction | None]:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    n = data.get("vertices")
    if type(n) is not int or not 2 <= n <= 16:
        raise ValueError("vertices must be an integer from 2 through 16")
    q = frac(data.get("q"), "q")
    if q < 1:
        raise ValueError("q must be at least one for the FK finite-energy gate")
    raw_edges = data.get("edges")
    if not isinstance(raw_edges, list) or not raw_edges or len(raw_edges) > 20:
        raise ValueError("edges must be a nonempty list of at most 20 edges")
    edges: list[tuple[int, int, Fraction]] = []
    for item in raw_edges:
        if not isinstance(item, list) or len(item) != 3:
            raise ValueError("each edge must be [u, v, odds]")
        u, v = item[0], item[1]
        if type(u) is not int or type(v) is not int or not 0 <= u < n or not 0 <= v < n or u == v:
            raise ValueError("invalid edge endpoints")
        edges.append((u, v, frac(item[2], "edge odds")))
    raw_wiring = data.get("boundary_wiring", [])
    if not isinstance(raw_wiring, list):
        raise ValueError("boundary_wiring must be a list of nonempty vertex lists")
    wiring: list[list[int]] = []
    for group in raw_wiring:
        if not isinstance(group, list) or not group or len(set(group)) != len(group):
            raise ValueError("each boundary wiring group must be a nonempty distinct-vertex list")
        if not all(type(v) is int and 0 <= v < n for v in group):
            raise ValueError("boundary_wiring has an invalid vertex")
        wiring.append(group)
    revealed = bit_map(data.get("revealed", {}), "revealed", len(edges))
    completion = bit_map(data.get("completion"), "completion", len(edges))
    if not completion:
        raise ValueError("completion must prescribe at least one edge")
    if set(revealed) & set(completion):
        raise ValueError("revealed and completion edge sets must be disjoint")
    claimed = data.get("claimed_lower_bound")
    return n, q, edges, wiring, revealed, completion, None if claimed is None else frac(claimed, "claimed_lower_bound")


def weight(n: int, q: Fraction, edges: list[tuple[int, int, Fraction]], wiring: list[list[int]], state: dict[int, bool]) -> Fraction:
    dsu = DSU(n)
    for group in wiring:
        for vertex in group[1:]:
            dsu.join(group[0], vertex)
    product = Fraction(1)
    for index, (u, v, odds) in enumerate(edges):
        if state[index]:
            product *= odds
            dsu.join(u, v)
    return product * q ** dsu.count()


def lower_bound(q: Fraction, edges: list[tuple[int, int, Fraction]], completion: dict[int, bool]) -> Fraction:
    answer = Fraction(1)
    for index, is_open in completion.items():
        odds = edges[index][2]
        answer *= odds / (q + odds) if is_open else Fraction(1, 1 + odds)
    return answer


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        n, q, edges, wiring, revealed, completion, claimed = parse(json.loads(args.input.read_text(encoding="utf-8")))
        exterior = [i for i in range(len(edges)) if i not in revealed and i not in completion]
        probabilities: list[Fraction] = []
        for bits in itertools.product((False, True), repeat=len(exterior)):
            base = dict(revealed)
            base.update(zip(exterior, bits))
            total = success = Fraction(0)
            for fill_bits in itertools.product((False, True), repeat=len(completion)):
                state = dict(base)
                state.update(zip(completion, fill_bits))
                mass = weight(n, q, edges, wiring, state)
                total += mass
                if all(state[i] == value for i, value in completion.items()):
                    success += mass
            probabilities.append(success / total)
        actual = min(probabilities)
        universal = lower_bound(q, edges, completion)
        if actual < universal:
            raise AssertionError("enumeration contradicts the finite-energy lower bound")
        status = "passed" if claimed is None or actual >= claimed else "failed"
        certificate = {
            "status": status,
            "model": "finite random-cluster law with positive rational edge odds",
            "q": str(q),
            "boundary_wiring": wiring,
            "revealed_edges": {str(k): "open" if v else "closed" for k, v in revealed.items()},
            "completion": {str(k): "open" if v else "closed" for k, v in completion.items()},
            "exterior_configurations_checked": len(probabilities),
            "minimum_exact_completion_probability": str(actual),
            "finite_energy_product_lower_bound": str(universal),
            "claimed_lower_bound": None if claimed is None else str(claimed),
            "boundary": "Finite exact conditional law only. This neither supplies an RSW/collar screen nor proves a uniform-in-scale or scaling-limit conclusion."
        }
        print(json.dumps(certificate, indent=2, sort_keys=True))
        return 0 if status == "passed" else 1
    except (OSError, ValueError, ZeroDivisionError, json.JSONDecodeError, AssertionError) as exc:
        parser.error(str(exc))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
