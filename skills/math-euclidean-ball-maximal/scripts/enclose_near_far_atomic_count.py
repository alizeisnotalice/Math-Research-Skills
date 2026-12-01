#!/usr/bin/env python3
"""Certify the finite-atom R226/R227 upper bounds using rational intervals.

This script encloses sufficient upper bounds only.  It does not compute the
sharp Euclidean-ball maximal constant.
"""
from __future__ import annotations

import argparse
from decimal import Decimal
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys
from typing import Any

from enclose_atomic_ball_level_ratio import nth_root_upper
from spherical_cap_mass_interval import cap_mass_interval

Q = Fraction


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational, not a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def floor_nth_root(integer: int, degree: int) -> int:
    """Return floor(integer**(1/degree)) using integer arithmetic."""
    if integer < 0 or degree < 1:
        raise ValueError("root arguments are out of range")
    if integer < 2 or degree == 1:
        return integer
    low, high = 0, 1 << ((integer.bit_length() + degree - 1) // degree)
    while high - low > 1:
        middle = (low + high) // 2
        if middle**degree <= integer:
            low = middle
        else:
            high = middle
    return low


def nth_root_lower(value: Q, degree: int, bits: int) -> Q:
    """Directed dyadic lower bound for a nonnegative real root."""
    if value < 0 or degree < 1 or bits < 0:
        raise ValueError("invalid directed-root request")
    scale = 1 << bits
    target = value.numerator * scale**degree // value.denominator
    return Q(floor_nth_root(target, degree), scale)


def root_interval(value: Q, degree: int, bits: int) -> tuple[Q, Q]:
    return nth_root_lower(value, degree, bits), nth_root_upper(value, degree, bits)


def kappa_interval(dimension: int, squared_separation: Q, bits: int) -> tuple[Q, Q, Q, Q]:
    """Enclose kappa_n(sqrt(squared_separation)).

    For n >= 2, use kappa_n(s)=2 Pr(U_1>s/2) for U on S^(n+1),
    hence the cap helper must receive ambient dimension n+2.  Both root
    endpoints are used so monotonicity of cap mass is directed correctly.
    """
    if dimension < 1 or squared_separation < 0:
        raise ValueError("invalid lens parameters")
    lower_root, upper_root = root_interval(squared_separation, 2, bits)
    if dimension == 1:
        return (max(Q(), 1 - upper_root / 2),
                min(Q(1), 1 - lower_root / 2), lower_root / 2, upper_root / 2)
    threshold_lower, threshold_upper = lower_root / 2, upper_root / 2
    cap_lower, _ = cap_mass_interval(dimension + 2, threshold_upper, bits)
    _, cap_upper = cap_mass_interval(dimension + 2, threshold_lower, bits)
    return 2 * cap_lower, 2 * cap_upper, threshold_lower, threshold_upper


def power_half_upper(a: Q, dimension: int, bits: int) -> Q:
    """Upper-bound a^(dimension/2) without floating point."""
    if dimension % 2 == 0:
        return a ** (dimension // 2)
    return a ** (dimension // 2) * nth_root_upper(a, 2, bits)


def enclose(data: dict[str, Any]) -> dict[str, Any]:
    basic = {"dimension", "a", "precision_bits"}
    if not isinstance(data, dict) or not basic.issubset(data) or set(data) - basic not in ({"atom_count"}, {"N"}):
        raise ValueError("input fields are dimension, a, precision_bits, and exactly one of atom_count or N")
    count_key = "atom_count" if "atom_count" in data else "N"
    dimension, count, bits = data["dimension"], data[count_key], data["precision_bits"]
    if type(dimension) is not int or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    if type(count) is not int or count < 1:
        raise ValueError("atom_count must be a positive integer")
    if type(bits) is not int or bits < 4:
        raise ValueError("precision_bits must be an integer at least 4")
    a = rational(data["a"], "a")
    if not Q() < a < Q(1):
        raise ValueError("a must satisfy 0 < a < 1")

    kappa_one_lower, kappa_one_upper, _, _ = kappa_interval(dimension, Q(1), bits)
    gamma_squared = 1 + a
    kappa_gamma_lower, kappa_gamma_upper, threshold_lower, threshold_upper = kappa_interval(
        dimension, gamma_squared, bits)
    near_formula = 3 * power_half_upper(a, dimension, bits) * nth_root_upper(Q(count), 2, bits)
    far_formula = (count - 1) * Q(4, 1) / gamma_squared * kappa_gamma_upper
    r226_formula = 1 + (count - 1) * 4 * kappa_one_upper

    singleton = count == 1
    near_component = Q() if singleton else near_formula
    far_component = Q() if singleton else far_formula
    r227_bound = 1 + near_component + far_component
    r226_bound = Q(1) if singleton else r226_formula
    result: dict[str, Any] = {
        "status": "certified-sufficient-upper-bound",
        "dimension": dimension,
        "atom_count": count,
        "a": show(a),
        "precision_bits": bits,
        "gamma_squared": show(gamma_squared),
        "gamma_over_two_lower": show(threshold_lower),
        "gamma_over_two_upper": show(threshold_upper),
        "kappa_one_lower": show(kappa_one_lower),
        "kappa_one_upper": show(kappa_one_upper),
        "kappa_gamma_lower": show(kappa_gamma_lower),
        "kappa_gamma_upper": show(kappa_gamma_upper),
        "r226_far_pair_upper": show(r226_bound),
        "r227_near_formula_upper": show(near_formula),
        "r227_near_component_upper": show(near_component),
        "r227_far_component_upper": show(far_component),
        "r227_near_far_upper": show(r227_bound),
        "singleton_exact_override": singleton,
        "cap_normalization": (
            "kappa_1(s)=1-s/2" if dimension == 1 else
            "kappa_n(s)=2*Pr(U_1>s/2), U uniform on S^(n+1); cap helper ambient dimension is n+2"
        ),
        "root_parity": "even dimension: a^(n/2) is exact; odd dimension: a^(n/2) is upward-enclosed",
        "method": "directed rational roots plus directed spherical-cap intervals",
        "scope_limit": "These are R226/R227 sufficient finite-N upper bounds, not a sharp general maximal-constant result.",
    }
    if dimension >= 3:
        prior_lower = nth_root_lower(Q(count * count), dimension - 2, bits)
        prior_upper = nth_root_upper(Q(count * count), dimension - 2, bits)
        result.update({
            "prior_r214_ratio_lower_endpoint": show(prior_lower),
            "prior_r214_ratio_upper": show(prior_upper),
            "certified_r227_ratio_below_prior": r227_bound < prior_lower,
            "weak_type_ratio_upper": show(min(prior_upper, r226_bound, r227_bound)),
        })
    else:
        result.update({
            "certified_r227_ratio_below_prior": None,
            "weak_type_ratio_upper": show(min(r226_bound, r227_bound)),
        })
    return result


def read_case(path: Path) -> dict[str, Any]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise ValueError("input JSON must be an object")
    return raw


def self_test() -> dict[str, Any]:
    one = enclose({"dimension": 1, "atom_count": 1, "a": "3/4", "precision_bits": 24})
    even = enclose({"dimension": 8, "atom_count": 3, "a": "2/3", "precision_bits": 32})
    odd = enclose({"dimension": 9, "atom_count": 2, "a": "3/4", "precision_bits": 32})
    comparison = enclose({"dimension": 10, "atom_count": 2, "a": "3/4", "precision_bits": 40})
    improvement = enclose({"dimension": 64, "N": 2, "a": "3/4", "precision_bits": 40})
    passed = (
        one["r227_near_far_upper"] == "1" and one["r226_far_pair_upper"] == "1"
        and Q(even["kappa_gamma_lower"]) <= Q(even["kappa_gamma_upper"])
        and Q(odd["kappa_gamma_lower"]) <= Q(odd["kappa_gamma_upper"])
        and comparison["certified_r227_ratio_below_prior"] is False
        and improvement["certified_r227_ratio_below_prior"] is True
    )
    return {
        "status": "self-test",
        "dimension_one_singleton": one["r227_near_far_upper"],
        "even_dimension_upper": even["r227_near_far_upper"],
        "odd_dimension_upper": odd["r227_near_far_upper"],
        "n10_n2_improves_prior": comparison["certified_r227_ratio_below_prior"],
        "n64_n2_improves_prior": improvement["certified_r227_ratio_below_prior"],
        "all_checks_passed": passed,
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
        result = self_test() if args.self_test else enclose(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        if args.self_test and not result["all_checks_passed"]:
            raise SystemExit(1)
    except (ArithmeticError, OSError, ValueError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
