#!/usr/bin/env python3
"""Exact certificates for the sharp local-source diameter threshold."""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an integer or a rational string")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not a rational number") from exc


def text(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def render(value):
    if isinstance(value, Q):
        return text(value)
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    if isinstance(value, list):
        return [render(item) for item in value]
    return value


def parse(payload):
    if not isinstance(payload, dict) or not {"dimension", "relative_diameter"} <= set(payload) <= {"dimension", "relative_diameter", "a"}:
        raise ValueError("provide dimension, relative_diameter, and (only above one) a")
    n = payload["dimension"]
    if type(n) is not int or n < 1:
        raise ValueError("dimension must be a positive integer")
    gamma = rational(payload["relative_diameter"], "relative_diameter")
    if gamma <= 0:
        raise ValueError("relative_diameter must be positive")
    if gamma <= 1:
        if "a" in payload:
            raise ValueError("a is only a strict-gain witness parameter when relative_diameter is greater than one")
        return n, gamma, None
    if "a" not in payload:
        raise ValueError("a is required when relative_diameter is greater than one")
    a = rational(payload["a"], "a")
    # This rational subball construction is deliberately a convenient
    # constructive subfamily of the wider 0 < a < min(1, gamma - 1) theorem.
    if not 0 < a < min(Q(1, 2), gamma - 1):
        raise ValueError("require 0 < a < min(1/2, relative_diameter - 1) for this exact subball certificate")
    return n, gamma, a


def certificate(payload):
    n, gamma, a = parse(payload)
    base = {
        "dimension": n,
        "relative_diameter": gamma,
        "source_condition": "there are r>0 and Borel J in B(x,r) with diam(J) <= relative_diameter*r and P(J) > lambda*omega_n*r^n",
        "scope": "all finite positive Borel measures; the same optimal threshold holds when restricted to nonnegative integrable densities",
        "strict_level": True,
    }
    if a is None:
        return {
            **base,
            "status": "certified-sharp-constant-one",
            "optimal_restricted_weak_constant": Q(1),
            "proof_route": "the diameter is at most r, so the critical-ball intersection/source-budget argument applies without dilation",
            "equality_example": {
                "measure": "one atom of mass 1 at the origin",
                "normalized_level": "lambda*omega_n = 1",
                "superlevel_volume_times_lambda": Q(1),
                "note": "boundary spheres have Lebesgue measure zero; strict queries with radii below 1 fill the unit ball up to that boundary",
            },
        }

    power = a**n
    d = 1 + a
    # R=(1-a^n)^(1/n) is not usually rational.  Concavity gives
    # R <= 1-a^n/n (equality only when n=1), enough for the rational lens.
    r_upper = 1 - power / n
    x0 = 1 - power / (2 * n)
    rho = min(power / (8 * n), (1 - a - power / (2 * n)) / 2)
    if rho <= 0:
        raise ArithmeticError("the stated a-range should make the rational subball positive")
    capture_radius = (1 + max(x0 + rho, d - x0 + rho, d / gamma)) / 2
    radial_margin = x0 - rho - r_upper
    outer_margin = 1 - x0 - rho
    second_atom_margin = d - x0 - rho - a
    lens_margin = 1 - (d - x0 + rho)
    if min(radial_margin, outer_margin, second_atom_margin, lens_margin, 1 - capture_radius) <= 0:
        raise ArithmeticError("failed to certify strict rational margins")
    return {
        **base,
        "status": "certified-strict-gain-and-dilation-upper-bound",
        "universal_restricted_weak_upper_bound": gamma**n,
        "upper_bound_proof_route": "dilate each query radius r to relative_diameter*r and apply the constant-one diameter<=radius theorem at level lambda/relative_diameter^n",
        "atomic_measure": {
            "axis_positions": [Q(0), d],
            "masses": [1 - power, power],
            "total_mass": Q(1),
            "normalized_level": "lambda*omega_n = 1 (that is, lambda = 1/omega_n)",
            "joint_source_diameter": d,
        },
        "single_atom_critical_regions": {
            "radii": ["(1-a^n)^(1/n)", a],
            "normalized_total_volume": Q(1),
            "disjoint": True,
        },
        "rational_new_lens_subball": {
            "axis_center": x0,
            "radius": rho,
            "common_capture_radius": capture_radius,
            "certified_containment": "outside both single-atom critical balls and inside B(0,1) intersect B((1+a)e,1)",
            "margins": {
                "against_R_using_R_at_most_1_minus_a_to_n_over_n": radial_margin,
                "against_outer_unit_sphere": outer_margin,
                "against_second_single_atom_ball": second_atom_margin,
                "against_second_unit_sphere": lens_margin,
                "against_capture_radius_one": 1 - capture_radius,
            },
            "joint_query_check": "for every x in this subball, both atoms lie in B(x, common_capture_radius), their mass is 1 > common_capture_radius^n, and 1+a < relative_diameter*common_capture_radius",
        },
        "strict_lower_bound_for_optimal_constant": 1 + rho**n,
        "normalized_added_volume_lower_bound": rho**n,
        "conclusion": "the optimal restricted weak constant is strictly greater than one in this dimension",
        "limitation": "this certificate proves a rational positive subvolume, not the exact lens volume or the exact optimal constant above the threshold",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ArithmeticError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(render(result), sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())
