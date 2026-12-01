#!/usr/bin/env python3
"""Certify R268--R270 critical-window grid gates without a finite level-set claim."""
from __future__ import annotations

import argparse
from decimal import Decimal
from fractions import Fraction as Q
from math import isqrt
import json
from pathlib import Path
import sys
from typing import Any


def display(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: display(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [display(item) for item in value]
    return value


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def positive_int(value: Any, name: str, minimum: int = 1) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer at least {minimum}")
    return value


def sqrt_bounds(value: Q, bits: int) -> tuple[Q, Q]:
    if value <= 0:
        raise ValueError("square-root argument must be positive")
    scale = 1 << bits
    numerator = value.numerator * scale * scale
    floor_root = isqrt(numerator // value.denominator)
    lower = Q(floor_root, scale)
    upper_numerator = floor_root + (floor_root * floor_root * value.denominator < numerator)
    return lower, Q(upper_numerator, scale)


def nth_root_upper(value: Q, degree: int, bits: int) -> Q:
    if value < 0 or degree < 1:
        raise ValueError("root arguments are out of range")
    scale = 1 << bits
    target = (value.numerator * scale**degree + value.denominator - 1) // value.denominator
    if target == 0:
        return Q()
    low, high = 0, 1 << ((target.bit_length() + degree - 1) // degree)
    while high - low > 1:
        middle = (low + high) // 2
        if middle**degree >= target:
            high = middle
        else:
            low = middle
    return Q(high, scale)


def log_two_bounds(terms: int) -> tuple[Q, Q]:
    """Positive series for log(2) with a geometric tail enclosure."""
    lower = sum((Q(2, (2 * index + 1) * 3 ** (2 * index + 1)) for index in range(terms)), Q())
    first_omitted = Q(2, (2 * terms + 1) * 3 ** (2 * terms + 1))
    return lower, lower + Q(9, 8) * first_omitted


def sparse_index_edges(raw: Any, dimension: int) -> tuple[int, int]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("lattice_sparse_indices must be a nonempty list")
    points: set[tuple[tuple[int, int], ...]] = set()
    for point_number, raw_point in enumerate(raw):
        if not isinstance(raw_point, dict):
            raise ValueError(f"lattice_sparse_indices[{point_number}] must be an object")
        point: dict[int, int] = {}
        for raw_coordinate, raw_value in raw_point.items():
            try:
                coordinate = int(raw_coordinate)
            except (TypeError, ValueError) as exc:
                raise ValueError(f"lattice index coordinate {raw_coordinate!r} is invalid") from exc
            if str(coordinate) != raw_coordinate or not 0 <= coordinate < dimension:
                raise ValueError(f"lattice index coordinate {raw_coordinate!r} is out of range")
            if isinstance(raw_value, bool) or not isinstance(raw_value, int) or raw_value == 0:
                raise ValueError("each sparse lattice index value must be a nonzero integer")
            point[coordinate] = raw_value
        frozen = tuple(sorted(point.items()))
        if frozen in points:
            raise ValueError("lattice_sparse_indices must have no repeated lattice point")
        points.add(frozen)
    edges = 0
    for frozen in points:
        point = dict(frozen)
        for coordinate in range(dimension):
            neighbor = point.copy()
            value = neighbor.get(coordinate, 0) + 1
            if value:
                neighbor[coordinate] = value
            else:
                del neighbor[coordinate]
            if tuple(sorted(neighbor.items())) in points:
                edges += 1
    return len(points), edges


def parse(data: dict[str, Any]) -> tuple[int, int, int, str, Q, int, int]:
    required = {"dimension", "offset_s"}
    optional = {"grid_side", "lattice_sparse_indices", "root_bits", "log_series_terms"}
    if not isinstance(data, dict) or not required <= set(data) or set(data) - required - optional:
        raise ValueError("input fields are dimension, offset_s, one lattice description, root_bits, and log_series_terms")
    n = positive_int(data["dimension"], "dimension", 2)
    has_grid, has_sparse = "grid_side" in data, "lattice_sparse_indices" in data
    if has_grid == has_sparse:
        raise ValueError("provide exactly one of grid_side or lattice_sparse_indices")
    if has_grid:
        side = positive_int(data["grid_side"], "grid_side", 2)
        count, edges, model = side ** n, n * (side - 1) * side ** (n - 1), "complete-cubic-grid"
    else:
        side = 0
        count, edges = sparse_index_edges(data["lattice_sparse_indices"], n)
        model = "arbitrary-finite-lattice-subset"
    return (n, count, edges, model, rational(data["offset_s"], "offset_s"),
            positive_int(data.get("root_bits", 96), "root_bits", 32),
            positive_int(data.get("log_series_terms", 32), "log_series_terms", 4))


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    n, point_count, edge_count, lattice_model, offset, bits, log_terms = parse(data)
    sqrt_two_lower, sqrt_two_upper = sqrt_bounds(Q(2), bits)
    log_two_lower, log_two_upper = log_two_bounds(log_terms)
    numerator_lower, numerator_upper = 3 * log_two_lower - 2, 3 * log_two_upper - 2
    if numerator_lower <= 0:
        raise ValueError("increase log_series_terms to certify 3*log(2)-2 > 0")
    critical_lower = numerator_lower / (2 * sqrt_two_upper)
    critical_upper = numerator_upper / (2 * sqrt_two_lower)
    linear = 2 * offset / n
    spacing_squared_lower = Q(2) + offset * offset / (n * n)
    spacing_squared_upper = spacing_squared_lower
    if linear >= 0:
        spacing_squared_lower += linear * sqrt_two_lower
        spacing_squared_upper += linear * sqrt_two_upper
    else:
        spacing_squared_lower += linear * sqrt_two_upper
        spacing_squared_upper += linear * sqrt_two_lower
    # The displayed family fixes the positive branch d=sqrt(2)+s/n.  Squared
    # data alone would incorrectly accept a very negative offset as |d|.
    spacing_lower = sqrt_two_lower + offset / n
    spacing_upper = sqrt_two_upper + offset / n
    if spacing_lower <= 0:
        raise ValueError("offset_s makes the declared positive spacing nonpositive")
    average_degree = Q(2 * edge_count, point_count)
    local_count = 37 * (13 * n) ** 36
    local_radius_upper = nth_root_upper(Q(local_count), n, bits)
    bad_core_upper = max(Q(), local_radius_upper * local_radius_upper - spacing_squared_lower / 2)
    if offset < critical_lower:
        leading_sign = "negative"
    elif offset > critical_upper:
        leading_sign = "positive"
    else:
        leading_sign = "undecided-by-certified-interval"
    geometry_gate = spacing_lower >= 1 and local_radius_upper < 3 and bad_core_upper < 1
    result = {
        "status": "accepted-eventual-window-ledger" if geometry_gate else "source-asymptotic-gates-not-yet-certified",
        "scope": ("R268--R270 normalized finite equal-mass subset of d*Z^n with d=sqrt(2)+s/n. "
                  "It certifies grid combinatorics and the sign gate for the asymptotic nearest-neighbor term. "
                  "It does not evaluate a finite-dimensional complete weak-type ratio."),
        "dimension": n, "lattice_model": lattice_model, "point_count": point_count,
        "nearest_neighbor_unoriented_edges": edge_count, "average_nearest_neighbor_degree": average_degree,
        "offset_s": offset, "spacing_definition": "sqrt(2) + offset_s / dimension",
        "spacing_lower": spacing_lower, "spacing_upper": spacing_upper,
        "spacing_squared_lower": spacing_squared_lower, "spacing_squared_upper": spacing_squared_upper,
        "log_two_lower": log_two_lower, "log_two_upper": log_two_upper,
        "critical_offset_lower": critical_lower, "critical_offset_upper": critical_upper,
        "critical_offset_definition": "(3*log(2)-2)/(2*sqrt(2))",
        "leading_nearest_neighbor_sign": leading_sign,
        "leading_term_interpretation": ("A fixed offset above the upper critical endpoint has an eventually positive "
                                        "R269 nearest-neighbor term. An offset below the lower endpoint has an eventually negative term."),
        "local_source_count_upper": local_count, "local_radius_upper": local_radius_upper,
        "bad_non_neighbor_core_base_upper": bad_core_upper,
        "source_geometry_gate_spacing_at_least_one": spacing_lower >= 1,
        "source_geometry_gate_local_radius_below_three": local_radius_upper < 3,
        "source_geometry_gate_bad_core_base_below_one": bad_core_upper < 1,
        "source_geometry_gates_all_pass": geometry_gate,
        "remainder_scope": ("R270 gives an unspecified-constant multiple of a superexponentially small non-neighbor base. "
                            "This checker exposes that base and does not manufacture a numeric finite-n error."),
        "limitations": ("Only equal-mass full cubic grids at the displayed normalized threshold are covered. "
                        "Arbitrary atomic weights, arbitrary point sets, and a dimension-uniform weak-(1,1) bound remain outside scope."),
    }
    return display(result), 0 if geometry_gate else 1


def load(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must be one object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certificate(load(examples / "ball-lattice-critical-window-positive.json"))
    subset, subset_code = certificate(load(examples / "ball-lattice-critical-window-subset-positive.json"))
    negative, negative_code = certificate(load(examples / "ball-lattice-critical-window-negative.json"))
    rejected, rejected_code = certificate(load(examples / "ball-lattice-critical-window-gate-rejected.json"))
    return {"status": "directed-rational-self-test", "positive_exit": positive_code,
            "subset_exit": subset_code, "negative_exit": negative_code, "rejected_exit": rejected_code,
            "positive_leading_sign": positive["leading_nearest_neighbor_sign"],
            "subset_model": subset["lattice_model"],
            "negative_leading_sign": negative["leading_nearest_neighbor_sign"],
            "rejected_geometry_gate": rejected["source_geometry_gates_all_pass"],
            "all_checks_passed": (positive_code == 0 and subset_code == 0 and negative_code == 0 and rejected_code == 1
                                  and positive["leading_nearest_neighbor_sign"] == "positive"
                                  and subset["lattice_model"] == "arbitrary-finite-lattice-subset"
                                  and negative["leading_nearest_neighbor_sign"] == "negative"
                                  and not rejected["source_geometry_gates_all_pass"])}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="critical-window grid JSON input")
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
