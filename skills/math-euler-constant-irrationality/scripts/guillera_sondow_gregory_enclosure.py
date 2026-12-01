#!/usr/bin/env python3
"""Enclose a Guillera--Sondow positive polynomial integral by Gregory tails."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import factorial
from pathlib import Path
import sys
from typing import Any

from gregory_series_interval import gregory_coefficients
from guillera_sondow_positive_kernel import original_linear_form, power_coefficients, stringify


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def polynomial_endpoint(raw: dict[str, Any], coefficients: list[int]) -> int:
    """Return P(1), positive under the accepted positivity certificates."""
    return raw["coefficients"][-1] if raw["basis"] == "bernstein" else sum(coefficients)


def moment(raw: dict[str, Any], coefficients: list[int], order: int) -> Q:
    """Return integral_0^1 P(t) (1-t)^order dt by exact beta moments."""
    if raw["basis"] == "power":
        return sum((Q(value * factorial(index) * factorial(order), factorial(index + order + 1))
                    for index, value in enumerate(coefficients)), Q())
    degree = len(raw["coefficients"]) - 1
    result = Q()
    for index, value in enumerate(raw["coefficients"]):
        if value:
            result += Q(value * factorial(degree) * factorial(degree - index + order),
                        factorial(degree - index) * factorial(degree + order + 1))
    return result


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    """Return a rational Gregory enclosure for one positive polynomial kernel."""
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    terms = raw.get("gregory_terms")
    if type(terms) is not int or terms < 1:
        raise ValueError("gregory_terms must be a positive integer")
    coefficients, positivity = power_coefficients(raw)
    endpoint = polynomial_endpoint(raw, coefficients)
    if endpoint <= 0:
        raise ValueError("the polynomial must have positive value at t=1")
    first_moment = moment(raw, coefficients, 0)
    next_moment = moment(raw, coefficients, terms)
    if first_moment <= 0 or next_moment <= 0:
        raise ArithmeticError("the certified nonnegative polynomial has a nonpositive beta moment")

    gregory = gregory_coefficients(terms)
    weights = [abs(gregory[index + 1]) for index in range(terms)]
    lower = sum((weight * moment(raw, coefficients, index) for index, weight in enumerate(weights)), Q())
    tail_mass = Q(1) - sum(weights, Q())
    if tail_mass <= 0:
        raise ArithmeticError("Gregory tail mass must be positive")
    upper = lower + tail_mass * next_moment
    if not lower < upper:
        raise ArithmeticError("directed Gregory enclosure collapsed")
    gamma_coefficient, harmonic_shift, logs = original_linear_form(coefficients)
    if gamma_coefficient != endpoint:
        raise ArithmeticError("the two endpoint computations disagree")
    result: dict[str, Any] = {
        "basis": raw["basis"],
        "positivity_certificate": positivity,
        "power_coefficients": coefficients,
        "kernel_identity": "I(P)=C*gamma + sum_j c_j*(log(j+1)-H_j)",
        "gregory_identity": "w(t)=sum_{j>=0}|G_{j+1}|*(1-t)^j",
        "gamma_coefficient": gamma_coefficient,
        "harmonic_rational_shift": text(harmonic_shift),
        "original_log_prime_coefficients": stringify(logs),
        "original_log_terms_cancel": not logs,
        "gregory_terms": terms,
        "gregory_weights": [text(weight) for weight in weights],
        "gregory_tail_mass": text(tail_mass),
        "zero_order_beta_moment": text(first_moment),
        "tail_beta_moment": text(next_moment),
        "strict_integral_interval": [text(lower), text(upper)],
        "claim_scope": "finite positive-kernel Gregory enclosure only",
    }
    if not logs:
        shift = -harmonic_shift / gamma_coefficient
        numerator, denominator = shift.numerator, shift.denominator
        multiplier = Q(denominator, gamma_coefficient)
        result["reduced_gamma_shift"] = {
            "expression": f"gamma {'-' if numerator >= 0 else '+'} {abs(numerator)}/{denominator}",
            "integer_form": f"{denominator}*gamma {'-' if numerator >= 0 else '+'} {abs(numerator)}",
            "p": str(numerator),
            "q": str(denominator),
            "strict_integer_form_interval": [text(multiplier * lower), text(multiplier * upper)],
        }
    required = raw.get("require_original_log_cancellation", False)
    if type(required) is not bool:
        raise ValueError("require_original_log_cancellation must be Boolean")
    if required:
        result["original_log_cancellation_required"] = True
        result["original_log_cancellation_requirement_met"] = not logs
    return result


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read input JSON: {error}") from error
    if not isinstance(value, dict):
        raise ValueError("input JSON must be an object")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = certificate(read_case(args.input))
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result.get("original_log_cancellation_requirement_met", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
