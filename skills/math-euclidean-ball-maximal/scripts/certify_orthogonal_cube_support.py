#!/usr/bin/env python3
"""Certify finite weighted support on vertices of an orthogonal cube.

The input specifies a translated cube by rational edge vectors and gives a
positive mass at distinct labelled vertices.  It checks every labelled point
against its bit vector, checks the common edge length and orthogonality, and
then evaluates exact Hamming-ball mass accounts on *all* cube vertices.

This is a finite support and accounting certificate.  It does not evaluate a
maximal operator, estimate intersection volumes, or state an endpoint bound.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json
import math
import sys
from pathlib import Path
from typing import Any


Q = Fraction


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must contain exactly {dimension} coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a * b for a, b in zip(left, right, strict=True)), Q(0))


def add(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a + b for a, b in zip(left, right, strict=True))


def scale(value: Q, vector_value: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(value * coordinate for coordinate in vector_value)


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def render(value: Any) -> Any:
    if isinstance(value, Q):
        return text(value)
    if isinstance(value, tuple):
        return [render(entry) for entry in value]
    if isinstance(value, list):
        return [render(entry) for entry in value]
    if isinstance(value, dict):
        return {key: render(entry) for key, entry in value.items()}
    return value


def bit_tuple(value: Any, cube_dimension: int, name: str) -> tuple[int, ...]:
    if not isinstance(value, list) or len(value) != cube_dimension:
        raise ValueError(f"{name} must contain exactly {cube_dimension} bits")
    if any(type(bit) is not int or bit not in (0, 1) for bit in value):
        raise ValueError(f"{name} must contain only 0 and 1")
    return tuple(value)


def hamming(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    return sum(a != b for a, b in zip(left, right, strict=True))


def expected_vertex(origin: tuple[Q, ...], axes: list[tuple[Q, ...]], bits: tuple[int, ...]) -> tuple[Q, ...]:
    point = origin
    for bit, axis in zip(bits, axes, strict=True):
        if bit:
            point = add(point, axis)
    return point


def certify(data: dict[str, Any], *, support_only: bool = False) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    ambient = data.get("ambient_dimension")
    cube = data.get("cube_dimension")
    if type(ambient) is not int or ambient < 1:
        raise ValueError("ambient_dimension must be a positive integer")
    maximum = ambient if support_only else min(16, ambient)
    if type(cube) is not int or not 1 <= cube <= maximum:
        raise ValueError("cube_dimension exceeds the supported enumeration or ambient dimension")
    origin = vector(data.get("origin"), ambient, "origin")
    raw_axes = data.get("axes")
    if not isinstance(raw_axes, list) or len(raw_axes) != cube:
        raise ValueError("axes must contain exactly cube_dimension vectors")
    axes = [vector(axis, ambient, f"axes[{index}]") for index, axis in enumerate(raw_axes)]
    squared = [dot(axis, axis) for axis in axes]
    if any(value <= 0 for value in squared):
        raise ValueError("every cube edge vector must be nonzero")
    if len(set(squared)) != 1:
        raise ValueError("all orthogonal cube edges must have the same squared length")
    for first, second in itertools.combinations(range(cube), 2):
        if dot(axes[first], axes[second]) != 0:
            raise ValueError("cube edge vectors must be pairwise orthogonal")
    edge_squared = squared[0]

    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    masses: dict[tuple[int, ...], Q] = {}
    witnesses = []
    for index, atom in enumerate(raw_atoms):
        if not isinstance(atom, dict):
            raise ValueError(f"atoms[{index}] must be an object")
        bits = bit_tuple(atom.get("bits"), cube, f"atoms[{index}].bits")
        if bits in masses:
            raise ValueError("each labelled cube vertex occurs at most once")
        mass = rational(atom.get("mass"), f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError("atom masses must be positive")
        point = vector(atom.get("point"), ambient, f"atoms[{index}].point")
        expected = expected_vertex(origin, axes, bits)
        if point != expected:
            raise ValueError("atom point does not equal the labelled orthogonal-cube vertex")
        masses[bits] = mass
        witnesses.append({"bits": bits, "mass": mass, "point": point})

    total = sum(masses.values(), Q(0))
    cardinalities = [sum(math.comb(cube, j) for j in range(radius + 1)) for radius in range(cube + 1)]
    support_local = {
        vertex: [
            sum((mass for bits, mass in masses.items() if hamming(vertex, bits) <= radius), Q(0))
            for radius in range(cube + 1)
        ]
        for vertex in masses
    }
    all_vertices = None if support_only else list(itertools.product((0, 1), repeat=cube))
    accounts = []
    for radius in range(cube + 1):
        expected = cardinalities[radius] * total
        if all_vertices is None:
            charging_sum = expected
            evidence = "analytic-double-count"
        else:
            local = {
                vertex: sum((mass for bits, mass in masses.items() if hamming(vertex, bits) <= radius), Q(0))
                for vertex in all_vertices
            }
            charging_sum = sum(local.values(), Q(0))
            if charging_sum != expected:
                raise ArithmeticError("exact Hamming charging identity failed")
            evidence = "all-cube-anchors-enumerated"
        accounts.append({
            "hamming_radius": radius,
            "euclidean_radius_squared": radius * edge_squared,
            "hamming_ball_cardinality": cardinalities[radius],
            "all_anchor_local_mass_sum": charging_sum,
            "expected_cardinality_times_total_mass": expected,
            "identity_verified": True,
            "all_anchor_account_evidence": evidence,
            "support_anchor_local_masses": [
                {"bits": bits, "local_mass": support_local[bits][radius]} for bits in sorted(masses)
            ],
        })

    pairs = [
        (hamming(left, right), left, right)
        for left, right in itertools.combinations(sorted(masses), 2)
    ]
    pairwise_checks = []
    for distance, left_bits, right_bits in pairs:
        left_point = expected_vertex(origin, axes, left_bits)
        right_point = expected_vertex(origin, axes, right_bits)
        squared_distance = dot(
            tuple(a - b for a, b in zip(left_point, right_point, strict=True)),
            tuple(a - b for a, b in zip(left_point, right_point, strict=True)),
        )
        expected_squared_distance = distance * edge_squared
        if squared_distance != expected_squared_distance:
            raise ArithmeticError("Hamming distance and Euclidean squared distance disagree")
        pairwise_checks.append({
            "vertex_bits": [left_bits, right_bits],
            "hamming_distance": distance,
            "euclidean_distance_squared": squared_distance,
            "expected_hamming_times_edge_squared": expected_squared_distance,
            "distance_verified": True,
        })
    diameter, left, right = max(pairs, default=(0, next(iter(masses)), next(iter(masses))))
    result = {
        "status": "accepted",
        "claim_verified": True,
        "scope": "Finite, labelled positive atomic support on a supplied rational translated orthogonal cube. The local masses include zero-mass cube anchors for an exact double-counting identity.",
        "ambient_dimension": ambient,
        "cube_dimension": cube,
        "support_only": support_only,
        "origin": origin,
        "axes": axes,
        "edge_squared": edge_squared,
        "support_vertex_count": len(masses),
        "total_mass": total,
        "atom_witnesses": witnesses,
        "support_pair_distance_checks": pairwise_checks,
        "support_diameter": {
            "hamming_distance": diameter,
            "euclidean_distance_squared": diameter * edge_squared,
            "vertex_bits": [left, right],
        },
        "hamming_local_mass_accounts": accounts,
        "not_certified": "No Euclidean-ball intersection volume, maximal-function level set, weak-type constant, or asymptotic conclusion is included.",
    }
    return render(result), 0


def read_case(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read input JSON {path}: {error}") from error
    if not isinstance(data, dict):
        raise ValueError("input JSON must be an object")
    return data


def self_test() -> None:
    examples = Path(__file__).resolve().parents[1] / "examples"
    result, code = certify(read_case(examples / "orthogonal-cube-support-rotated.json"))
    assert code == 0 and result["support_diameter"]["hamming_distance"] == 2
    assert result["hamming_local_mass_accounts"][1]["identity_verified"]
    dimension = 24
    origin = [0] * dimension
    axes = [[1 if row == column else 0 for row in range(dimension)] for column in range(dimension)]
    bits = [1 if index in {0, 7, 23} else 0 for index in range(dimension)]
    high = {
        "ambient_dimension": dimension,
        "cube_dimension": dimension,
        "origin": origin,
        "axes": axes,
        "atoms": [
            {"bits": [0] * dimension, "mass": "2/3", "point": origin},
            {"bits": bits, "mass": "1/3", "point": bits},
        ],
    }
    high_result, high_code = certify(high, support_only=True)
    assert high_code == 0
    assert high_result["hamming_local_mass_accounts"][3]["all_anchor_account_evidence"] == "analytic-double-count"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--support-only", action="store_true", help="avoid enumerating all 2^q cube anchors")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input is not None:
                raise ValueError("--self-test takes no input")
            self_test()
            print(json.dumps({"self_test": "passed", "exact_hamming_accounts": True, "high_sparse_dimension": 24}))
            return 0
        if arguments.input is None:
            raise ValueError("--input is required unless --self-test is selected")
        result, code = certify(read_case(arguments.input), support_only=arguments.support_only)
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return code
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
