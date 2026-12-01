#!/usr/bin/env python3
"""Certify the R231 orthogonal-rectangular-box support gate exactly.

The R231 theorem applies to every positive finite measure supported on an
arbitrary subset of the vertices of an n-dimensional orthogonal rectangular
box.  Edge lengths need not agree.  This script checks the finite geometric
premise and the rational numerical gates used in the source proof.  It does
not evaluate a maximal-function level set or make the implicit exponential
constants effective.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from math import factorial
from pathlib import Path
import sys
from typing import Any


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must contain exactly {dimension} rational coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a * b for a, b in zip(left, right, strict=True)), Q())


def add(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a + b for a, b in zip(left, right, strict=True))


def subtract(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def display(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, tuple):
        return [display(item) for item in value]
    if isinstance(value, list):
        return [display(item) for item in value]
    if isinstance(value, dict):
        return {key: display(item) for key, item in value.items()}
    return value


def bits(value: Any, dimension: int, name: str) -> tuple[int, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must contain exactly {dimension} bits")
    if any(type(bit) is not int or bit not in (0, 1) for bit in value):
        raise ValueError(f"{name} must contain only 0 and 1")
    return tuple(value)


def expected_vertex(origin: tuple[Q, ...], edges: list[tuple[Q, ...]], label: tuple[int, ...]) -> tuple[Q, ...]:
    point = origin
    for bit, edge in zip(label, edges, strict=True):
        if bit:
            point = add(point, edge)
    return point


def integral_upper(t: Q) -> Q:
    """The source's rational majorant for its one-dimensional Gaussian term."""
    a = t / 2
    coefficients = [(-a * a / 2) ** index / factorial(index) for index in range(21)]
    density = sum(coefficients, Q())
    integral = a * sum((value / (2 * index + 1) for index, value in enumerate(coefficients)), Q())
    return Q(399, 1000) * (2 * t * density + t * t * integral) - t * t / 2


def source_numeric_gates() -> dict[str, Any]:
    grid_bound = max(integral_upper(Q(index, 100)) for index in range(601))
    b, rho = Q(42, 100), Q(9999, 10000)
    projection_root_upper = Q(649, 1000)
    contraction_upper = ((2 * projection_root_upper) ** 2 - 1) / rho**2
    gates = {
        "grid_points": 601,
        "gaussian_one_dimensional_upper": grid_bound,
        "gaussian_target_upper": Q(406, 1000),
        "good_sum_lower": Q(995, 1000) * b * (1 - Q(1, 100) ** 2),
        "good_sum_target_lower": Q(415, 1000),
        "projection_square_threshold": b,
        "radial_cutoff": rho,
        "projection_root_upper": projection_root_upper,
        "repetition_ratio_upper": contraction_upper,
        "three_row_ratio_upper": Q(49, 100),
    }
    if not (
        grid_bound < gates["gaussian_target_upper"]
        and gates["good_sum_lower"] > gates["good_sum_target_lower"]
        and projection_root_upper**2 > b
        and projection_root_upper**2 > 1 - rho**2 * (1 - b)
        and contraction_upper < Q(69, 100)
        and Q(69, 100) ** 2 < Q(49, 100)
    ):
        raise ArithmeticError("the fixed R231 rational threshold certificate failed")
    return gates


def certify(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    allowed = {"ambient_dimension", "origin", "edges", "atoms"}
    if set(data) != allowed:
        raise ValueError("input fields are ambient_dimension, origin, edges, and atoms")
    n = data["ambient_dimension"]
    if type(n) is not int or n < 1:
        raise ValueError("ambient_dimension must be a positive integer")
    origin = vector(data["origin"], n, "origin")
    raw_edges = data["edges"]
    if not isinstance(raw_edges, list) or len(raw_edges) != n:
        raise ValueError("R231 requires exactly ambient_dimension box edges")
    edges = [vector(edge, n, f"edges[{index}]") for index, edge in enumerate(raw_edges)]
    squared_lengths = [dot(edge, edge) for edge in edges]
    if any(length <= 0 for length in squared_lengths):
        raise ValueError("every box edge must be nonzero")
    orthogonality = []
    for left, right in combinations(range(n), 2):
        product = dot(edges[left], edges[right])
        if product:
            raise ValueError("box edges must be pairwise orthogonal")
        orthogonality.append({"edge_pair": [left, right], "dot_product": product})

    raw_atoms = data["atoms"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    witnesses: list[dict[str, Any]] = []
    labels: set[tuple[int, ...]] = set()
    total_mass = Q()
    for index, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict) or set(raw) != {"bits", "mass", "point"}:
            raise ValueError(f"atoms[{index}] must contain bits, mass, and point")
        label = bits(raw["bits"], n, f"atoms[{index}].bits")
        if label in labels:
            raise ValueError("each rectangular-box vertex may occur only once")
        labels.add(label)
        mass = rational(raw["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError("atom masses must be positive")
        point = vector(raw["point"], n, f"atoms[{index}].point")
        expected = expected_vertex(origin, edges, label)
        if point != expected:
            raise ValueError("atom point does not equal its labelled rectangular-box vertex")
        total_mass += mass
        witnesses.append({"bits": label, "point": point, "mass": mass})

    chords = []
    for first, second in combinations(witnesses, 2):
        changed = [index for index, (a, b) in enumerate(zip(first["bits"], second["bits"], strict=True)) if a != b]
        actual = dot(subtract(tuple(first["point"]), tuple(second["point"])), subtract(tuple(first["point"]), tuple(second["point"])))
        expected = sum((squared_lengths[index] for index in changed), Q())
        if actual != expected:
            raise ArithmeticError("orthogonal rectangular chord identity failed")
        chords.append({"vertex_bits": [first["bits"], second["bits"]], "changed_coordinates": changed,
                       "squared_distance": actual, "expected_squared_distance": expected})

    result = {
        "status": "accepted-r231-box-support",
        "claim_verified": True,
        "scope": (
            "Finite positive atomic measures supported on an arbitrary subset of the vertices of one supplied "
            "n-dimensional orthogonal rectangular box. R231 applies to arbitrary positive masses, translations, "
            "orthogonal rotations, and unequal edge lengths."
        ),
        "ambient_dimension": n,
        "origin": origin,
        "edge_vectors": edges,
        "edge_squared_lengths": squared_lengths,
        "orthogonality_checks": orthogonality,
        "total_mass": total_mass,
        "atom_witnesses": witnesses,
        "support_chord_checks": chords,
        "source_threshold_certificate": source_numeric_gates(),
        "theorem_consequence": (
            "The R231 proof gives the ordinary centered Euclidean-ball weak-type ratio T <= 2 + C exp(-c n) "
            "for absolute positive constants C,c. The fixed proof records an asymptotic estimate and does not "
            "supply numerical values for C,c."
        ),
        "not_certified": (
            "This checker does not calculate T for the supplied measure, prove sharpness of the leading constant 2, "
            "or cover a union of independently shifted or rotated boxes."
        ),
    }
    return display(result)


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read JSON input {path}: {error}") from error
    if not isinstance(value, dict):
        raise ValueError("input JSON must be one object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certify(read_case(examples / "orthogonal-box-vertex-support-unequal.json"))
    try:
        certify(read_case(examples / "orthogonal-box-vertex-support-rejected.json"))
    except ValueError:
        rejected = True
    else:
        rejected = False
    passed = accepted["edge_squared_lengths"] == ["2", "8", "9"] and len(accepted["support_chord_checks"]) == 6 and rejected
    return {"status": "self-test", "accepted_atoms": len(accepted["atom_witnesses"]),
            "unequal_edge_lengths": accepted["edge_squared_lengths"], "nonorthogonal_rejected": rejected,
            "all_checks_passed": passed}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result = self_test() if args.self_test else certify(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if not args.self_test or result["all_checks_passed"] else 1
    except (ArithmeticError, ValueError) as error:
        print(json.dumps({"status": "invalid-input", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
