#!/usr/bin/env python3
"""Enclose all-scale restricted Euclidean ball bounds with exact rationals."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

from enclose_atomic_ball_level_ratio import nth_root_upper, sqrt_upper
from solve_ball_fixed_source_budget import show
from certify_ball_heat_domination import positive_int, rational

sys.path.insert(0, str(
    Path(__file__).resolve().parents[2] / "math-l03-rational-and-interval-certificates" / "scripts"
))
from rational_log_bounds import integer_log_bounds, log_unit_bounds


def root_interval(value: Fraction, degree: int, bits: int) -> tuple[Fraction, Fraction]:
    upper = (
        sqrt_upper(value, bits) if degree == 2 else nth_root_upper(value, degree, bits)
    )
    if upper**degree == value:
        return upper, upper
    return upper - Fraction(1, 1 << bits), upper


def half_power(value: Fraction, dimension: int, bits: int) -> tuple[Fraction, Fraction]:
    integer, remainder = divmod(dimension, 2)
    factor = value**integer
    if remainder == 0:
        return factor, factor
    lower, upper = root_interval(value, 2, bits)
    return factor * lower, factor * upper


def enclosing_dyadics(
    lower: Fraction, upper: Fraction, scale: int
) -> tuple[Fraction, Fraction]:
    return Fraction(lower * scale // 1, scale), Fraction(-(-upper * scale // 1), scale)


def certificate(data: dict) -> dict:
    required = {"dimension", "max_clusters", "relative_radius"}
    optional = {"captured_fraction", "root_bits", "log_terms", "reference_ratio"}
    if not isinstance(data, dict) or not required <= data.keys() <= required | optional:
        raise ValueError("expected dimension, max_clusters, relative_radius and documented options")

    dimension = positive_int(data["dimension"], "dimension")
    clusters = positive_int(data["max_clusters"], "max_clusters")
    bits = positive_int(data.get("root_bits", 24), "root_bits")
    terms = positive_int(data.get("log_terms", 16), "log_terms")
    eta = rational(data["relative_radius"], "relative_radius")
    theta = rational(data.get("captured_fraction", 1), "captured_fraction")
    if eta < 0 or not 0 < theta <= 1:
        raise ValueError("require relative_radius >= 0 and 0 < captured_fraction <= 1")

    scale = 1 << bits
    if clusters == 1:
        linear = (1 + eta)**dimension
        other_lower, other_upper = half_power(1 + eta**2, dimension, bits)
        diameter_factor = max(Fraction(1), min(Fraction(2), 2 * eta))
        diameter_bound = diameter_factor**dimension
        bounds = {
            "single_cluster_cover": (linear, linear),
            "single_cluster_inversion": (4 * other_lower, 4 * other_upper),
            "single_cluster_diameter": (diameter_bound, diameter_bound),
        }
    else:
        factor_lower, factor_upper = root_interval(
            Fraction((2 * clusters)**2), dimension, bits
        )
        near_lower, _ = half_power(1 + eta**2 * factor_lower, dimension, bits)
        _, near_upper = half_power(1 + eta**2 * factor_upper, dimension, bits)
        log_bounds = integer_log_bounds(2 * clusters, terms, log_unit_bounds(Fraction(2), terms))
        bounds = {
            "multicluster_truncated_inversion": (
                3 * near_lower + 2 * log_bounds[0],
                3 * near_upper + 2 * log_bounds[1],
            ),
        }

    components = {
        name: (lo / theta, hi / theta) if lo == hi else enclosing_dyadics(lo / theta, hi / theta, scale)
        for name, (lo, hi) in bounds.items()
    }
    best = min(components, key=lambda name: components[name][1])
    upper = components[best][1]
    result = {
        "status": "certified_conditional_upper_bound",
        "scope": "strict centered-ball witnesses with the stated captured fraction in the cluster union",
        "dimension": dimension,
        "max_clusters": clusters,
        "relative_radius": show(eta),
        "captured_fraction": show(theta),
        "formula_intervals": {
            name: [show(lo), show(hi)] for name, (lo, hi) in components.items()
        },
        "best_formula": best,
        "restricted_weak_ratio_upper": show(upper),
    }
    if "reference_ratio" in data:
        ratio = rational(data["reference_ratio"], "reference_ratio")
        if ratio <= 0:
            raise ValueError("reference_ratio must be positive")
        result["restricted_fraction_upper_at_reference_ratio"] = show(min(Fraction(1), upper / ratio))
        result["reference_ratio_assumption"] = (
            "a certified lower bound for the full ratio at the same measure and threshold"
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.certificate.read_text())), indent=2))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
