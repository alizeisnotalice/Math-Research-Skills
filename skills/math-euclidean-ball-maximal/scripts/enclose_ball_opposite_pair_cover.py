#!/usr/bin/env python3
"""Certify the R331 opposite-pair local-cover upper-bound branch."""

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
    upper = nth_root_upper(value, degree, bits)
    if upper ** degree == value:
        return upper, upper
    return upper - Fraction(1, 1 << bits), upper


def log_above_one_upper(value: Fraction, terms: int) -> Fraction:
    """A rational upper bound for log(value), for rational value >= 1."""
    if value < 1:
        raise ValueError("internal logarithm input must be at least one")
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    part = value / (1 << exponent)
    if part < 1:
        part *= 2
        exponent -= 1
    two = log_unit_bounds(Fraction(2), terms)
    return exponent * two[1] + log_unit_bounds(part, terms)[1]


def certificate(data: dict) -> dict:
    required = {"dimension", "max_clusters", "relative_radius"}
    optional = {"captured_fraction", "root_bits", "log_terms", "reference_ratio"}
    if not isinstance(data, dict) or not required <= data.keys() <= required | optional:
        raise ValueError("expected dimension, max_clusters, relative_radius and documented options")
    n = positive_int(data["dimension"], "dimension")
    h_count = positive_int(data["max_clusters"], "max_clusters")
    h = rational(data["relative_radius"], "relative_radius")
    theta = rational(data.get("captured_fraction", 1), "captured_fraction")
    bits = positive_int(data.get("root_bits", 64), "root_bits")
    terms = positive_int(data.get("log_terms", 48), "log_terms")
    if h < 0 or not 0 < theta <= 1:
        raise ValueError("require relative_radius >= 0 and 0 < captured_fraction <= 1")

    # b^2 = h^2 (2H)^(2/n).  This powered test is exact and is the scope gate.
    b2_power_n = h ** (2 * n) * (2 * h_count) ** 2
    if b2_power_n >= 1:
        raise ValueError("opposite-pair branch requires b=h(2H)^(1/n) < 1")
    root_lo, root_hi = root_interval(Fraction((2 * h_count) ** 2), n, bits)
    b2_lo, b2_hi = h * h * root_lo, h * h * root_hi
    if b2_hi >= 1:
        raise ValueError("increase root_bits: current directed interval does not certify b < 1")
    sqrt_n_hi = sqrt_upper(Fraction(n), bits)
    sqrt_b2_hi = sqrt_upper(b2_hi, bits)
    denom_lo, _ = root_interval(1 - b2_hi, 2, bits)
    if denom_lo <= 0:
        raise ValueError("increase root_bits: denominator enclosure is not positive")
    log_two = integer_log_bounds(2 * h_count, terms, log_unit_bounds(Fraction(2), terms))[1]
    log_gap = log_above_one_upper(1 / (1 - b2_hi), terms)
    cost_upper = 1 + 2 * log_two + n * log_gap + 2 * sqrt_n_hi * sqrt_b2_hi / denom_lo
    upper = cost_upper / theta
    result = {
        "status": "certified_conditional_upper_bound",
        "scope": "strict centered-ball witnesses whose stated captured fraction lies inside a union of at most H closed h*r balls",
        "method": "R331 opposite-pair truncated logarithm",
        "dimension": n,
        "max_clusters": h_count,
        "relative_radius": show(h),
        "captured_fraction": show(theta),
        "b_squared_interval": [show(b2_lo), show(b2_hi)],
        "opposite_pair_cost_upper": show(cost_upper),
        "restricted_weak_ratio_upper": show(upper),
        "strict_gate": "max_clusters >= 1 and b=h(2H)^(1/n) < 1, certified before evaluation",
    }
    if "reference_ratio" in data:
        ratio = rational(data["reference_ratio"], "reference_ratio")
        if ratio <= 0:
            raise ValueError("reference_ratio must be positive")
        result["restricted_fraction_upper_at_reference_ratio"] = show(min(Fraction(1), upper / ratio))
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
