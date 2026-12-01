#!/usr/bin/env python3
"""Enclose the complete strict centered-ball level ratio for finite atoms."""
from __future__ import annotations

import argparse
from decimal import Decimal
from fractions import Fraction
from functools import cache
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import sys

from solve_ball_fixed_source_budget import d2, rat, show, vec


Q = Fraction


def nth_root_upper(value: Q, degree: int, bits: int) -> Q:
    """Smallest nonnegative dyadic with denominator 2**bits above the root."""
    scale = 1 << bits
    scaled = value.numerator * scale**degree
    target = (scaled + value.denominator - 1) // value.denominator
    lo, hi = 0, 1 << ((target.bit_length() + degree - 1) // degree)
    if target == 0:
        return Q()
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**degree >= target:
            hi = mid
        else:
            lo = mid
    return Q(hi, scale)


def sqrt_upper(value: Q, bits: int) -> Q:
    scale = 1 << bits
    numerator = value.numerator * scale**2
    root = isqrt(numerator // value.denominator)
    return Q(root + (root**2 * value.denominator < numerator), scale)


def enclose(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    dimension = data.get("dimension")
    bits = data.get("precision_bits", 32)
    if type(dimension) is not int or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    if type(bits) is not int or bits < 0:
        raise ValueError("precision_bits must be a nonnegative integer")
    tau = rat(data.get("alpha_omega_n"), "alpha_omega_n")
    raw = data.get("atoms")
    if tau <= 0 or not isinstance(raw, list) or not raw:
        raise ValueError("positive alpha_omega_n and a nonempty atom list are required")
    points, weights = [], []
    for index, atom in enumerate(raw):
        if not isinstance(atom, dict):
            raise ValueError(f"atoms[{index}] must be an object")
        point = vec(atom.get("point"), dimension, f"atoms[{index}].point")
        weight = rat(atom.get("mass"), f"atoms[{index}].mass")
        if weight <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        points.append(point)
        weights.append(weight)
    if len(set(points)) != len(points):
        raise ValueError("combine coincident atoms before computing the level ratio")
    count = len(points)
    total = sum(weights, Q())
    distances = [[Q() for _ in points] for _ in points]
    for a, b in combinations(range(count), 2):
        distances[a][b] = distances[b][a] = d2(points[a], points[b])

    @cache
    def total_radius_squared_upper(budget: Q) -> Q:
        radius_power = budget / tau
        if dimension == 1:
            return radius_power**2
        if dimension == 2:
            return radius_power
        return nth_root_upper(radius_power**2, dimension, bits)

    def lens_upper(budget: Q, separation_squared: Q) -> Q:
        quarter = separation_squared / 4
        if quarter**dimension >= (budget / tau)**2:
            return Q()
        midpoint_radius_squared = total_radius_squared_upper(budget) - quarter
        if dimension % 2 == 0:
            volume_term = midpoint_radius_squared ** (dimension // 2)
        else:
            volume_term = sqrt_upper(midpoint_radius_squared**dimension, bits)
        return min(budget, tau * volume_term) / total

    overlap = multi = Q()
    exact_empty_pairs = 0
    for a, b in combinations(range(count), 2):
        separation = distances[a][b]
        overlap += lens_upper(max(weights[a], weights[b]), separation)
        if (separation / 4)**dimension >= (total / tau)**2:
            exact_empty_pairs += 1
            continue
        budget = sum((weight for j, weight in enumerate(weights)
                      if distances[a][j] <= separation and distances[b][j] <= separation), Q())
        cost = lens_upper(budget, separation)
        exact_empty_pairs += cost == 0
        multi += cost

    return {
        "dimension": dimension,
        "atom_count": count,
        "total_mass": total,
        "alpha_omega_n": tau,
        "precision_bits": bits,
        "single_atom_pair_overlap_upper": overlap,
        "multi_atom_level_ratio_upper": multi,
        "empty_diameter_pair_count": exact_empty_pairs,
        "level_ratio_lower": max(Q(), 1 - overlap),
        "level_ratio_upper": min(Q(count), 1 + multi),
        "normalization": "alpha * Lebesgue({M_B^c mu > alpha}) / mu(R^dimension)",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        raw = json.loads(args.input.read_text(encoding="utf-8"), parse_float=Decimal)
        print(json.dumps(show(enclose(raw)), indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
