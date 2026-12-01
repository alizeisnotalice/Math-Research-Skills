#!/usr/bin/env python3
"""Certify R234--R236 full-witness union bounds with rational enclosures.

The program does not enumerate balls or prove that supplied data comprise a
level set.  It certifies only the dimension-free theorem parameters: the R234
low-variance full-union coefficient, the R235/R236 near-pair reduction, and
the R236 critical cube obstruction.  Every numerical bound returned here is
an exact rational or a symbolic exponential with a rational exponent.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from typing import Any

from enclose_ball_far_direction_budget import positive_int, rational, show
from enclose_near_far_atomic_count import nth_root_lower
from enclose_atomic_ball_level_ratio import nth_root_upper


class CertificateError(ValueError):
    """An input fails one of the theorem's exact hypotheses."""


def ceil_fraction(value: Q) -> int:
    return (value.numerator + value.denominator - 1) // value.denominator


def square_root_interval(value: Q, bits: int) -> tuple[Q, Q]:
    """Directed dyadic enclosure [lo, hi] for sqrt(value)."""
    if value < 0:
        raise CertificateError("a square-root radicand must be nonnegative")
    return nth_root_lower(value, 2, bits), nth_root_upper(value, 2, bits)


def optimized_a(variance: Q, bits: int) -> tuple[Q, Q, Q, int]:
    """Choose an admissible rational a just above the exact minimizing root.

    The minimizer of the square of the R234 coefficient is the positive root
    of a^2-v*a-v=0.  Its upward dyadic enclosure is admissible whenever it is
    below one; the loop only increases precision, never changes the theorem.
    """
    if variance == 0:
        return Q(), Q(), Q(), bits
    radicand = variance * variance + 4 * variance
    active_bits = bits
    for _ in range(32):
        root_lo, root_hi = square_root_interval(radicand, active_bits)
        candidate = (variance + root_hi) / 2
        if 2 * variance < candidate < 1:
            return candidate, root_lo, root_hi, active_bits
        active_bits *= 2
    raise CertificateError("could not obtain an admissible directed minimizer; increase root_bits")


def low_variance_bound(variance: Q, bits: int, supplied_a: Q | None) -> dict[str, Any]:
    """Return a rational upper enclosure for the R234 union coefficient."""
    if not 0 <= variance < Q(1, 2):
        raise CertificateError("variance_ratio must lie in [0,1/2)")
    if variance == 0:
        if supplied_a is not None and not 0 < supplied_a < 1:
            raise CertificateError("for zero variance, supplied a must be in (0,1)")
        return {
            "variance_ratio": variance,
            "a_selection": "exact-degenerate",
            "full_witness_union_coefficient_upper": Q(1),
            "explanation": (
                "A probability of variance zero is a point mass; the R234 limiting coefficient is 1. "
                "This is sharper than choosing a positive auxiliary a."
            ),
        }
    if supplied_a is None:
        a, root_lo, root_hi, active_bits = optimized_a(variance, bits)
        selection: dict[str, Any] = {
            "a_selection": "directed-optimized",
            "minimizer_radicand": variance * variance + 4 * variance,
            "minimizer_sqrt_lower": root_lo,
            "minimizer_sqrt_upper": root_hi,
            "root_bits_used": active_bits,
        }
    else:
        a = supplied_a
        selection = {"a_selection": "user-supplied"}
    if not 2 * variance < a < 1:
        raise CertificateError("R234 requires 2*variance_ratio < a < 1")
    sqrt_lo, sqrt_hi = square_root_interval(1 - 2 * variance / a, bits)
    if sqrt_lo <= 0:
        raise CertificateError("root_bits is too small for a positive directed denominator; increase root_bits")
    coefficient_upper = 1 / ((1 - a) * sqrt_lo)
    coefficient_lower = 1 / ((1 - a) * sqrt_hi)
    return {
        "variance_ratio": variance,
        "a": a,
        **selection,
        "denominator_sqrt_lower": sqrt_lo,
        "denominator_sqrt_upper": sqrt_hi,
        "coefficient_lower_enclosure": coefficient_lower,
        "full_witness_union_coefficient_upper": coefficient_upper,
        "theorem": "lambda*outer_measure(G_v) <= coefficient*mu(total)",
    }


def harmonic_minimum(squared_radius: Q, squared_distance: Q, limit: int = 100_000) -> int | None:
    """R235's original equal-weight sample threshold, for comparison only."""
    harmonic = Q(1)
    for m in range(2, limit + 1):
        harmonic += Q(1, m)
        if squared_radius * (2 - harmonic / m) >= squared_distance:
            return m
    return None


def weighted_minimum(squared_radius: Q, squared_distance: Q) -> int:
    """Exact least m satisfying the R236 weighted-barycentre condition."""
    gap = 2 * squared_radius - squared_distance
    if gap <= 0:
        raise CertificateError("need 2*s_squared > gamma_squared for weighted extraction")
    candidate = max(2, ceil_fraction(4 * squared_radius / gap) - 1)
    while squared_radius * (2 - Q(4, candidate + 1)) < squared_distance:
        candidate += 1
    return candidate


def near_pair_bound(alpha: Q, gamma: Q, squared_radius: Q, bits: int) -> dict[str, Any]:
    if not 0 < alpha <= 1:
        raise CertificateError("alpha must be in (0,1]")
    if not 0 < gamma < 1:
        raise CertificateError("gamma must be strictly between zero and one")
    if not gamma * gamma / 2 < squared_radius < Q(1, 2):
        raise CertificateError("s_squared must satisfy gamma^2/2 < s_squared < 1/2")
    weighted_m = weighted_minimum(squared_radius, gamma * gamma)
    original_m = harmonic_minimum(squared_radius, gamma * gamma)
    beta = alpha ** weighted_m / (2 * weighted_m)
    variance_certificate = low_variance_bound(squared_radius, bits, None)
    union_upper = variance_certificate["full_witness_union_coefficient_upper"] / beta
    return {
        "alpha": alpha,
        "gamma": gamma,
        "s_squared": squared_radius,
        "weighted_barycentre_m": weighted_m,
        "original_equal_weight_m_for_comparison": original_m,
        "original_equal_weight_comparison_available": original_m is not None,
        "near_pair_ball_mass_fraction_beta": beta,
        "low_variance_certificate": variance_certificate,
        "full_witness_union_coefficient_upper": union_upper,
        "theorem": (
            "For the full union of witnesses with A(gamma)>=alpha, "
            "lambda*outer_measure(G) <= coefficient*mu(total)."
        ),
        "scope_limit": (
            "This is a sufficient all-witness bound for gamma<1. It does not assert a sharp "
            "Euclidean-ball maximal weak-type endpoint bound."
        ),
    }


def critical_cube(epsilon: Q | None, L: int | None, steps: int) -> dict[str, Any]:
    """Certify the R236 hypercube construction and its symbolic mass barrier."""
    if (epsilon is None) == (L is None):
        raise CertificateError("provide exactly one of epsilon or L")
    if epsilon is not None:
        if not 0 <= epsilon <= Q(1, 8):
            raise CertificateError("epsilon must lie in [0,1/8]")
        if epsilon == 0:
            raise CertificateError("epsilon=0 needs an explicit L")
        L = Q(1, 4) // epsilon
        if not isinstance(L, int) or L < 2:
            raise CertificateError("epsilon does not give an admissible cube parameter")
        squared_radius = (1 + epsilon) / 2
        construction = "epsilon-selected"
    else:
        assert L is not None
        if L < 2:
            raise CertificateError("L must be at least two")
        squared_radius = Q(1, 2)
        construction = "critical-radius"
    assert L is not None
    dimension = L * L
    source_radius_squared = (1 + Q(1, 2 * L)) / 2
    if not 0 < squared_radius < source_radius_squared:
        raise CertificateError("chosen extraction radius must be below the source radius")
    max_negative = int(Q(dimension, 4 * source_radius_squared))
    near_pair_probability = Q(sum(comb(dimension, k) for k in range(max_negative + 1)), 2 ** dimension)
    if near_pair_probability < Q(3, 32):
        raise AssertionError("internal R236 pair-probability certificate failed")
    exponent = Q(dimension, 2) * (1 - squared_radius / source_radius_squared)
    # (1+x/N)^N <= exp(x), so its reciprocal is a certified rational upper bound.
    rational_exp_upper = (1 + exponent / steps) ** (-steps)
    result: dict[str, Any] = {
        "construction": construction,
        "L": L,
        "dimension": dimension,
        "source_radius_squared": source_radius_squared,
        "extraction_radius_squared": squared_radius,
        "A_one_lower": near_pair_probability,
        "A_one_lower_at_least_three_over_32": True,
        "small_ball_and_low_variance_submeasure_mass_upper": f"exp(-({exponent}))",
        "exponent_lower": exponent,
        "rational_exponential_upper": rational_exp_upper,
        "rational_exponential_steps": steps,
        "critical_caveat": (
            "There is no dimension-uniform positive mass fraction forced at s^2=1/2 by A(1)>=3/32. "
            "The same obstruction applies to arbitrary reweighted submeasures of variance at most s^2."
        ),
    }
    if epsilon is not None:
        result["epsilon"] = epsilon
        result["R236_exponent_lower_L_over_12"] = Q(L, 12)
        result["verified_exponent_at_least_L_over_12"] = exponent >= Q(L, 12)
    return result


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise CertificateError("input must be one JSON object")
    mode = data.get("mode")
    bits = positive_int(data.get("root_bits", 64), "root_bits")
    if mode == "low_variance":
        allowed = {"mode", "variance_ratio", "a", "root_bits"}
        if set(data) - allowed or "variance_ratio" not in data:
            raise CertificateError("low_variance accepts variance_ratio, optional a, and optional root_bits")
        variance = rational(data["variance_ratio"], "variance_ratio")
        supplied_a = rational(data["a"], "a") if "a" in data else None
        return show({"status": "certified-rational-upper-bound", "mode": mode,
                     **low_variance_bound(variance, bits, supplied_a)}), 0
    if mode == "near_pair":
        allowed = {"mode", "alpha", "gamma", "s_squared", "root_bits"}
        if set(data) - allowed or not {"alpha", "gamma"}.issubset(data):
            raise CertificateError("near_pair accepts alpha, gamma, optional s_squared, and optional root_bits")
        alpha = rational(data["alpha"], "alpha")
        gamma = rational(data["gamma"], "gamma")
        s2 = rational(data["s_squared"], "s_squared") if "s_squared" in data else (1 + gamma * gamma) / 4
        return show({"status": "certified-rational-upper-bound", "mode": mode,
                     **near_pair_bound(alpha, gamma, s2, bits)}), 0
    if mode == "critical_cube":
        allowed = {"mode", "epsilon", "L", "exp_steps", "root_bits"}
        if set(data) - allowed:
            raise CertificateError("critical_cube accepts exactly one of epsilon or L, plus optional exp_steps")
        epsilon = rational(data["epsilon"], "epsilon") if "epsilon" in data else None
        L = data.get("L")
        if L is not None and (type(L) is not int or L < 1):
            raise CertificateError("L must be a positive integer")
        steps = positive_int(data.get("exp_steps", 128), "exp_steps")
        return show({"status": "critical-obstruction-certified", "mode": mode,
                     **critical_cube(epsilon, L, steps)}), 0
    raise CertificateError("mode must be low_variance, near_pair, or critical_cube")


def load(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CertificateError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise CertificateError("input JSON must be an object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    low, low_code = certify(load(examples / "ball-full-witness-low-variance.json"))
    optimized, optimized_code = certify(load(examples / "ball-full-witness-low-variance-optimized.json"))
    pair, pair_code = certify(load(examples / "ball-full-witness-near-pair.json"))
    critical, critical_code = certify(load(examples / "ball-full-witness-critical-cube.json"))
    try:
        certify(load(examples / "ball-full-witness-rejected.json"))
    except CertificateError:
        rejection_ok = True
    else:
        rejection_ok = False
    passed = (low_code == optimized_code == pair_code == critical_code == 0 and
              low["full_witness_union_coefficient_upper"] == "1" and
              optimized["a_selection"] == "directed-optimized" and
              pair["weighted_barycentre_m"] < pair["original_equal_weight_m_for_comparison"] and
              critical["A_one_lower_at_least_three_over_32"] and
              critical["verified_exponent_at_least_L_over_12"] and rejection_ok)
    return {"status": "exact-rational-self-test", "all_checks_passed": passed,
            "near_pair_weighted_m": pair["weighted_barycentre_m"],
            "optimized_a": optimized["a"], "near_pair_original_m": pair["original_equal_weight_m_for_comparison"],
            "critical_A_one_lower": critical["A_one_lower"], "rejection_checked": rejection_ok}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result, code = certify(load(args.input)) if args.input else (self_test(), 0)
        print(json.dumps(result, indent=2, sort_keys=True))
        if code or (args.self_test and not result["all_checks_passed"]):
            raise SystemExit(1)
    except (ArithmeticError, CertificateError, OSError, ValueError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
