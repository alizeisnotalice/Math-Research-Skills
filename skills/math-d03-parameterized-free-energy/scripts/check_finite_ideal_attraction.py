#!/usr/bin/env python3
"""Exact finite-oracle checks for the ideal-attraction transform (4.1)--(4.7).

The input models a *finite affine pressure oracle*, not a continuum gas:
    Q(beta, h) = max_i (energy_i*beta + density_i*h + offset_i).
All numerical strings are parsed as exact rationals.  For beta,a>0 the
script computes the finite version of T_a Q, its active shifts, the exposed
subgradient generators, and optional instances of the parabolic bound.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path


RATIONAL = re.compile(r"[+-]?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$")


def rat(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an integer or p/q string")
    text = str(value)
    if not RATIONAL.fullmatch(text):
        raise ValueError(f"{name}={text!r} is not an exact integer or p/q string")
    return Fraction(text)


def out(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def q_value(branch, beta, h):
    return branch["energy"] * beta + branch["density"] * h + branch["offset"]


def active_at(values):
    maximum = max(values)
    return maximum, [i for i, value in enumerate(values) if value == maximum]


def segment_witness(point, left, right):
    dx, dy = right[0] - left[0], right[1] - left[1]
    px, py = point[0] - left[0], point[1] - left[1]
    if dx == 0 and dy == 0:
        return [Fraction(1), Fraction(0)] if point == left else None
    if dx != 0:
        weight = px / dx
        if dy * weight != py:
            return None
    else:
        weight = py / dy
        if dx * weight != px:
            return None
    if 0 <= weight <= 1:
        return [Fraction(1) - weight, weight]
    return None


def hull_witness(point, generators):
    """Return an exact Caratheodory witness for point in conv(generators)."""
    for index, generator in enumerate(generators):
        if point == generator["point"]:
            return [(index, Fraction(1))]
    for first, second in combinations(range(len(generators)), 2):
        weights = segment_witness(point, generators[first]["point"], generators[second]["point"])
        if weights is not None:
            return [(first, weights[0]), (second, weights[1])]
    for first, second, third in combinations(range(len(generators)), 3):
        p1, p2, p3 = (generators[i]["point"] for i in (first, second, third))
        det = (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p3[0] - p1[0]) * (p2[1] - p1[1])
        if det == 0:
            continue
        alpha2 = ((point[0] - p1[0]) * (p3[1] - p1[1]) - (p3[0] - p1[0]) * (point[1] - p1[1])) / det
        alpha3 = ((p2[0] - p1[0]) * (point[1] - p1[1]) - (point[0] - p1[0]) * (p2[1] - p1[1])) / det
        alpha1 = 1 - alpha2 - alpha3
        if min(alpha1, alpha2, alpha3) >= 0:
            return [(first, alpha1), (second, alpha2), (third, alpha3)]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="JSON finite affine-pressure oracle")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        beta, h, a = (rat(raw[key], key) for key in ("beta", "h", "a"))
        if beta <= 0 or a <= 0:
            raise ValueError("the ideal-attraction interface requires beta>0 and a>0")
        raw_branches = raw["branches"]
        if not isinstance(raw_branches, list) or not raw_branches:
            raise ValueError("branches must be a nonempty list")
        branches = []
        for index, raw_branch in enumerate(raw_branches):
            density = rat(raw_branch["density"], f"branches[{index}].density")
            if density < 0:
                raise ValueError("finite density branches must have density>=0")
            branches.append({
                "label": str(raw_branch.get("label", f"branch-{index}")),
                "energy": rat(raw_branch.get("energy", "0"), f"branches[{index}].energy"),
                "density": density,
                "offset": rat(raw_branch.get("offset", "0"), f"branches[{index}].offset"),
            })
        scores = [q_value(branch, beta, h) + beta * a * branch["density"] ** 2 / 2 for branch in branches]
        transform_value, active = active_at(scores)
        active_shifts = sorted({branches[index]["density"] for index in active})
        generators = []
        for index in active:
            branch = branches[index]
            generators.append({
                "label": branch["label"],
                "point": (branch["energy"] + a * branch["density"] ** 2 / 2, branch["density"]),
            })

        source_fields = []
        parabolic = []
        tests = [rat(value, "test_r") for value in raw.get("test_r", [])]
        for shift in active_shifts:
            shifted_h = h + beta * a * shift
            q_values = [q_value(branch, beta, shifted_h) for branch in branches]
            q_max, q_active = active_at(q_values)
            density_ok = all(branches[index]["density"] == shift for index in q_active)
            source_fields.append({
                "shift": out(shift), "shifted_h": out(shifted_h), "pressure": out(q_max),
                "pressure_maximizers": [branches[index]["label"] for index in q_active],
                "all_pressure_maximizer_densities_equal_shift": density_ok,
            })
            if not density_ok:
                raise AssertionError("finite oracle violates the active-shift density conclusion")
            for r in tests:
                lhs_values = [q_value(branch, beta, shifted_h + r) for branch in branches]
                lhs, _ = active_at(lhs_values)
                rhs = q_max + shift * r + r ** 2 / (2 * beta * a)
                parabolic.append({"shift": out(shift), "r": out(r), "lhs": out(lhs), "rhs": out(rhs), "gap": out(rhs - lhs), "holds": lhs <= rhs})

        result = {
            "status": "ok",
            "model": "finite affine pressure oracle; not a continuum phase-transition certificate",
            "beta": out(beta), "h": out(h), "a": out(a),
            "transform_value": out(transform_value),
            "active_branches": [branches[index]["label"] for index in active],
            "active_shifts": [out(shift) for shift in active_shifts],
            "field_subdifferential_interval": [out(min(active_shifts)), out(max(active_shifts))],
            "subgradient_generators": [{"label": item["label"], "inverse_temperature": out(item["point"][0]), "density": out(item["point"][1])} for item in generators],
            "source_field_checks": source_fields,
            "parabolic_tests": parabolic,
        }
        if "candidate_subgradient" in raw:
            candidate = raw["candidate_subgradient"]
            point = (rat(candidate["inverse_temperature"], "candidate_subgradient.inverse_temperature"), rat(candidate["density"], "candidate_subgradient.density"))
            witness = hull_witness(point, generators)
            result["candidate_subgradient"] = {
                "inverse_temperature": out(point[0]), "density": out(point[1]), "in_convex_hull": witness is not None,
                "witness": [] if witness is None else [{"label": generators[index]["label"], "weight": out(weight)} for index, weight in witness if weight != 0],
            }
        print(json.dumps(result, indent=2, sort_keys=True))
    except (KeyError, TypeError, ValueError, AssertionError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, indent=2), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
