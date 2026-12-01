#!/usr/bin/env python3
"""Certify the finite graph-local piercing input in the ball endpoint bound."""

from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from enclose_atomic_ball_level_ratio import nth_root_upper


Q = Fraction


class CertificateError(ValueError):
    """Raised when a rational finite graph certificate is invalid."""


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise CertificateError(f"{name} must be an exact rational")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise CertificateError(f"{name} is not an exact rational") from error


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise CertificateError(f"{name} must have exactly {dimension} coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def distance_squared(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a - b) ** 2 for a, b in zip(left, right, strict=True))


def graph_balls(adjacency: list[set[int]], source: int, radius: int) -> set[int]:
    seen = {source}
    frontier = deque([(source, 0)])
    while frontier:
        node, distance = frontier.popleft()
        if distance == radius:
            continue
        for neighbour in adjacency[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                frontier.append((neighbour, distance + 1))
    return seen


def certify(payload: dict[str, Any]) -> dict[str, Any]:
    required = {"dimension", "L", "balls", "local_piercings"}
    optional = {"root_bits"}
    if not isinstance(payload, dict) or not required <= payload.keys() <= required | optional:
        raise CertificateError("expected dimension, L, balls, local_piercings, and optional root_bits")
    dimension, scale = payload["dimension"], payload["L"]
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 3:
        raise CertificateError("dimension must be an integer at least 3")
    if isinstance(scale, bool) or not isinstance(scale, int) or scale < 1:
        raise CertificateError("L must be a positive integer")
    bits = payload.get("root_bits", 32)
    if isinstance(bits, bool) or not isinstance(bits, int) or bits < 4:
        raise CertificateError("root_bits must be an integer at least 4")

    raw_balls = payload["balls"]
    if not isinstance(raw_balls, list) or not raw_balls:
        raise CertificateError("balls must be a nonempty list")
    balls: list[dict[str, Any]] = []
    names: set[str] = set()
    for index, raw in enumerate(raw_balls):
        if not isinstance(raw, dict) or set(raw) != {"name", "center", "radius"}:
            raise CertificateError(f"balls[{index}] must have name, center, and radius")
        name = raw["name"]
        if not isinstance(name, str) or not name or name in names:
            raise CertificateError("ball names must be distinct nonempty strings")
        names.add(name)
        radius = rational(raw["radius"], f"balls[{index}].radius")
        if radius <= 0:
            raise CertificateError(f"balls[{index}].radius must be positive")
        balls.append({"name": name, "center": vector(raw["center"], dimension, f"balls[{index}].center"), "radius": radius})
    by_name = {ball["name"]: index for index, ball in enumerate(balls)}

    adjacency = [set() for _ in balls]
    tangent_pairs: list[list[str]] = []
    for right in range(len(balls)):
        for left in range(right):
            radius_sum = balls[left]["radius"] + balls[right]["radius"]
            squared = distance_squared(balls[left]["center"], balls[right]["center"])
            if squared < radius_sum**2:
                adjacency[left].add(right)
                adjacency[right].add(left)
            elif squared == radius_sum**2:
                tangent_pairs.append([balls[left]["name"], balls[right]["name"]])

    balls_by_root = [graph_balls(adjacency, index, 2 * scale) for index in range(len(balls))]
    raw_piercings = payload["local_piercings"]
    if not isinstance(raw_piercings, list) or len(raw_piercings) != len(balls):
        raise CertificateError("local_piercings must give exactly one configuration for every named ball")
    seen: set[int] = set()
    records: list[dict[str, Any]] = []
    maximum_mass = Q(0)
    for item in raw_piercings:
        if not isinstance(item, dict) or set(item) != {"root", "atoms"}:
            raise CertificateError("each local piercing needs root and atoms")
        if not isinstance(item["root"], str) or item["root"] not in by_name:
            raise CertificateError("local piercing has an unknown root")
        root = by_name[item["root"]]
        if root in seen:
            raise CertificateError("local piercing roots must be distinct")
        seen.add(root)
        atoms = item["atoms"]
        if not isinstance(atoms, list) or not atoms:
            raise CertificateError("each local piercing needs positive atoms")
        parsed: list[tuple[tuple[Q, ...], Q]] = []
        for atom_index, atom in enumerate(atoms):
            if not isinstance(atom, dict) or set(atom) != {"point", "mass"}:
                raise CertificateError("each atom needs point and mass")
            mass = rational(atom["mass"], f"atom {atom_index}.mass")
            if mass <= 0:
                raise CertificateError("piercing atom masses must be positive")
            parsed.append((vector(atom["point"], dimension, f"atom {atom_index}.point"), mass))
        targets = balls_by_root[root]
        for target in targets:
            captured = sum((mass for point, mass in parsed
                            if distance_squared(point, balls[target]["center"]) < balls[target]["radius"]**2), Q(0))
            if captured < 1:
                raise CertificateError(f"root {balls[root]['name']!r} fails to give unit mass to {balls[target]['name']!r}")
        total = sum((mass for _, mass in parsed), Q(0))
        maximum_mass = max(maximum_mass, total)
        records.append({"root": balls[root]["name"], "graph_ball_size": len(targets),
                        "certified_piercing_mass": text(total)})
    if len(seen) != len(balls):
        raise CertificateError("a local piercing is missing")

    local_sizes = []
    for index in range(len(balls)):
        denominator = len(graph_balls(adjacency, index, scale - 1))
        numerator = len(balls_by_root[index])
        local_sizes.append(Q(numerator, denominator))
    D = max(local_sizes)
    H = maximum_mass
    first = nth_root_upper(H**2, dimension - 2, bits)
    second = nth_root_upper(D**2, scale, bits)
    product = first * second
    return {
        "status": "certified-graph-local-piercing-bound",
        "scope": "finite source-ball list with supplied local open-ball piercing measures",
        "dimension": dimension,
        "L": scale,
        "open_source_edges": sum(map(len, adjacency)) // 2,
        "open_tangent_pairs": tangent_pairs,
        "D": text(D),
        "H_certified": text(H),
        "local_piercings": records,
        "additive_bound_factor_upper": text(product),
        "optimized_list_upper": text(1 + product),
        "root_bits": bits,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certify(json.loads(args.input.read_text())), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
