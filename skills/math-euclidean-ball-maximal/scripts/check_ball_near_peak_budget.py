#!/usr/bin/env python3
"""Exact scalar ledger for the R261--R263 near-peak all-radius argument.

This checker accepts only rational input and uses rational directed Taylor
bounds.  It certifies the displayed parameter inequalities and explicit
terms of the proof.  The source leaves constants C and c unspecified, so this
program deliberately does not print a finite unrestricted weak-type bound.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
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


def ceiling(value: Q) -> int:
    return -(-value.numerator // value.denominator)


def exp_upper(value: Q, terms: int) -> Q:
    """A rational Taylor sum plus a geometric upper tail for exp(value)."""
    if value < 0:
        raise ValueError("internal exponential input must be nonnegative")
    if value >= terms + 2:
        raise ValueError("exp_series_terms must satisfy exp_series_terms + 2 > 12*dimension")
    partial, term = taylor_sum(value, terms)
    first_omitted = term * value / (terms + 1)
    return partial + first_omitted / (1 - value / (terms + 2))


def exp_lower(value: Q, terms: int) -> Q:
    """A positive rational Taylor lower bound for exp(value)."""
    if value < 0:
        raise ValueError("internal exponential input must be nonnegative")
    return taylor_sum(value, terms)[0]


def taylor_sum(value: Q, terms: int) -> tuple[Q, Q]:
    """Return the nonnegative Taylor partial sum and its final term."""
    term = Q(1)
    total = term
    for index in range(1, terms + 1):
        term *= value / index
        total += term
    return total, term


def parse(data: dict[str, Any]) -> tuple[int, Q, Q, Q, Q, int, int, str, Q | None]:
    required = {"dimension", "epsilon", "q", "relative_radius_t", "thin_band_s"}
    allowed = required | {"exp_series_terms", "tail_series_terms", "asymptotic_route", "fixed_excess_beta"}
    if not isinstance(data, dict) or not required <= set(data):
        raise ValueError("input must contain dimension, epsilon, q, relative_radius_t, and thin_band_s")
    unknown = set(data) - allowed
    if unknown:
        raise ValueError("unexpected input keys: " + ", ".join(sorted(unknown)))
    n = positive_int(data["dimension"], "dimension")
    epsilon = rational(data["epsilon"], "epsilon")
    q = rational(data["q"], "q")
    t = rational(data["relative_radius_t"], "relative_radius_t")
    s = rational(data["thin_band_s"], "thin_band_s")
    if not (Q(0) < epsilon < 1):
        raise ValueError("epsilon must lie in (0,1)")
    if not (Q(0) < q < Q(1, 4)):
        raise ValueError("q must lie in (0,1/4)")
    if not (Q(0) < t < Q(1, 4)):
        raise ValueError("relative_radius_t must lie in (0,1/4), the inherited R261 all-scale gate")
    if not (Q(0) < s < 1):
        raise ValueError("thin_band_s must lie in (0,1)")
    exp_terms = positive_int(data.get("exp_series_terms", 12 * n), "exp_series_terms")
    tail_terms = positive_int(data.get("tail_series_terms", max(8, ceiling(s * s / (32 * n * t * t)))), "tail_series_terms")
    route = data.get("asymptotic_route", "r263")
    if route not in {"r261", "r262", "r263", "none"}:
        raise ValueError("asymptotic_route must be r261, r262, r263, or none")
    beta = None
    if "fixed_excess_beta" in data:
        beta = rational(data["fixed_excess_beta"], "fixed_excess_beta")
        if beta <= 0:
            raise ValueError("fixed_excess_beta must be positive")
    if route in {"r262", "r263"} and beta is None:
        raise ValueError("r262 and r263 family checks require fixed_excess_beta")
    return n, epsilon, q, t, s, exp_terms, tail_terms, route, beta


def family_gate(n: int, epsilon: Q, route: str, beta: Q | None) -> dict[str, Any]:
    if route == "none":
        return {"status": "not-requested"}
    if route == "r261":
        threshold = Q(1, (n + 1) ** (16 * n))
        return {
            "status": "passes-finite-member-test" if epsilon <= threshold else "fails-finite-member-test",
            "finite_condition": f"epsilon <= (n+1)^(-16*n) = {threshold}",
            "sequence_claim": "With n tending to infinity through such inputs, R261 proves the all-radius near-peak supremum tends to one.",
        }
    base = Q(3, 2) if route == "r262" else Q(1)
    exponent = (base + beta) * n
    numerator, denominator = exponent.numerator, exponent.denominator
    lhs = epsilon**denominator
    rhs = Q(1, n**numerator)
    old = "3/2+beta" if route == "r262" else "1+beta"
    return {
        "status": "passes-finite-member-test" if lhs <= rhs else "fails-finite-member-test",
        "finite_condition": f"epsilon^{denominator} <= n^(-{numerator})",
        "equivalent_exponent": f"({old})*n = {numerator}/{denominator}",
        "left_side_epsilon_to_denominator": lhs,
        "right_side_n_to_minus_numerator": rhs,
        "sequence_claim": (
            "This is a sufficient family only when n tends to infinity with the displayed fixed positive beta. "
            "One finite input does not certify a limit."
        ),
    }


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    n, epsilon, q, t, s, exp_terms, tail_terms, route, beta = parse(data)
    shell_gate = epsilon <= q * q
    direction_gate = 2 * q + n * t * t <= s / 2
    d_upper = epsilon * exp_upper(Q(12 * n), exp_terms)
    p_lower = (t / 3) ** n / (1 + d_upper)
    H_upper = (1 + t) ** n - max(Q(0), 1 - 2 * q / n - t) ** n
    residual_upper = 5**n * (q + d_upper)
    A = s * s / (32 * n * t * t)
    directional_upper = 2 * n / (A * exp_lower(A, tail_terms))
    r261_sampling_ratio = epsilon / p_lower**3
    r263_sampling_ratio = epsilon / p_lower**2
    result: dict[str, Any] = {
        "status": "parameter-certified-only" if shell_gate and direction_gate else "parameter-gate-failed",
        "scope": (
            "R261--R263 scalar project-proof ledger for the union over every observation point and every positive radius. "
            "No atom-count, capture-mass, or radius-range hypothesis is imposed on that theorem."
        ),
        "dimension": n,
        "epsilon": epsilon,
        "q": q,
        "relative_radius_t": t,
        "thin_band_s": s,
        "shell_gate_epsilon_leq_q_squared": shell_gate,
        "direction_gate_2q_plus_nt_squared_leq_s_over_2": direction_gate,
        "outer_mass_ratio_d_upper": d_upper,
        "local_capture_mass_p_lower": p_lower,
        "R261_radial_shell_H_upper": H_upper,
        "R261_residual_cover_upper": residual_upper,
        "R262_direction_parameter_A": A,
        "R262_directional_small_radius_relative_upper": directional_upper,
        "R261_local_sampling_ratio_epsilon_over_p_cubed": r261_sampling_ratio,
        "R263_local_sampling_ratio_epsilon_over_p_squared": r263_sampling_ratio,
        "exponential_certificate": {
            "outer_exp_upper_method": "Taylor sum plus rational geometric tail for exp(12*n)",
            "outer_exp_series_terms": exp_terms,
            "directional_exp_minus_A_upper_method": "1 divided by a positive rational Taylor lower sum for exp(A)",
            "directional_exp_lower_series_terms": tail_terms,
        },
        "asymptotic_family_gate": family_gate(n, epsilon, route, beta),
        "global_bound_status": (
            "not-instantiated: R259 and R263 state absolute c,C without numerical values. "
            "The terms C*(epsilon/p^3)^(1/13), C*s, and C*(epsilon/p^2)^(1/8) are intentionally not converted into a numeric global weak-type bound."
        ),
        "limitations": (
            "This checks scalar consequences of the source project proof expressions. It neither enumerates E nor proves the all-radius theorem anew. "
            "The unrestricted fixed-epsilon endpoint and an n-uniform epsilon-to-zero statement remain open in these rounds."
        ),
    }
    return show(result), 0 if shell_gate and direction_gate else 1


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
    positive, positive_exit = certificate(read_case(examples / "ball-near-peak-r263-parameters.json"))
    rejected, rejected_exit = certificate(read_case(examples / "ball-near-peak-direction-rejected.json"))
    try:
        certificate(read_case(examples / "ball-near-peak-r261-radius-rejected.json"))
    except ValueError as exc:
        radius_gate_rejected = "relative_radius_t must lie in (0,1/4)" in str(exc)
    else:
        radius_gate_rejected = False
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_exit,
        "rejected_exit": rejected_exit,
        "positive_status": positive["status"],
        "positive_route": positive["asymptotic_family_gate"]["status"],
        "rejected_status": rejected["status"],
        "radius_gate_rejected": radius_gate_rejected,
        "all_checks_passed": (
            positive_exit == 0
            and rejected_exit == 1
            and positive["status"] == "parameter-certified-only"
            and positive["asymptotic_family_gate"]["status"] == "passes-finite-member-test"
            and rejected["status"] == "parameter-gate-failed"
            and radius_gate_rejected
        ),
        "interpretation": "All numerical fields are exact rational enclosures. The self-test does not claim a finite unrestricted weak-type constant.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="exact near-peak parameter JSON")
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
