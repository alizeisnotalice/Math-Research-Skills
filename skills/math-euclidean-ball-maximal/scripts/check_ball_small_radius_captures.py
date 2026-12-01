#!/usr/bin/env python3
"""Certify one-dimensional R247--R250 small-radius capture budgets.

The input is a rational atomic probability on the real line and a maximum
query radius R.  The checker partitions the exact noise intervals (a-R,a+R),
so it obtains the capture probabilities and the conditional entropy of R250
without sampling.  Its conclusions cover every strict witness of radius at
most R.  It does not enumerate a maximal-function level set.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any

from enclose_ball_far_direction_budget import log_inverse_upper, rational, show


def positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def log_bounds(value: Q, terms: int) -> tuple[Q, Q]:
    """Directed rational enclosure of natural logarithm by an atanh series."""
    if value <= 0:
        raise ValueError("a logarithm argument must be positive")
    if value == 1:
        return Q(), Q()
    if value < 1:
        lo, hi = log_bounds(1 / value, terms)
        return -hi, -lo
    inverse = 1 / value
    t = (1 - inverse) / (1 + inverse)
    lower = 2 * sum((t ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q())
    return lower, log_inverse_upper(inverse, terms)


def floor_log2(value: Q) -> int:
    """Exact floor(log_2(value)) for a rational value at least one."""
    if value < 1:
        raise ValueError("internal capture ratio below one")
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    while Q(2) ** exponent > value:
        exponent -= 1
    while Q(2) ** (exponent + 1) <= value:
        exponent += 1
    return exponent


def parse_atoms(raw: Any) -> list[tuple[Q, Q]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("atoms must be a nonempty list")
    merged: dict[Q, Q] = {}
    for index, item in enumerate(raw):
        if not isinstance(item, dict) or set(item) != {"point", "mass"}:
            raise ValueError(f"atoms[{index}] must contain exactly point and mass")
        point = rational(item["point"], f"atoms[{index}].point")
        mass = rational(item["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        merged[point] = merged.get(point, Q()) + mass
    atoms = [(point, mass) for point, mass in sorted(merged.items())]
    if sum((mass for _, mass in atoms), Q()) != 1:
        raise ValueError("atom masses must sum to one exactly")
    return atoms


def parse(data: dict[str, Any]) -> tuple[list[tuple[Q, Q]], Q, Q, int]:
    allowed = {"dimension", "atoms", "radius", "epsilon", "log_series_terms"}
    if not isinstance(data, dict) or set(data) - allowed:
        raise ValueError("input accepts only dimension, atoms, radius, epsilon, and log_series_terms")
    if data.get("dimension") != 1:
        raise ValueError("this exact partition checker has dimension=1 only")
    radius = rational(data.get("radius"), "radius")
    epsilon = rational(data.get("epsilon"), "epsilon")
    terms = positive_int(data.get("log_series_terms", 32), "log_series_terms")
    if not 0 < radius:
        raise ValueError("radius must be positive")
    if not 0 < epsilon <= 1:
        raise ValueError("epsilon must lie in (0,1]")
    if terms > 96:
        raise ValueError("log_series_terms must be at most 96")
    return parse_atoms(data.get("atoms")), radius, epsilon, terms


def capture_cells(atoms: list[tuple[Q, Q]], radius: Q) -> list[tuple[Q, Q, list[int], Q]]:
    cuts = sorted({point + sign * radius for point, _ in atoms for sign in (-1, 1)})
    cells: list[tuple[Q, Q, list[int], Q]] = []
    for left, right in zip(cuts, cuts[1:]):
        if left == right:
            continue
        midpoint = (left + right) / 2
        active = [index for index, (point, _) in enumerate(atoms) if abs(midpoint - point) < radius]
        if active:
            mass = sum((atoms[index][1] for index in active), Q())
            cells.append((left, right, active, mass))
    return cells


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    atoms, radius, epsilon, terms = parse(data)
    cells = capture_cells(atoms, radius)
    entropy_lower = entropy_upper = Q()
    collision_probability = Q()
    dyadic_log_expectation = Q()
    display_cells: list[dict[str, Any]] = []
    for left, right, active, mass in cells:
        length = right - left
        records = []
        for index in active:
            _, source_mass = atoms[index]
            probability = source_mass * length / (2 * radius)
            ratio = mass / source_mass
            lo, hi = log_bounds(ratio, terms)
            entropy_lower += probability * lo
            entropy_upper += probability * hi
            if len(active) >= 2:
                collision_probability += probability
            dyadic_log_expectation += probability * floor_log2(ratio)
            records.append({"source_index": index, "source_probability": probability,
                            "capture_ratio": ratio, "floor_log2_capture_ratio": floor_log2(ratio)})
        display_cells.append({"left": left, "right": right, "captured_atom_indices": active,
                              "captured_mass": mass, "source_records": records})
    log_one_plus_epsilon_lower, _ = log_bounds(1 + epsilon, terms)
    log_two_lower, _ = log_bounds(Q(2), terms)
    r249_upper = 1 + 2 * collision_probability + 2 * dyadic_log_expectation
    r250_upper = 1 + epsilon + 2 * entropy_upper * (1 / log_one_plus_epsilon_lower + 1 / log_two_lower)
    result: dict[str, Any] = {
        "status": "certified-rational-interval",
        "dimension": 1,
        "atom_count_after_merging": len(atoms),
        "atoms_after_merging": [{"point": point, "mass": mass} for point, mass in atoms],
        "maximum_query_radius": radius,
        "epsilon": epsilon,
        "log_series_terms": terms,
        "noise_partition_cells": display_cells,
        "collision_probability_exact": collision_probability,
        "expected_floor_log2_capture_ratio_exact": dyadic_log_expectation,
        "conditional_entropy_lower": entropy_lower,
        "conditional_entropy_upper": entropy_upper,
        "conditional_entropy_method": "Exact interval partition. Each logarithm has a directed rational atanh-series enclosure.",
        "r249_weak_ratio_upper": r249_upper,
        "r250_weak_ratio_upper": r250_upper,
        "r249_theorem": "W_R <= 1 + 2 Pr(H) + 2 E floor(log_2 T)",
        "r250_theorem": "W_R <= 1 + epsilon + 2 H(A|A+U_R) [1/log(1+epsilon)+1/log 2]",
        "scope": (
            "Both bounds hold for the ordinary centered one-dimensional Euclidean maximal operator, every level, "
            "and every strict witness interval with radius at most maximum_query_radius. The balls are open, "
            "so tangencies are absent from cells. This is not an exact maximal-level-set computation."
        ),
    }
    equal = len({mass for _, mass in atoms}) == 1
    if equal:
        count = len(atoms)
        ordered_lens = sum((max(Q(), 2 * radius - abs(a - b)) / (2 * radius)
                            for a, _ in atoms for b, _ in atoms if a != b), Q())
        lens_average = ordered_lens / count
        result.update({
            "r247_equal_weight_lens_average_exact": lens_average,
            "r247_weak_ratio_upper": 1 + 4 * lens_average,
            "r247_theorem": "W_R <= 1 + 4 L_R, with L_R the ordered normalized lens average.",
        })
    return show(result), 0


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must be an object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    weighted, weighted_code = certify(read_case(examples / "ball-small-radius-weighted-line.json"))
    equal, equal_code = certify(read_case(examples / "ball-small-radius-equal-line.json"))
    try:
        certify(read_case(examples / "ball-small-radius-dimension-rejected.json"))
    except ValueError:
        rejected = True
    else:
        rejected = False
    return {
        "status": "exact-rational-self-test",
        "weighted_exit": weighted_code,
        "equal_exit": equal_code,
        "dimension_rejected": rejected,
        "weighted_entropy_interval_ordered": Q(weighted["conditional_entropy_lower"]) <= Q(weighted["conditional_entropy_upper"]),
        "equal_has_r247_lens_bound": "r247_weak_ratio_upper" in equal,
        "all_checks_passed": weighted_code == equal_code == 0 and rejected
        and Q(weighted["conditional_entropy_lower"]) <= Q(weighted["conditional_entropy_upper"])
        and "r247_weak_ratio_upper" in equal,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.input:
            result, code = certify(read_case(args.input))
        else:
            result = self_test()
            code = 0 if result["all_checks_passed"] else 1
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
