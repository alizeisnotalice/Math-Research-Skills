#!/usr/bin/env python3
"""Check normalized deleted-product support for the R283 asymptotic route.

This is a finite exact hypothesis/diagnostic checker.  It does not make the
absolute R283 constants or its sufficiently-large-dimension condition effective.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from math import factorial, prod
import json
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


def integer(value: Any, name: str, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer at least {minimum}")
    return value


def parse(data: Any) -> tuple[list[list[Q]], Q, list[tuple[tuple[int, ...], Q]], dict[str, Any] | None]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    required = {"coordinate_positions", "spacing", "atoms"}
    optional = {"directional_budget"}
    if not required <= set(data) or set(data) - required - optional:
        raise ValueError("input fields are coordinate_positions, spacing, atoms, and optional directional_budget")
    raw_axes = data["coordinate_positions"]
    if not isinstance(raw_axes, list) or not raw_axes:
        raise ValueError("coordinate_positions must be a nonempty list of nonempty lists")
    axes: list[list[Q]] = []
    for axis_number, raw_axis in enumerate(raw_axes):
        if not isinstance(raw_axis, list) or not raw_axis:
            raise ValueError(f"coordinate_positions[{axis_number}] must be nonempty")
        axis = [rational(x, f"coordinate_positions[{axis_number}][{j}]") for j, x in enumerate(raw_axis)]
        if len(set(axis)) != len(axis):
            raise ValueError(f"coordinate_positions[{axis_number}] has a repeated location")
        axes.append(axis)
    spacing = rational(data["spacing"], "spacing")
    if spacing <= 0:
        raise ValueError("spacing must be positive")
    for axis_number, axis in enumerate(axes):
        ordered = sorted(axis)
        if any(right - left < spacing for left, right in zip(ordered, ordered[1:])):
            raise ValueError(f"coordinate_positions[{axis_number}] is not spacing-separated")
    raw_atoms = data["atoms"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms: list[tuple[tuple[int, ...], Q]] = []
    used: set[tuple[int, ...]] = set()
    dimension = len(axes)
    for number, raw_atom in enumerate(raw_atoms):
        if not isinstance(raw_atom, dict) or set(raw_atom) != {"index", "normalized_mass"}:
            raise ValueError(f"atoms[{number}] must contain only index and normalized_mass")
        raw_index = raw_atom["index"]
        if not isinstance(raw_index, list) or len(raw_index) != dimension:
            raise ValueError(f"atoms[{number}].index must have length {dimension}")
        index = tuple(integer(x, f"atoms[{number}].index[{j}]", 0) for j, x in enumerate(raw_index))
        if any(index[j] >= len(axes[j]) for j in range(dimension)):
            raise ValueError(f"atoms[{number}].index is outside coordinate_positions")
        if index in used:
            raise ValueError("atom indices must be distinct")
        used.add(index)
        mass = rational(raw_atom["normalized_mass"], f"atoms[{number}].normalized_mass")
        if mass <= 0 or mass > 1:
            raise ValueError("normalized masses must lie in (0, 1]")
        atoms.append((index, mass))
    if max(mass for _, mass in atoms) != 1:
        raise ValueError("R283 normalization requires max normalized_mass = 1")
    budget = data.get("directional_budget")
    if budget is not None and not isinstance(budget, dict):
        raise ValueError("directional_budget must be an object")
    return axes, spacing, atoms, budget


def squared_distance(left: tuple[int, ...], right: tuple[int, ...], axes: list[list[Q]]) -> Q:
    return sum(((axes[j][left[j]] - axes[j][right[j]]) ** 2 for j in range(len(axes))), Q())


def parse_budget(raw: dict[str, Any] | None) -> tuple[list[Q], Q, int] | None:
    if raw is None:
        return None
    required = {"reference_radii", "epsilon", "exponential_series_order"}
    if set(raw) != required:
        raise ValueError("directional_budget fields are reference_radii, epsilon, exponential_series_order")
    radii = raw["reference_radii"]
    if not isinstance(radii, list) or not radii:
        raise ValueError("directional_budget.reference_radii must be nonempty")
    parsed_radii = [rational(value, f"directional_budget.reference_radii[{j}]") for j, value in enumerate(radii)]
    if any(radius <= 0 for radius in parsed_radii):
        raise ValueError("directional_budget.reference_radii must be positive")
    epsilon = rational(raw["epsilon"], "directional_budget.epsilon")
    if not 0 < epsilon < 1:
        raise ValueError("directional_budget.epsilon must lie in (0, 1)")
    order = integer(raw["exponential_series_order"], "directional_budget.exponential_series_order", 1)
    return parsed_radii, epsilon, order


def directional_envelopes(axes: list[list[Q]], atoms: list[tuple[tuple[int, ...], Q]], budget: tuple[list[Q], Q, int]) -> list[dict[str, Any]]:
    radii, epsilon, order = budget
    dimension = len(axes)
    total_mass = sum((mass for _, mass in atoms), Q())
    result: list[dict[str, Any]] = []
    for radius in radii:
        cutoff = epsilon * epsilon * dimension
        total = Q()
        far_pairs = 0
        for source, source_mass in atoms:
            for target, target_mass in atoms:
                q_squared = dimension * squared_distance(source, target, axes) / (radius * radius)
                if q_squared >= cutoff:
                    far_pairs += 1
                    # (w_a+w_c) q^2 exp(-q^2/16) is a rational upper bound
                    # for 2 sqrt(w_a w_c) q^2 exp(-q^2/16).  The reciprocal
                    # Taylor polynomial is directed because exp(x) dominates
                    # every positive partial sum.
                    x = q_squared / 16
                    exp_lower = sum((x ** j / factorial(j) for j in range(order + 1)), Q())
                    total += (source_mass + target_mass) * q_squared / exp_lower
        result.append({
            "reference_radius": radius,
            "far_q_squared_cutoff": cutoff,
            "far_ordered_pair_count": far_pairs,
            "series_order": order,
            "directed_pair_energy_upper": total / total_mass,
            "bound_derivation": "2*sqrt(u*v)<=u+v and exp(-x)<=1/sum(x^j/j!, j=0..m), x=q_squared/16",
        })
    return result


def certificate(data: Any) -> dict[str, Any]:
    axes, spacing, atoms, raw_budget = parse(data)
    dimension = len(axes)
    masses = [mass for _, mass in atoms]
    distances = [
        squared_distance(atoms[i][0], atoms[j][0], axes)
        for i in range(len(atoms)) for j in range(i)
    ]
    budget = parse_budget(raw_budget)
    result: dict[str, Any] = {
        "status": "normalized-product-support-structurally-certified",
        "scope": ("Exact finite structural gate for the R283 deleted-product route; "
                  "not an effective finite-dimensional weak-type certificate."),
        "dimension": dimension,
        "ambient_product_site_count": prod(len(axis) for axis in axes),
        "atom_count": len(atoms),
        "deleted_product_sites": prod(len(axis) for axis in axes) - len(atoms),
        "normalized_spacing": spacing,
        "dimension_times_spacing_squared": dimension * spacing * spacing,
        "normalized_mass_sum": sum(masses, Q()),
        "normalized_mass_maximum": max(masses),
        "normalization": "normalized_mass = w_a/(alpha*omega_n), with max normalized_mass = 1",
        "coordinate_axis_sizes": [len(axis) for axis in axes],
        "coordinate_separation_lower": spacing,
        "actual_minimum_squared_separation": min(distances) if distances else None,
        "r283_asymptotic_note": ("R283 additionally requires d*sqrt(n)>=B for an absolute unspecified B and sufficiently large n. "
                                  "This checker cannot decide that non-effective condition or give C."),
        "limitations": ("No ball integration, all-window Gaussian row-sum proof, exceptional-set estimate, "
                        "or numerical weak-type ratio is computed."),
    }
    if budget is not None:
        result["directional_budget_envelopes"] = directional_envelopes(axes, atoms, budget)
        result["directional_budget_note"] = ("Each value is an exact one-scale rational upper envelope for the displayed far-pair quantity. "
                                              "It is diagnostic only and does not certify the R283 asymptotic theorem.")
    return show(result)


def load(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive = certificate(load(examples / "ball-deleted-product-support-positive.json"))
    rejected = False
    try:
        certificate(load(examples / "ball-deleted-product-support-rejected.json"))
    except ValueError:
        rejected = True
    return {
        "status": "exact-deleted-product-self-test",
        "positive_status": positive["status"],
        "rejected_invalid_separation": rejected,
        "all_checks_passed": positive["status"] == "normalized-product-support-structurally-certified" and rejected,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            result = self_test()
            code = 0 if result["all_checks_passed"] else 1
        else:
            result = certificate(load(args.input))
            code = 0
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
