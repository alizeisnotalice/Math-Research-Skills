#!/usr/bin/env python3
"""Certify the explicit R267 high-external-pair lens factor.

The input is exact rational data.  This program encloses the only irrational
quantity in the R267 pair calculation by directed integer-square-root bounds.
It reports a per-dyadic-stratum bound.  It does not assert that a proposed
measure has the near-peak or pair-mass hypotheses of R267.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    return value


def decimal_display(value: Q, digits: int = 18) -> str:
    """A short display approximation, secondary to the exact rational field."""
    with localcontext() as context:
        context.prec = digits
        return format(Decimal(value.numerator) / Decimal(value.denominator), "g")


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{label} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} is not an exact rational") from exc


def positive_int(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{label} must be a positive integer")
    return value


def sqrt_lower(value: Q, bits: int) -> Q:
    """Return a dyadic lower bound for sqrt(value), using integer arithmetic."""
    scale = 1 << bits
    numerator = value.numerator * scale * scale
    integer = math.isqrt(numerator // value.denominator)
    return Q(integer, scale)


def sqrt_upper(value: Q, bits: int) -> Q:
    """Return a dyadic upper bound for sqrt(value), using integer arithmetic."""
    scale = 1 << bits
    numerator = value.numerator * scale * scale
    quotient, remainder = divmod(numerator, value.denominator)
    integer = math.isqrt(quotient)
    if integer * integer < quotient or remainder:
        integer += 1
    return Q(integer, scale)


def half_power_upper(value: Q, dimension: int, bits: int) -> Q:
    """Directed rational upper bound for value^(dimension/2)."""
    whole, odd = divmod(dimension, 2)
    result = value**whole
    return result * (sqrt_upper(value, bits) if odd else 1)


def read_case(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input JSON must be one object")
    return data


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    required = {"dimension", "alpha", "pair_mass_fraction", "dyadic_mass_lower"}
    allowed = required | {"root_bits"}
    if not required <= set(data):
        raise ValueError("input must contain dimension, alpha, pair_mass_fraction, and dyadic_mass_lower")
    unknown = set(data) - allowed
    if unknown:
        raise ValueError("unexpected input keys: " + ", ".join(sorted(unknown)))
    n = positive_int(data["dimension"], "dimension")
    alpha = rational(data["alpha"], "alpha")
    eta = rational(data["pair_mass_fraction"], "pair_mass_fraction")
    v = rational(data["dyadic_mass_lower"], "dyadic_mass_lower")
    bits = positive_int(data.get("root_bits", 80), "root_bits")
    if not (0 < alpha < 4):
        raise ValueError("alpha must lie strictly between 0 and 4")
    if not (0 < eta <= 1):
        raise ValueError("pair_mass_fraction must lie in (0,1]")
    if not (0 < v <= 1):
        raise ValueError("dyadic_mass_lower must lie in (0,1]")

    # A lower kappa gives an upper lens-radius factor J.
    root_lower = sqrt_lower(1 + 2 * alpha, bits)
    kappa_lower = root_lower - 1
    if kappa_lower <= 0:
        raise ValueError("root_bits are too small to establish positive kappa")
    J_upper = 1 - kappa_lower * kappa_lower / 4
    if not (0 < J_upper < 1):
        raise ValueError("directed root enclosure did not yield J in (0,1)")
    lens_upper = half_power_upper(J_upper, n, bits)
    # The R267 deterministic pair container has lambda-volume at most 2*v*J^(n/2).
    pair_lens_upper = 2 * v * lens_upper
    # Dividing a witness with at least eta*m^2 >= eta*v^2 pair mass gives this stratum bound.
    stratum_upper = 2 * lens_upper / (eta * v)
    result = {
        "status": "accepted-geometric-factor",
        "theorem_scope": (
            "R267 high-external pair geometry. Given a genuine near-peak witness in the dyadic "
            "mass stratum v <= m < 2v and qualifying ordered-pair mass at least eta*m^2, "
            "the directed number stratum_lambda_volume_upper bounds its observation set."
        ),
        "dimension": n,
        "alpha": alpha,
        "pair_mass_fraction_eta": eta,
        "dyadic_mass_lower_v": v,
        "root_bits": bits,
        "sqrt_1_plus_2alpha_lower": root_lower,
        "kappa_lower": kappa_lower,
        "J_upper": J_upper,
        "J_to_n_over_2_upper": lens_upper,
        "J_to_n_over_2_upper_decimal": decimal_display(lens_upper),
        "per_pair_lambda_volume_upper": pair_lens_upper,
        "stratum_lambda_volume_upper": stratum_upper,
        "stratum_lambda_volume_upper_decimal": decimal_display(stratum_upper),
        "qualifying_pair_contract": (
            "A pair must satisfy F_a(|a-b|) >= (1 + epsilon*exp(alpha*n))*m for the same "
            "near-peak witness, where epsilon is its nonnegative heat-kernel deficit ratio."
        ),
        "limitations": (
            "This is a directed geometric and dyadic-stratum certificate. It does not verify "
            "the near-peak hypothesis, enumerate the witness set, sum all dyadic strata, or give "
            "an unrestricted weak-type bound. R267's entropy and all-stratum formulations retain "
            "their stated scope and absolute constants."
        ),
    }
    return show(result), 0


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certificate(read_case(examples / "ball-high-external-pair-positive.json"))
    alpha = Q(3)
    lower = sqrt_lower(1 + 2 * alpha, 80)
    upper = sqrt_upper(1 + 2 * alpha, 80)
    root_enclosure = lower * lower <= 1 + 2 * alpha <= upper * upper
    even_power = half_power_upper(Q(7, 11), 2, 20) == Q(7, 11)
    try:
        certificate(read_case(examples / "ball-high-external-pair-alpha-rejected.json"))
    except ValueError as exc:
        rejected = "alpha must lie strictly between 0 and 4" in str(exc)
    else:
        rejected = False
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_code,
        "J_upper_less_than_one": Q(positive["J_upper"]) < 1,
        "root_enclosure_checked": root_enclosure,
        "even_dimension_power_exact": even_power,
        "alpha_boundary_rejected": rejected,
        "all_checks_passed": (
            positive_code == 0
            and Q(positive["J_upper"]) < 1
            and root_enclosure
            and even_power
            and rejected
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="R267 exact dyadic-pair JSON")
    group.add_argument("--self-test", action="store_true", help="run exact fixture checks")
    args = parser.parse_args()
    try:
        if args.self_test:
            result = self_test()
            code = 0 if result["all_checks_passed"] else 1
        else:
            result, code = certificate(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
