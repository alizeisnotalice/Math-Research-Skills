#!/usr/bin/env python3
"""Exact rational R242 large-mass bounds for a balanced spherical sign cube.

The input describes the probability law X=(rho/sqrt(n))*epsilon, where the
coordinates of epsilon are independent uniform signs (in an arbitrary
orthonormal frame).  It is therefore an exact, finite specification of an
origin-centred spherical probability measure; the checker proves its MGF
contract symbolically and encloses the numerical constants only with
Fractions.  It does not enumerate level sets or establish the unrestricted
Euclidean-ball weak endpoint.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from typing import Any

from enclose_ball_far_direction_budget import half_power_upper, log_inverse_upper, sqrt_upper


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [show(item) for item in value]
    return value


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def exp_upper(value: Q, terms: int) -> Q:
    """Rational Taylor/geometric upper bound for exp(value), value >= 0."""
    if value < 0:
        raise ValueError("internal negative exponential input")
    # The ratio of successive omitted terms is at most value/(terms+2).
    if value >= terms + 2:
        raise ValueError("increase exp_series_terms: Taylor-tail ratio is not below one")
    partial = sum((value ** index / factorial(index) for index in range(terms + 1)), Q(0))
    first_omitted = value ** (terms + 1) / factorial(terms + 1)
    return partial + first_omitted / (1 - value / (terms + 2))


def parse(data: dict[str, Any]) -> tuple[int, Q, Q, Q, int, int, int, Q | None]:
    required = {"ambient_dimension", "alpha", "cutoff_L", "model"}
    if not isinstance(data, dict) or not required <= set(data):
        raise ValueError("input must contain ambient_dimension, alpha, cutoff_L, and model")
    allowed = required | {"log_series_terms", "exp_series_terms", "root_bits", "alpha0"}
    unknown = set(data) - allowed
    if unknown:
        raise ValueError("unexpected input keys: " + ", ".join(sorted(unknown)))
    n = positive_int(data["ambient_dimension"], "ambient_dimension")
    alpha = rational(data["alpha"], "alpha")
    cutoff = rational(data["cutoff_L"], "cutoff_L")
    if not Q(0) < alpha <= 1:
        raise ValueError("alpha must lie in (0,1]")
    if cutoff <= 0:
        raise ValueError("cutoff_L must be positive")
    model = data["model"]
    if not isinstance(model, dict) or set(model) != {"kind", "rho_squared"}:
        raise ValueError("model must contain exactly kind and rho_squared")
    if model["kind"] != "balanced-origin-orthogonal-cube":
        raise ValueError("only model.kind=balanced-origin-orthogonal-cube is exactly MGF-certified here")
    rho_squared = rational(model["rho_squared"], "model.rho_squared")
    if rho_squared <= 0:
        raise ValueError("model.rho_squared must be positive")
    # Defaults are deliberately review-sized; users near a gate can request
    # more precision without changing any inequality direction.
    log_terms = positive_int(data.get("log_series_terms", 12), "log_series_terms")
    # A modest default keeps printed exact certificates reviewable.  Inputs
    # near the Round-242 gate may request more terms explicitly.
    exp_terms = positive_int(data.get("exp_series_terms", 8), "exp_series_terms")
    root_bits = positive_int(data.get("root_bits", 64), "root_bits")
    alpha0 = None if "alpha0" not in data else rational(data["alpha0"], "alpha0")
    if alpha0 is not None and not (alpha <= alpha0 < 1):
        raise ValueError("alpha0 must satisfy alpha <= alpha0 < 1")
    return n, alpha, cutoff, rho_squared, log_terms, exp_terms, root_bits, alpha0


def asymptotic_scope(cutoff: Q, alpha0: Q | None) -> dict[str, Any]:
    common = {
        "upper_rate_condition": "Along a sequence, log(1/alpha_n)/n -> 0; one finite input cannot certify this limit.",
        "upper_rate_status_for_this_record": "not-a-sequence-certificate",
        "lower_rate_condition": (
            "In addition to log(1/alpha_n)/n -> 0, require alpha_n <= alpha0 < 1 uniformly. "
            "This is needed only for the lower rate construction."
        ),
        "lower_mass_gap_for_this_term": None if alpha0 is None else alpha0,
    }
    if cutoff > 1:
        common.update({
            "rate_case": "cutoff-greater-than-one",
            "limiting_nth_root_squared": 1 - 1 / cutoff**2,
            "limiting_nth_root": "sqrt(1-1/L^2)",
            "lower_rate_mass_gap_verified_for_this_term": alpha0 is not None,
        })
    elif cutoff == 1:
        common.update({
            "rate_case": "cutoff-equals-one",
            "limiting_nth_root": "0",
            "lower_rate_mass_gap_verified_for_this_term": False,
        })
    else:
        common.update({
            "rate_case": "cutoff-less-than-one",
            "eventual_statement": "No qualified query exists once the R242 cap parameter b is sufficiently small.",
            "lower_rate_mass_gap_verified_for_this_term": False,
        })
    return common


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    n, alpha, cutoff, rho_squared, log_terms, exp_terms, root_bits, alpha0 = parse(data)
    a_upper = log_inverse_upper(alpha, log_terms)
    common: dict[str, Any] = {
        "scope": (
            "Round 242 selected-large-mass spherical bound for the balanced origin-centred orthogonal-cube law. "
            "It bounds only witnesses which capture at least alpha mass; it is not the unrestricted Euclidean-ball weak endpoint."
        ),
        "ambient_dimension": n,
        "alpha": alpha,
        "cutoff_L": cutoff,
        "rho_squared": rho_squared,
        "mgf_status": "proved-for-model",
        "mgf_proof": (
            "In an orthonormal cube frame X=(rho/sqrt(n))*epsilon with independent uniform signs. "
            "For every unit e and real t, E exp(t<X,e>)=product_i cosh(t*rho*e_i/sqrt(n)) "
            "<= exp(t^2*rho^2/(2n)) by cosh(u)<=exp(u^2/2)."
        ),
        "log_inverse_upper": a_upper,
        "log_upper_method": "atanh series with a positive rational geometric tail",
        "log_series_terms": log_terms,
        "root_bits": root_bits,
        "asymptotic_scope": asymptotic_scope(cutoff, alpha0),
        "full_weak_endpoint_status": (
            "not-certified: even the all-radius output below retains the capture-mass threshold alpha; "
            "Round 242 does not settle unrestricted weak type."
        ),
    }
    if 2 * a_upper >= n:
        common.update({
            "status": "gate-not-certified",
            "reason": "the rational enclosure does not verify 2*log(1/alpha) < n",
            "gate_checked": f"2*{a_upper} < {n}",
        })
        return show(common), 1
    b_upper = sqrt_upper(2 * a_upper / n, root_bits)
    if b_upper >= 1:
        common.update({
            "status": "gate-not-certified",
            "reason": "upward square-root rounding did not produce b<1; increase root_bits",
            "b_upper": b_upper,
        })
        return show(common), 1
    exponent_upper = a_upper**2 / (n * (1 - 2 * a_upper / n))
    full_ratio_upper = exp_upper(exponent_upper, exp_terms)
    common.update({
        "status": "accepted",
        "cap_parameter_b_upper": b_upper,
        "full_scale_selected_mass_ratio_lower": Q(1),
        "full_scale_selected_mass_ratio_upper": full_ratio_upper,
        "full_scale_derivation": (
            "T_n(alpha) <= exp(a^2/(n*(1-2a/n))); monotonicity permits the displayed rational a upper bound, "
            "and exp is enclosed by a Taylor sum plus a rational geometric tail."
        ),
        "exp_series_terms": exp_terms,
    })
    # R242's finite-cutoff inequality: T_n(alpha,L) <=
    # [1-L^-2+2b/(1-b^2)]^(n/2), whenever its bracket is nonnegative.
    if cutoff < 1 and b_upper**2 < 1 - cutoff**2:
        common.update({
            "cutoff_case": "empty-by-radius-gate",
            "cutoff_selected_mass_ratio_upper": Q(0),
            "cutoff_derivation": "r >= rho*sqrt(1-b^2) > L*rho, so no qualified r<=L*rho witness exists.",
        })
        return show(common), 0
    bracket_upper = 1 - 1 / cutoff**2 + 2 * b_upper / (1 - b_upper**2)
    if bracket_upper < 0:
        common.update({
            "cutoff_case": "empty-by-negative-upper-bracket",
            "cutoff_bracket_upper": bracket_upper,
            "cutoff_selected_mass_ratio_upper": Q(0),
            "cutoff_derivation": "The nonnegative left side is bounded by a negative rational upper bracket, hence no qualified witness exists.",
        })
    else:
        common.update({
            "cutoff_case": "finite-cutoff-upper",
            "cutoff_bracket_upper": bracket_upper,
            "cutoff_selected_mass_ratio_upper": half_power_upper(bracket_upper, n, root_bits),
            "cutoff_derivation": (
                "R242 gives s^2/r^2 <= 1-L^-2+2b/(1-b^2); using b<=b_upper and p<=1 "
                "bounds the full observation union by the displayed n/2 power."
            ),
        })
    return show(common), 0


def read_case(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input JSON must be one object")
    return data


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_exit = certificate(read_case(examples / "ball-spherical-large-mass-positive.json"))
    short, short_exit = certificate(read_case(examples / "ball-spherical-large-mass-short-cutoff.json"))
    gate, gate_exit = certificate(read_case(examples / "ball-spherical-large-mass-gate-rejected.json"))
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_exit,
        "short_cutoff_exit": short_exit,
        "gate_rejected_exit": gate_exit,
        "positive_mgf": positive["mgf_status"],
        "positive_full_upper_above_one": Q(positive["full_scale_selected_mass_ratio_upper"]) >= 1,
        "positive_cutoff_rate_square": positive["asymptotic_scope"]["limiting_nth_root_squared"],
        "short_cutoff_upper": short["cutoff_selected_mass_ratio_upper"],
        "gate_status": gate["status"],
        "all_checks_passed": (
            positive_exit == 0 and short_exit == 0 and gate_exit == 1
            and positive["mgf_status"] == "proved-for-model"
            and Q(positive["full_scale_selected_mass_ratio_upper"]) >= 1
            and positive["asymptotic_scope"]["limiting_nth_root_squared"] == "3/4"
            and short["cutoff_selected_mass_ratio_upper"] == "0"
            and gate["status"] == "gate-not-certified"
        ),
        "interpretation": "All checks are symbolic/rational enclosures. They validate the checker, not a general weak-type theorem.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="exact large-mass spherical JSON input")
    group.add_argument("--self-test", action="store_true", help="run exact fixture checks")
    args = parser.parse_args()
    try:
        if args.self_test:
            result, code = self_test(), 0
        else:
            result, code = certificate(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
