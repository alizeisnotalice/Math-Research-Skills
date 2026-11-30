#!/usr/bin/env python3
"""Rigorous one-scale ball-kernel to heat-kernel domination certificate.

The input JSON has exactly six required fields: ``dimension``, ``radius``,
``time``, ``cap``, ``exp_terms``, and ``pi_terms``.  All scalar values except
``dimension`` and the two term counts are exact rational strings or integers.
No floating point arithmetic is used.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import sys
from typing import Any

Q = Fraction


def text(x: Q) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def rational(x: Any, name: str) -> Q:
    if isinstance(x, bool) or isinstance(x, float):
        raise ValueError(f"{name} must be an exact rational, never a float")
    try:
        return Q(x)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {x!r}") from exc


def positive_int(x: Any, name: str) -> int:
    if isinstance(x, bool) or not isinstance(x, int) or x < 1:
        raise ValueError(f"{name} must be a positive integer")
    return x


def exponential_bounds(x: Q, terms: int) -> tuple[Q, Q]:
    """Return rational lower/upper bounds for exp(x), x>0.

    The lower bound is the nonnegative Taylor partial sum through degree
    ``terms``.  The tail is bounded by a geometric series once its successive
    term ratio is at most x/(terms+2)<1.
    """
    if x <= 0:
        raise ValueError("the exponential argument must be positive")
    if Q(terms + 2) <= x:
        raise ValueError("exp_terms is too small: require exp_terms + 2 > 2*s")
    term, lower = Q(1), Q(1)
    for k in range(1, terms + 1):
        term *= x / k
        lower += term
    first_tail = term * x / (terms + 1)
    upper = lower + first_tail / (1 - x / (terms + 2))
    return lower, upper


def atan_bounds(reciprocal: int, terms: int) -> tuple[Q, Q]:
    """Alternating-series enclosure for arctan(1/reciprocal)."""
    x = Q(1, reciprocal)
    partial = Q(0)
    for k in range(terms):
        addend = x ** (2 * k + 1) / (2 * k + 1)
        partial = partial + addend if k % 2 == 0 else partial - addend
    next_term = x ** (2 * terms + 1) / (2 * terms + 1)
    return (partial, partial + next_term) if terms % 2 == 0 else (partial - next_term, partial)


def pi_bounds(terms: int) -> tuple[Q, Q]:
    """Machin's formula pi=16 atan(1/5)-4 atan(1/239), rigorously enclosed."""
    low5, high5 = atan_bounds(5, terms)
    low239, high239 = atan_bounds(239, terms)
    return 16 * low5 - 4 * high239, 16 * high5 - 4 * low239


def gamma_prefactor_squared(dimension: int) -> tuple[Q, bool]:
    """Return q and flag such that Gamma(d/2+1)^2=q*pi^flag."""
    if dimension % 2 == 0:
        m = dimension // 2
        return Q(math.factorial(m) ** 2), False
    m = (dimension - 1) // 2
    return Q(math.factorial(2 * m + 2) ** 2, 16 ** (m + 1) * math.factorial(m + 1) ** 2), True


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict) or set(data) != {"dimension", "radius", "time", "cap", "exp_terms", "pi_terms"}:
        raise ValueError("input must contain exactly dimension, radius, time, cap, exp_terms, pi_terms")
    dimension = positive_int(data["dimension"], "dimension")
    radius, time, cap = (rational(data[key], key) for key in ("radius", "time", "cap"))
    exp_terms, pi_terms = positive_int(data["exp_terms"], "exp_terms"), positive_int(data["pi_terms"], "pi_terms")
    if min(radius, time, cap) <= 0:
        raise ValueError("radius, time, and cap must be positive")

    # At |x|=r, K_r(x)/h_t(x) is its supremum on the open ball in the
    # limiting sense.  s is dimensionless and avoids a square root entirely.
    s = radius * radius / (4 * time)
    e_low, e_high = exponential_bounds(2 * s, exp_terms)
    gamma_sq, has_pi = gamma_prefactor_squared(dimension)
    base = gamma_sq / (s ** dimension)
    if has_pi:
        pi_low, pi_high = pi_bounds(pi_terms)
        factor_low, factor_high = base * pi_low * e_low, base * pi_high * e_high
    else:
        pi_low = pi_high = None
        factor_low, factor_high = base * e_low, base * e_high

    cap_squared = cap * cap
    if factor_high <= cap_squared:
        status, code = "accepted", 0
    elif factor_low > cap_squared:
        status, code = "rejected", 1
    else:
        status, code = "undecided", 1

    optimum_s = Q(dimension, 2)
    optimum_time = radius * radius / (2 * dimension)
    result: dict[str, Any] = {
        "status": status,
        "claim_verified": status == "accepted",
        "scope": "One Euclidean ball kernel at the supplied scale. This is a pointwise kernel certificate and not a weak-(1,1) bound.",
        "dimension": dimension,
        "radius": text(radius),
        "time": text(time),
        "cap": text(cap),
        "s_equals_radius_squared_over_4time": text(s),
        "exact_factor_formula": "Gamma(d/2+1) * s^(-d/2) * exp(s)",
        "factor_squared_rigorous_lower": text(factor_low),
        "factor_squared_rigorous_upper": text(factor_high),
        "cap_squared": text(cap_squared),
        "analytic_minimizer_s": text(optimum_s),
        "analytic_minimizer_time": text(optimum_time),
        "is_analytic_minimizer": time == optimum_time,
        "gamma_prefactor_squared": text(gamma_sq),
        "gamma_prefactor_uses_pi": has_pi,
        "pi_lower": None if pi_low is None else text(pi_low),
        "pi_upper": None if pi_high is None else text(pi_high),
        "exp_2s_lower": text(e_low),
        "exp_2s_upper": text(e_high),
        "terms": {"exp_terms": exp_terms, "pi_terms": pi_terms},
        "kernel_conclusion": "For every |x|<r, 1_B(0,r)(x)/(omega_d*r^d) <= cap*h_t(x)." if status == "accepted" else "No claimed domination by the supplied cap.",
        "not_a_conclusion": "This does not establish a dimension-free ball maximal bound, nor a heat-maximal weak-type estimate.",
    }
    return result, code


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must be an object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted, accepted_code = certificate(read_case(examples / "ball-heat-positive.json"))
    rejected, rejected_code = certificate(read_case(examples / "ball-heat-rejected.json"))
    # Independent hand-written e enclosure in d=2 at r=1,t=1/4, where C=e.
    # This deliberately does not call exponential_bounds().
    partial = sum((Q(1, math.factorial(k)) for k in range(13)), Q(0))
    first_tail = Q(1, math.factorial(13))
    independent_e_lower = partial
    independent_e_upper = partial + first_tail / (1 - Q(1, 14))
    independent_cap_separation = independent_e_lower > Q(5, 2) and independent_e_upper < Q(11, 4)
    return {
        "status": "exact-rational-self-test",
        "positive_exit": accepted_code,
        "positive_status": accepted["status"],
        "rejected_exit": rejected_code,
        "rejected_status": rejected["status"],
        "independent_d2_factor": "At d=2, r=1, t=1/4, the exact factor is e.",
        "independent_e_lower": text(independent_e_lower),
        "independent_e_upper": text(independent_e_upper),
        "independent_cap_separation_5_over_2_lt_e_lt_11_over_4": independent_cap_separation,
        "all_checks_passed": accepted_code == 0 and rejected_code == 1 and independent_cap_separation,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="six-field JSON certificate input")
    group.add_argument("--self-test", action="store_true", help="run accepted/rejected fixtures and a closed-form check")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, exit_code = certificate(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(exit_code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
