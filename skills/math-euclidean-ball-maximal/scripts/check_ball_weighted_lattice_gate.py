#!/usr/bin/env python3
"""Validate normalized weighted-lattice data for the R274--R276 asymptotic regime.

This checker intentionally does not claim a finite weak-type bound.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from math import isqrt
from pathlib import Path
import sys
from typing import Any


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, list):
        return [show(item) for item in value]
    return value


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def integer(value: Any, name: str, minimum: int = 1) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer at least {minimum}")
    return value


def log_two_bounds(terms: int) -> tuple[Q, Q]:
    lower = sum((Q(2, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(terms)), Q())
    first_omitted = Q(2, (2 * terms + 1) * 3 ** (2 * terms + 1))
    return lower, lower + Q(9, 8) * first_omitted


def log_bounds(number: int, terms: int) -> tuple[Q, Q]:
    """Directed rational bounds using log(n)=k log(2)+2 atanh((y-1)/(y+1))."""
    if number < 2:
        raise ValueError("dimension must be at least 2")
    exponent = number.bit_length() - 1
    y = Q(number, 1 << exponent)
    z = (y - 1) / (y + 1)
    partial = sum((2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q())
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    two_lower, two_upper = log_two_bounds(terms)
    return exponent * two_lower + partial, exponent * two_upper + partial + tail


def sparse_point(raw: Any, dimension: int, point_number: int) -> tuple[tuple[int, int], ...]:
    if not isinstance(raw, dict) or set(raw) != {"index", "normalized_mass"}:
        raise ValueError(f"points[{point_number}] must contain only index and normalized_mass")
    index = raw["index"]
    if not isinstance(index, dict):
        raise ValueError(f"points[{point_number}].index must be an object")
    coordinates: dict[int, int] = {}
    for raw_coordinate, raw_value in index.items():
        try:
            coordinate = int(raw_coordinate)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"points[{point_number}] has an invalid coordinate") from exc
        if str(coordinate) != raw_coordinate or not 0 <= coordinate < dimension:
            raise ValueError(f"points[{point_number}] has an out-of-range coordinate")
        if isinstance(raw_value, bool) or not isinstance(raw_value, int) or raw_value == 0:
            raise ValueError(f"points[{point_number}] index entries must be nonzero integers")
        coordinates[coordinate] = raw_value
    return tuple(sorted(coordinates.items()))


def parse(data: Any) -> tuple[int, Q, list[tuple[tuple[tuple[int, int], ...], Q]], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    required = {"dimension", "spacing", "points"}
    optional = {"log_series_terms"}
    if set(data) - required - optional or not required <= set(data):
        raise ValueError("input fields are dimension, spacing, points, and optional log_series_terms")
    dimension = integer(data["dimension"], "dimension", 2)
    spacing = rational(data["spacing"], "spacing")
    if spacing <= 0:
        raise ValueError("spacing must be positive")
    if not isinstance(data["points"], list) or not data["points"]:
        raise ValueError("points must be a nonempty list")
    points: list[tuple[tuple[tuple[int, int], ...], Q]] = []
    used: set[tuple[tuple[int, int], ...]] = set()
    for point_number, raw in enumerate(data["points"]):
        index = sparse_point(raw, dimension, point_number)
        if index in used:
            raise ValueError("lattice indices must be distinct")
        used.add(index)
        mass = rational(raw["normalized_mass"], f"points[{point_number}].normalized_mass")
        if mass <= 0 or mass > 1:
            raise ValueError("normalized masses must lie in (0, 1]")
        points.append((index, mass))
    if max(mass for _, mass in points) != 1:
        raise ValueError("normalization requires max normalized_mass = 1")
    return dimension, spacing, points, integer(data.get("log_series_terms", 32), "log_series_terms", 4)


def squared_index_distance(left: tuple[tuple[int, int], ...], right: tuple[tuple[int, int], ...]) -> int:
    ldict, rdict = dict(left), dict(right)
    return sum((ldict.get(j, 0) - rdict.get(j, 0)) ** 2 for j in set(ldict) | set(rdict))


def certificate(data: Any) -> tuple[dict[str, Any], int]:
    dimension, spacing, points, terms = parse(data)
    min_index_distance_squared = min(
        squared_index_distance(points[i][0], points[j][0])
        for i in range(len(points)) for j in range(i)
    ) if len(points) > 1 else None
    log_lower, log_upper = log_bounds(dimension, terms)
    numerator = dimension * spacing * spacing
    exponent_lower, exponent_upper = numerator / log_upper, numerator / log_lower
    mass_sum = sum((mass for _, mass in points), Q())
    exact_lattice_separation = spacing if min_index_distance_squared is None else spacing * Q(isqrt(min_index_distance_squared), 1)
    supercritical = exponent_lower > 8
    result = {
        "status": "asymptotic-supercritical-compatible" if supercritical else "not-certified-supercritical",
        "scope": ("R274--R276 normalized finite positive-weight subset of spacing*dZ^n. "
                  "This is a hypothesis gate only; it is not a finite-dimensional weak-type certificate."),
        "dimension": dimension,
        "point_count": len(points),
        "normalized_spacing": spacing,
        "normalized_mass_sum": mass_sum,
        "normalized_mass_maximum": max(mass for _, mass in points),
        "normalization": "normalized_mass = w_i/(alpha*omega_n*s_max^n), with s_max=1",
        "minimum_index_distance_squared": min_index_distance_squared,
        "minimum_geometric_separation_lower": exact_lattice_separation,
        "log_dimension_lower": log_lower,
        "log_dimension_upper": log_upper,
        "spacing_exponent_definition": "A_n = dimension*spacing^2/log(dimension)",
        "spacing_exponent_lower": exponent_lower,
        "spacing_exponent_upper": exponent_upper,
        "certified_margin_above_8": exponent_lower - 8 if supercritical else None,
        "r276_applicability": ("A fixed family with a margin A_n >= A > 8 is in the R276 asymptotic regime. "
                               "This finite input neither supplies the hidden o(1) nor bounds Q numerically."),
        "r274_fixed_spacing_note": ("For fixed spacing bounded below by delta>0, R274 instead gives an unspecified "
                                    "exponentially small asymptotic error uniformly over the same weight class."),
        "limitations": ("No ball-volume integration, witness enumeration, finite-n weak-type ratio, or conclusion at A_n <= 8 is computed. "
                        "R277 leaves large-mass witnesses uncontrolled on the subcritical side."),
    }
    return show(result), 0 if supercritical else 1


def load(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certificate(load(examples / "weighted-lattice-supercritical.json"))
    subcritical, subcritical_code = certificate(load(examples / "weighted-lattice-subcritical.json"))
    return {
        "status": "directed-rational-self-test",
        "positive_exit": positive_code,
        "subcritical_exit": subcritical_code,
        "positive_status": positive["status"],
        "subcritical_status": subcritical["status"],
        "all_checks_passed": (positive_code == 0 and subcritical_code == 1
                              and positive["status"] == "asymptotic-supercritical-compatible"
                              and subcritical["status"] == "not-certified-supercritical"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        if args.self_test:
            result = self_test()
            code = 0 if result["all_checks_passed"] else 1
        else:
            result, code = certificate(load(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
