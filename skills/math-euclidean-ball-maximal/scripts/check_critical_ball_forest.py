#!/usr/bin/env python3
"""Certify a finite rational critical-ball forest without floating point.

The certificate is a structural check for the nested/disjoint critical-ball
model.  It reports the exact first and second overlap moments normalized by
the volume of the unit Euclidean ball.  It does not estimate a maximal
operator on arbitrary measures.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


class CertificateError(ValueError):
    """An input is malformed or does not describe the certified model."""


def fraction(value: Any, where: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise CertificateError(f"{where} must be an integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{where} is not a rational number") from exc


def text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def vector(value: Any, dimension: int, where: str) -> tuple[Fraction, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise CertificateError(f"{where} must have exactly {dimension} rational coordinates")
    return tuple(fraction(entry, f"{where}[{index}]") for index, entry in enumerate(value))


def squared_distance(left: tuple[Fraction, ...], right: tuple[Fraction, ...]) -> Fraction:
    return sum((a - b) ** 2 for a, b in zip(left, right))


def strictly_contains(outer: dict[str, Any], inner: dict[str, Any]) -> bool:
    gap = outer["radius"] - inner["radius"]
    return gap > 0 and squared_distance(outer["center"], inner["center"]) < gap * gap


def open_disjoint(left: dict[str, Any], right: dict[str, Any]) -> bool:
    separation = left["radius"] + right["radius"]
    return squared_distance(left["center"], right["center"]) >= separation * separation


def ancestor_chain(node: int, parents: list[int | None]) -> list[int]:
    result: list[int] = []
    parent = parents[node]
    while parent is not None:
        result.append(parent)
        parent = parents[parent]
    return result


def certify(payload: dict[str, Any]) -> dict[str, Any]:
    dimension = payload.get("dimension")
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise CertificateError("dimension must be a positive integer")
    alpha = fraction(payload.get("alpha"), "alpha")
    separation_factor = fraction(payload.get("H"), "H")
    if alpha <= 0:
        raise CertificateError("alpha must be strictly positive")
    if separation_factor < 2:
        raise CertificateError("H must be at least 2")
    raw_balls = payload.get("balls")
    if not isinstance(raw_balls, list) or not raw_balls:
        raise CertificateError("balls must be a nonempty list")

    balls: list[dict[str, Any]] = []
    names: set[str] = set()
    centers: set[tuple[Fraction, ...]] = set()
    for index, raw in enumerate(raw_balls):
        if not isinstance(raw, dict):
            raise CertificateError(f"balls[{index}] must be an object")
        name = raw.get("name", f"ball-{index}")
        if not isinstance(name, str) or not name or name in names:
            raise CertificateError("every ball needs a distinct nonempty name")
        names.add(name)
        radius = fraction(raw.get("radius"), f"balls[{index}].radius")
        mass = fraction(raw.get("mass"), f"balls[{index}].mass")
        if radius <= 0 or mass <= 0:
            raise CertificateError(f"balls[{index}] needs positive radius and mass")
        center = vector(raw.get("center"), dimension, f"balls[{index}].center")
        if center in centers:
            raise CertificateError("critical atoms must have distinct centers; combine coincident masses first")
        centers.add(center)
        radius_power = radius**dimension
        expected_mass = alpha * radius_power
        if mass != expected_mass:
            raise CertificateError(
                f"ball {name!r} has mass {text(mass)}, expected alpha*r^dimension {text(expected_mass)}"
            )
        balls.append(
            {
                "name": name,
                "center": center,
                "radius": radius,
                "power": radius_power,
                "mass": mass,
            }
        )

    containers: list[list[int]] = [[] for _ in balls]
    tangent_pairs: list[list[str]] = []
    for right in range(len(balls)):
        for left in range(right):
            left_contains_right = strictly_contains(balls[left], balls[right])
            right_contains_left = strictly_contains(balls[right], balls[left])
            if left_contains_right:
                containers[right].append(left)
            elif right_contains_left:
                containers[left].append(right)
            elif not open_disjoint(balls[left], balls[right]):
                raise CertificateError(
                    f"balls {balls[left]['name']!r} and {balls[right]['name']!r} overlap without strict containment"
                )
            else:
                distance_squared = squared_distance(balls[left]["center"], balls[right]["center"])
                sum_squared = (balls[left]["radius"] + balls[right]["radius"]) ** 2
                if distance_squared == sum_squared:
                    tangent_pairs.append([balls[left]["name"], balls[right]["name"]])

    parents: list[int | None] = []
    for child, candidates in enumerate(containers):
        if not candidates:
            parents.append(None)
            continue
        parent = min(candidates, key=lambda candidate: balls[candidate]["radius"])
        if balls[child]["radius"] * separation_factor >= balls[parent]["radius"]:
            raise CertificateError(
                f"child {balls[child]['name']!r} does not satisfy radius < parent_radius/H for H={text(separation_factor)}"
            )
        parents.append(parent)
    children: list[list[int]] = [[] for _ in balls]
    for child, parent in enumerate(parents):
        if parent is not None:
            children[parent].append(child)

    direct_fraction: list[Fraction] = []
    dense: list[bool] = []
    for node, successors in enumerate(children):
        child_power = sum((balls[child]["power"] for child in successors), Fraction(0))
        ratio = child_power / balls[node]["power"]
        direct_fraction.append(ratio)
        dense.append(ratio > Fraction(1, 2))

    depths = [len(ancestor_chain(node, parents)) for node in range(len(balls))]
    first_moment = sum((ball["power"] for ball in balls), Fraction(0))
    second_moment = sum(
        (ball["power"] * (1 + 2 * depths[index]) for index, ball in enumerate(balls)), Fraction(0)
    )

    sparse_nodes = [index for index, is_dense in enumerate(dense) if not is_dense]
    sparse_set = set(sparse_nodes)
    sparse_parent: dict[int, int | None] = {}
    for node in sparse_nodes:
        sparse_parent[node] = next((ancestor for ancestor in ancestor_chain(node, parents) if ancestor in sparse_set), None)
    sparse_children: dict[int, list[int]] = {node: [] for node in sparse_nodes}
    for node, parent in sparse_parent.items():
        if parent is not None:
            sparse_children[parent].append(node)
    sparse_power = sum((balls[node]["power"] for node in sparse_nodes), Fraction(0))
    sparse_depth = {
        node: sum(ancestor in sparse_set for ancestor in ancestor_chain(node, parents)) for node in sparse_nodes
    }
    sparse_second = sum(
        (balls[node]["power"] * (1 + 2 * sparse_depth[node]) for node in sparse_nodes), Fraction(0)
    )
    sparse_records: list[dict[str, Any]] = []
    for node in sparse_nodes:
        successor_power = sum((balls[child]["power"] for child in sparse_children[node]), Fraction(0))
        if successor_power > balls[node]["power"] / 2:
            raise CertificateError(f"sparse induced children exceed half the volume of {balls[node]['name']!r}")
        sparse_records.append(
            {
                "name": balls[node]["name"],
                "nearest_sparse_children": [balls[child]["name"] for child in sparse_children[node]],
                "nearest_sparse_child_volume_fraction": text(successor_power / balls[node]["power"]),
            }
        )
    if sparse_second > 3 * sparse_power:
        raise CertificateError("sparse induced forest violates its exact second-moment bound")

    maximum_branching = max((len(successors) for successors in children), default=0)
    coarse_q = Fraction(maximum_branching, 1) / separation_factor**dimension
    q_bound_available = coarse_q < 1
    q_second_bound = (1 + coarse_q) * first_moment / (1 - coarse_q) if q_bound_available else None
    if q_second_bound is not None and second_moment > q_second_bound:
        raise CertificateError("the coarse branching/radius-gap second-moment bound fails")

    dense_chain_depth = max(
        (sum(dense[ancestor] for ancestor in [node, *ancestor_chain(node, parents)]) for node in range(len(balls))),
        default=0,
    )
    dense_nodes = [index for index, is_dense in enumerate(dense) if is_dense]
    dense_power = sum((balls[node]["power"] for node in dense_nodes), Fraction(0))
    dense_second = sum(
        (
            balls[node]["power"]
            * (1 + 2 * sum(dense[ancestor] for ancestor in ancestor_chain(node, parents)))
            for node in dense_nodes
        ),
        Fraction(0),
    )
    dense_chain_bound = Fraction(dense_chain_depth) * dense_power
    if dense_second > dense_chain_bound:
        raise CertificateError("dense-chain second-moment bound fails")

    records = []
    for index, ball in enumerate(balls):
        records.append(
            {
                "name": ball["name"],
                "parent": None if parents[index] is None else balls[parents[index]]["name"],
                "radius": text(ball["radius"]),
                "normalized_volume": text(ball["power"]),
                "mass": text(ball["mass"]),
                "direct_child_volume_fraction": text(direct_fraction[index]),
                "dense": dense[index],
                "ancestor_count": depths[index],
            }
        )
    return {
        "status": "certified-finite-critical-ball-forest",
        "dimension": dimension,
        "alpha": text(alpha),
        "H": text(separation_factor),
        "open_tangent_pairs": tangent_pairs,
        "balls": records,
        "normalized_first_overlap_moment": text(first_moment),
        "normalized_second_overlap_moment": text(second_moment),
        "dense_node_count": len(dense_nodes),
        "maximum_dense_chain_depth": dense_chain_depth,
        "normalized_dense_second_moment": text(dense_second),
        "dense_chain_second_moment_bound": text(dense_chain_bound),
        "sparse_nodes": sparse_records,
        "normalized_sparse_first_overlap_moment": text(sparse_power),
        "normalized_sparse_second_overlap_moment": text(sparse_second),
        "sparse_second_moment_bound": text(3 * sparse_power),
        "maximum_direct_branching": maximum_branching,
        "coarse_q": text(coarse_q),
        "coarse_q_second_moment_bound_available": q_bound_available,
        "coarse_q_second_moment_bound": None if q_second_bound is None else text(q_second_bound),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        if not isinstance(payload, dict):
            raise CertificateError("the JSON root must be an object")
        print(json.dumps(certify(payload), indent=2, sort_keys=True))
        return 0
    except (OSError, json.JSONDecodeError, CertificateError) as exc:
        print(f"rejected: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
