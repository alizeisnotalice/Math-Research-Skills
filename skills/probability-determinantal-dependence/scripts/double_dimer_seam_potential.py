#!/usr/bin/env python3
"""Exact finite double-dimer seam-potential audit (OpenAI, 2026, §3.2).

This is deliberately a finite enumerator, not a simulation or a scaling-limit
claim.  On a rectangular bipartite grid it enumerates ordered pairs of perfect
matchings.  For every alternating cycle it checks the two elementary geometric
inputs used in Lemma 3.3: the algebraic intersection with a seam interval is
in {-1,0,1}, and the alternating seam-rank potential obeys equation (25).
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable

Point = tuple[int, int]
Edge = tuple[Point, Point]


def edge(a: Point, b: Point) -> Edge:
    return (a, b) if a < b else (b, a)


def parse_fraction(value: str) -> Fraction:
    try:
        return Fraction(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"not a rational number: {value}") from exc


def grid_edges(width: int, height: int) -> dict[Point, tuple[Point, ...]]:
    adjacency: dict[Point, list[Point]] = {}
    for x in range(width):
        for y in range(height):
            p = (x, y)
            adjacency[p] = [
                q
                for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
                if 0 <= q[0] < width and 0 <= q[1] < height
            ]
    return {p: tuple(qs) for p, qs in adjacency.items()}


def matchings(width: int, height: int) -> list[frozenset[Edge]]:
    """Enumerate every perfect matching by recursively taking least free vertex."""
    adjacency = grid_edges(width, height)
    vertices = frozenset(adjacency)
    out: list[frozenset[Edge]] = []

    def visit(free: frozenset[Point], chosen: tuple[Edge, ...]) -> None:
        if not free:
            out.append(frozenset(chosen))
            return
        p = min(free)
        for q in adjacency[p]:
            if q in free:
                visit(free - {p, q}, chosen + (edge(p, q),))

    visit(vertices, ())
    return out


def cycles(first: frozenset[Edge], second: frozenset[Edge]) -> list[list[Point]]:
    """Return directed alternating cycles, starting with a first-matching edge."""
    difference = first ^ second
    by_vertex: dict[Point, list[Edge]] = defaultdict(list)
    for e in difference:
        by_vertex[e[0]].append(e)
        by_vertex[e[1]].append(e)
    if any(len(es) != 2 for es in by_vertex.values()):
        raise AssertionError("symmetric difference of two perfect matchings is 2-regular")

    unused = set(difference)
    result: list[list[Point]] = []
    while unused:
        start_edge = min(unused)
        start = start_edge[0]
        # At a vertex incident to a first edge, take that edge first.  Reversing
        # the cycle merely reverses the algebraic-intersection convention.
        candidates = [e for e in by_vertex[start] if e in first]
        if len(candidates) != 1:
            raise AssertionError("each alternating-cycle vertex has one edge of each matching")
        current = start
        current_edge = candidates[0]
        want_first = True
        trace = [start]
        while True:
            if current_edge not in unused:
                raise AssertionError("premature repeated alternating edge")
            unused.remove(current_edge)
            nxt = current_edge[1] if current_edge[0] == current else current_edge[0]
            trace.append(nxt)
            if nxt == start:
                break
            want_first = not want_first
            next_edges = [e for e in by_vertex[nxt] if e != current_edge]
            if len(next_edges) != 1 or ((next_edges[0] in first) != want_first):
                raise AssertionError("alternating cycle did not alternate matching labels")
            current, current_edge = nxt, next_edges[0]
        result.append(trace)
    return result


def strict_inside(point: tuple[Fraction, Fraction], polygon: list[Point]) -> bool:
    """Exact ray-crossing test; audit points are required to miss all lattice edges."""
    x, y = point
    crossings = 0
    for (x1, y1), (x2, y2) in zip(polygon, polygon[1:]):
        if (y1 > y) == (y2 > y):
            continue
        hit_x = Fraction(x1) + (y - y1) * Fraction(x2 - x1, y2 - y1)
        if hit_x == x:
            raise ValueError("audit point lies on a cycle; move the seam or endpoint")
        if hit_x > x:
            crossings += 1
    return bool(crossings % 2)


def crossings(trace: list[Point], seam_x: Fraction) -> list[tuple[Fraction, int]]:
    """(height, oriented sign) for crossings of the vertical seam."""
    result: list[tuple[Fraction, int]] = []
    for (x1, y1), (x2, y2) in zip(trace, trace[1:]):
        if y1 != y2 or not (min(x1, x2) < seam_x < max(x1, x2)):
            continue
        result.append((Fraction(y1), 1 if x2 > x1 else -1))
    return result


@dataclass(frozen=True)
class Audit:
    matching_count: int
    pairs: int
    loops: int
    nonempty_pairs: int
    max_abs_iota: int
    rank_checks: int


def audit(width: int, height: int, seam_x: Fraction, lower: Fraction, upper: Fraction) -> Audit:
    if width < 2 or height < 2 or (width * height) % 2:
        raise ValueError("width and height must give an even, nontrivial vertex grid")
    if seam_x.denominator == 1 or not 0 < seam_x < width - 1:
        raise ValueError("seam-x must be a nonintegral interior coordinate")
    if not 0 < lower < upper < height - 1:
        raise ValueError("a and b must be strictly inside the transverse sides, with a < b")

    all_matchings = matchings(width, height)
    total_pairs = len(all_matchings) ** 2
    total_loops = nonempty = max_abs_iota = rank_checks = 0
    A, B = (seam_x, lower), (seam_x, upper)

    for first in all_matchings:
        for second in all_matchings:
            loop_list = cycles(first, second)
            if loop_list:
                nonempty += 1
            total_loops += len(loop_list)
            crossed = [crossings(loop, seam_x) for loop in loop_list]
            for loop_crossings in crossed:
                iota = sum(sign for y, sign in loop_crossings if lower < y < upper)
                max_abs_iota = max(max_abs_iota, abs(iota))
                if iota not in (-1, 0, 1):
                    raise AssertionError(f"violates source equation (16): iota={iota}")

            # Formula (25) uses rank signs, not path orientation.  The rectangle
            # starts below all seam hits, hence its initial region is exterior.
            ranked = sorted(
                (y, loop_index)
                for loop_index, loop_crossings in enumerate(crossed)
                for y, _ in loop_crossings
            )
            if len({y for y, _ in ranked}) != len(ranked):
                raise AssertionError("seam crossings must have distinct lattice heights")
            rank_sum = [0] * len(loop_list)
            for rank, (y, loop_index) in enumerate(ranked, start=1):
                if lower < y < upper:
                    rank_sum[loop_index] += -1 if rank % 2 else 1
            for i, loop in enumerate(loop_list):
                depth = sum(
                    strict_inside((Fraction(loop[0][0]), Fraction(loop[0][1])), other)
                    for j, other in enumerate(loop_list)
                    if i != j
                )
                endpoint_delta = int(strict_inside(B, loop)) - int(strict_inside(A, loop))
                expected = -((-1) ** depth) * endpoint_delta
                if rank_sum[i] != expected:
                    raise AssertionError(
                        "violates source equation (25): "
                        f"rank sum {rank_sum[i]} != {expected} (depth={depth})"
                    )
                rank_checks += 1
    return Audit(len(all_matchings), total_pairs, total_loops, nonempty, max_abs_iota, rank_checks)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, required=True, help="number of grid vertices in x")
    parser.add_argument("--height", type=int, required=True, help="number of grid vertices in y")
    parser.add_argument("--seam-x", type=parse_fraction, required=True)
    parser.add_argument("--a", type=parse_fraction, required=True, help="lower seam-interval endpoint")
    parser.add_argument("--b", type=parse_fraction, required=True, help="upper seam-interval endpoint")
    args = parser.parse_args(argv)
    try:
        result = audit(args.width, args.height, args.seam_x, args.a, args.b)
    except (AssertionError, ValueError) as exc:
        print(f"REJECT: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({
        "status": "PASS",
        "matching_count": result.matching_count,
        "ordered_matching_pairs": result.pairs,
        "alternating_cycles": result.loops,
        "pairs_with_cycle": result.nonempty_pairs,
        "max_abs_interval_iota": result.max_abs_iota,
        "equation_25_checks": result.rank_checks,
        "scope": "finite ordered uniform dimer pairs on this rectangular grid only",
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
