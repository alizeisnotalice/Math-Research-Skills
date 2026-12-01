#!/usr/bin/env python3
"""Exact finite certificates for the Mészáros random-matching BK law.

The program deliberately implements only the map in the paper:
    B(M) = V(M) symmetric-difference S,
where ``S`` is one named side of a finite simple bipartite graph.  It is an
exact enumerator, not a proof of BK for a different random-set model.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


class InputError(ValueError):
    """A JSON instance is outside the paper-backed finite scope."""


def fraction(value: Any, where: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise InputError(f"{where} must be an integer or rational string")
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise InputError(f"{where} is not a rational number: {value!r}") from exc
    if result <= 0:
        raise InputError(f"{where} must be strictly positive")
    return result


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def unique_strings(value: Any, where: str) -> list[str]:
    if not isinstance(value, list) or any(not isinstance(x, str) or not x for x in value):
        raise InputError(f"{where} must be a list of nonempty strings")
    if len(value) != len(set(value)):
        raise InputError(f"{where} has duplicate vertices")
    return value


def parse_event(value: Any, name: str, allowed: set[str]) -> list[frozenset[str]]:
    if not isinstance(value, dict) or set(value) - {"minimal_witnesses"}:
        raise InputError(f"{name} must contain only minimal_witnesses")
    raw = value.get("minimal_witnesses")
    if not isinstance(raw, list):
        raise InputError(f"{name}.minimal_witnesses must be a list")
    witnesses: list[frozenset[str]] = []
    for index, witness in enumerate(raw):
        vertices = unique_strings(witness, f"{name}.minimal_witnesses[{index}]")
        vertex_set = frozenset(vertices)
        if not vertex_set <= allowed:
            raise InputError(f"{name}.minimal_witnesses[{index}] uses a conditioned or unknown vertex")
        witnesses.append(vertex_set)
    if len(witnesses) != len(set(witnesses)):
        raise InputError(f"{name}.minimal_witnesses contains a duplicate witness")
    for first, second in itertools.permutations(witnesses, 2):
        if first < second:
            raise InputError(f"{name}.minimal_witnesses is not minimal: {sorted(first)} is contained in {sorted(second)}")
    return witnesses


def occurs(vertices: frozenset[str], witnesses: list[frozenset[str]]) -> bool:
    return any(witness <= vertices for witness in witnesses)


def disjoint_occurs(vertices: frozenset[str], a: list[frozenset[str]], c: list[frozenset[str]]) -> bool:
    # For increasing events, their minimal positive witnesses are exactly the
    # finite version of the BK disjoint-occurrence definition (paper p.151).
    return any(left <= vertices and right <= vertices and not (left & right) for left in a for right in c)


def parse_instance(raw: Any) -> tuple[dict[str, Any], list[frozenset[str]], list[frozenset[str]]]:
    if not isinstance(raw, dict):
        raise InputError("the JSON root must be an object")
    allowed_keys = {
        "left_vertices", "right_vertices", "edges", "mode", "distinguished_part",
        "condition", "event_a", "event_c", "expected",
    }
    unknown = set(raw) - allowed_keys
    if unknown:
        raise InputError(f"unknown top-level field(s): {', '.join(sorted(unknown))}")
    left = unique_strings(raw.get("left_vertices"), "left_vertices")
    right = unique_strings(raw.get("right_vertices"), "right_vertices")
    if set(left) & set(right):
        raise InputError("left_vertices and right_vertices must be disjoint")
    vertices = set(left) | set(right)
    distinguished = raw.get("distinguished_part", "left")
    if distinguished not in {"left", "right"}:
        raise InputError("distinguished_part must be left or right")
    side = set(left if distinguished == "left" else right)
    mode = raw.get("mode", "all-matchings")
    if mode not in {"all-matchings", "maximum-cardinality"}:
        raise InputError("mode must be all-matchings or maximum-cardinality")
    edges_raw = raw.get("edges")
    if not isinstance(edges_raw, list) or not edges_raw:
        raise InputError("edges must be a nonempty list")
    edges: list[dict[str, Any]] = []
    ids: set[str] = set()
    pairs: set[tuple[str, str]] = set()
    for index, edge in enumerate(edges_raw):
        if not isinstance(edge, dict) or set(edge) - {"id", "left", "right", "weight"}:
            raise InputError(f"edges[{index}] must contain only id, left, right, weight")
        edge_id, u, v = edge.get("id"), edge.get("left"), edge.get("right")
        if not all(isinstance(x, str) and x for x in (edge_id, u, v)):
            raise InputError(f"edges[{index}] needs nonempty string id, left, right")
        if edge_id in ids or (u, v) in pairs:
            raise InputError("edge ids and left/right endpoint pairs must be unique (simple graph)")
        if u not in left or v not in right:
            raise InputError(f"edges[{index}] is not a left-to-right bipartite edge")
        ids.add(edge_id)
        pairs.add((u, v))
        edges.append({"id": edge_id, "left": u, "right": v, "weight": fraction(edge.get("weight"), f"edges[{index}].weight")})
    condition = raw.get("condition", {})
    if not isinstance(condition, dict) or set(condition) - {"present_vertices", "absent_vertices"}:
        raise InputError("condition may contain only present_vertices and absent_vertices")
    present = set(unique_strings(condition.get("present_vertices", []), "condition.present_vertices"))
    absent = set(unique_strings(condition.get("absent_vertices", []), "condition.absent_vertices"))
    if not (present | absent) <= vertices or present & absent:
        raise InputError("condition vertices must be disjoint named graph vertices")
    if mode == "maximum-cardinality":
        # Theorem 1.6 is precisely the *uniform* maximum-size law.  It does
        # not assert weighted maximum-matchings or a conditioned version.
        if present or absent:
            raise InputError("maximum-cardinality is Theorem 1.6 only: conditioning is not implemented")
        if len({edge["weight"] for edge in edges}) != 1:
            raise InputError("maximum-cardinality is Theorem 1.6 only: all edge weights must be equal")
    free_vertices = vertices - present - absent
    a = parse_event(raw.get("event_a"), "event_a", free_vertices)
    c = parse_event(raw.get("event_c"), "event_c", free_vertices)
    return {
        "left": left, "right": right, "vertices": vertices, "side": side,
        "distinguished": distinguished, "edges": edges, "mode": mode,
        "present": present, "absent": absent, "free": free_vertices,
    }, a, c


def certify(raw: Any) -> dict[str, Any]:
    data, event_a, event_c = parse_instance(raw)
    edges = data["edges"]
    candidates: list[tuple[list[dict[str, Any]], Fraction, frozenset[str], frozenset[str]]] = []
    by_left = {vertex: [] for vertex in data["left"]}
    for edge in edges:
        by_left[edge["left"]].append(edge)

    # Branch once per left vertex: leave it unmatched, or match it to one
    # currently unused right neighbour.  This visits exactly the valid
    # matchings (rather than all 2^|E| edge subsets), in stable input order.
    def visit(position: int, used_right: set[str], matching: list[dict[str, Any]], mass: Fraction) -> None:
        if position == len(data["left"]):
            covered = set(used_right) | {edge["left"] for edge in matching}
            b_full = frozenset(covered ^ data["side"])
            if data["present"] <= b_full and not (data["absent"] & b_full):
                candidates.append((matching.copy(), mass, b_full, frozenset(b_full - data["present"] - data["absent"])))
            return
        left_vertex = data["left"][position]
        visit(position + 1, used_right, matching, mass)
        for edge in by_left[left_vertex]:
            if edge["right"] not in used_right:
                used_right.add(edge["right"])
                matching.append(edge)
                visit(position + 1, used_right, matching, mass * edge["weight"])
                matching.pop()
                used_right.remove(edge["right"])

    visit(0, set(), [], Fraction(1))
    if not candidates:
        raise InputError("conditioning event has zero mass")
    max_size = max(len(matching) for matching, _, _, _ in candidates)
    if data["mode"] == "maximum-cardinality":
        candidates = [item for item in candidates if len(item[0]) == max_size]
    total = sum((mass for _, mass, _, _ in candidates), Fraction())
    if total == 0:
        raise InputError("selected matching law has zero normalization mass")
    mass_a = sum((mass for _, mass, _, b in candidates if occurs(b, event_a)), Fraction())
    mass_c = sum((mass for _, mass, _, b in candidates if occurs(b, event_c)), Fraction())
    mass_square = sum((mass for _, mass, _, b in candidates if disjoint_occurs(b, event_a, event_c)), Fraction())
    p_a, p_c, p_square = mass_a / total, mass_c / total, mass_square / total
    product = p_a * p_c
    outcomes = []
    for matching, mass, b_full, b in candidates:
        outcomes.append({
            "matching_edge_ids": [edge["id"] for edge in matching],
            "B_full": sorted(b_full), "B_restricted": sorted(b),
            "unnormalized_mass": fraction_text(mass),
            "A": occurs(b, event_a), "C": occurs(b, event_c),
            "A_disjoint_C": disjoint_occurs(b, event_a, event_c),
        })
    scope = [
        "Exact finite enumeration of the paper's B(M)=V(M) symmetric-difference S map.",
        "all-matchings: positive rational product edge weights; optional condition is on B(M) vertex coordinates and events are on the remaining coordinates (Theorems 1.3–1.4).",
        "maximum-cardinality: uniform, unconditioned maximum-size matching only (Theorem 1.6); nonuniform weighted maximum matching is rejected.",
        "This certificate neither proves BK for arbitrary DPP/UST laws nor transfers the theorem to a different random-set map.",
    ]
    return {
        "status": "ok", "mode": data["mode"], "distinguished_part": data["distinguished"],
        "condition": {"present_vertices": sorted(data["present"]), "absent_vertices": sorted(data["absent"])},
        "scope": scope, "matching_count": len(candidates), "maximum_cardinality": max_size,
        "normalization_mass": fraction_text(total),
        "probabilities": {
            "A": fraction_text(p_a), "C": fraction_text(p_c),
            "A_disjoint_C": fraction_text(p_square), "A_times_C": fraction_text(product),
            "slack": fraction_text(product - p_square),
        },
        "inequality_holds": p_square <= product,
        "outcomes": outcomes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Exact finite BK certificate for Mészáros bipartite matching law")
    parser.add_argument("input", type=Path, help="JSON instance")
    parser.add_argument("--output", type=Path, help="write JSON certificate here (default: stdout)")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        result = certify(raw)
    except (OSError, json.JSONDecodeError, InputError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
