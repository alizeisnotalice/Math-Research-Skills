#!/usr/bin/env python3
"""Certify signed polynomial Guillera--Sondow integrals by Gregory tails.

The input polynomial may have rational coefficients in either the power or
Bernstein basis.  Each signed coefficient is split into its positive and
negative parts in that *nonnegative* basis; this makes the omitted Gregory
tail a directed, exact rational enclosure rather than a numerical guess.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import comb, factorial
from pathlib import Path
import sys
from typing import Any

from gregory_series_interval import gregory_coefficients
from guillera_sondow_positive_kernel import original_linear_form, stringify


Q = Fraction


def text(value: Q) -> str:
    """Use one canonical JSON representation for an exact rational."""
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, label: str) -> Q:
    """Accept JSON integers and rational strings, never binary floats."""
    if type(value) is int:
        return Q(value)
    if isinstance(value, str):
        try:
            return Q(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{label} must be an integer or rational string") from error
    raise ValueError(f"{label} must be an integer or rational string (not a float)")


def signed_coefficients(raw: dict[str, Any]) -> tuple[str, list[Q]]:
    basis = raw.get("basis")
    values = raw.get("coefficients")
    if basis not in {"power", "bernstein"}:
        raise ValueError("basis must be power or bernstein")
    if not isinstance(values, list) or not values:
        raise ValueError("coefficients must be a nonempty list of rational values")
    return basis, [rational(value, f"coefficients[{index}]") for index, value in enumerate(values)]


def expand_power(basis: str, coefficients: list[Q]) -> list[Q]:
    """Expand either accepted basis into exact power coefficients."""
    if basis == "power":
        return list(coefficients)
    degree = len(coefficients) - 1
    expanded = [Q() for _ in coefficients]
    for index, value in enumerate(coefficients):
        for extra in range(degree - index + 1):
            expanded[index + extra] += value * comb(degree, index) * comb(degree - index, extra) * (-1) ** extra
    return expanded


def split_signs(coefficients: list[Q]) -> tuple[list[Q], list[Q]]:
    """Return coefficientwise positive and negative parts in the input basis."""
    return ([max(value, Q()) for value in coefficients],
            [max(-value, Q()) for value in coefficients])


def moment(basis: str, coefficients: list[Q], order: int) -> Q:
    """Compute integral P(t)(1-t)^order dt exactly in the displayed basis."""
    if order < 0:
        raise ValueError("moment order must be nonnegative")
    if basis == "power":
        return sum((value * Q(factorial(index) * factorial(order), factorial(index + order + 1))
                    for index, value in enumerate(coefficients)), Q())
    degree = len(coefficients) - 1
    return sum((value * Q(factorial(degree) * factorial(degree - index + order),
                                 factorial(degree - index) * factorial(degree + order + 1))
                for index, value in enumerate(coefficients)), Q())


def interval_text(lower: Q, upper: Q) -> list[str]:
    if lower >= upper:
        raise ArithmeticError("directed Gregory enclosure collapsed")
    return [text(lower), text(upper)]


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    """Return an exact enclosure for a signed Guillera--Sondow polynomial."""
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    terms = raw.get("gregory_terms")
    if type(terms) is not int or terms < 1:
        raise ValueError("gregory_terms must be a positive integer")
    required = raw.get("require_original_log_cancellation", False)
    if type(required) is not bool:
        raise ValueError("require_original_log_cancellation must be Boolean")

    basis, input_coefficients = signed_coefficients(raw)
    power = expand_power(basis, input_coefficients)
    positive, negative = split_signs(input_coefficients)
    is_zero = not any(positive) and not any(negative)
    gamma_coefficient, harmonic_shift, logs = original_linear_form(power)
    endpoint = sum(power, Q())
    if gamma_coefficient != endpoint:
        raise ArithmeticError("power expansion and linear-form endpoints disagree")

    base: dict[str, Any] = {
        "basis": basis,
        "input_coefficients": [text(value) for value in input_coefficients],
        "power_coefficients": [text(value) for value in power],
        "signed_basis_decomposition": {
            "positive_coefficients": [text(value) for value in positive],
            "negative_coefficients": [text(value) for value in negative],
            "basis_functions_nonnegative_on_unit_interval": True,
        },
        "kernel_identity": "I(P)=C*gamma + sum_j c_j*(log(j+1)-H_j)",
        "gregory_identity": "w(t)=sum_{j>=0}|G_{j+1}|*(1-t)^j",
        "tail_method": "-T_N*M_N(P_-) < tail < T_N*M_N(P_+) for nonzero P",
        "gamma_coefficient": text(gamma_coefficient),
        "harmonic_rational_shift": text(harmonic_shift),
        "original_log_prime_coefficients": stringify(logs),
        "original_log_terms_cancel": not logs,
        "gregory_terms": terms,
        "claim_scope": "finite exact signed-kernel Gregory enclosure; not an irrationality proof",
    }
    if required:
        base["original_log_cancellation_required"] = True
        base["original_log_cancellation_requirement_met"] = not logs

    if is_zero:
        base.update({
            "status": "zero-polynomial",
            "integral": "0",
            "integral_interval": ["0", "0"],
            "strict_interval_available": False,
            "reduced_gamma_form_available": False,
        })
        return base

    gregory = gregory_coefficients(terms)
    weights = [abs(gregory[index + 1]) for index in range(terms)]
    tail_mass = Q(1) - sum(weights, Q())
    if tail_mass <= 0:
        raise ArithmeticError("Gregory tail mass must be positive")
    partial = sum((weight * moment(basis, input_coefficients, index)
                   for index, weight in enumerate(weights)), Q())
    positive_tail_moment = moment(basis, positive, terms)
    negative_tail_moment = moment(basis, negative, terms)
    lower = partial - tail_mass * negative_tail_moment
    upper = partial + tail_mass * positive_tail_moment
    result = dict(base)
    result.update({
        "status": "zero-endpoint" if gamma_coefficient == 0 else "signed-kernel-enclosure",
        "gregory_weights": [text(weight) for weight in weights],
        "gregory_tail_mass": text(tail_mass),
        "finite_gregory_partial": text(partial),
        "positive_tail_beta_moment": text(positive_tail_moment),
        "negative_tail_beta_moment": text(negative_tail_moment),
        "strict_integral_interval": interval_text(lower, upper),
        "strict_interval_available": True,
        "tail_bound_justification": "coefficientwise sign split in a nonnegative power/Bernstein basis",
    })
    if gamma_coefficient == 0:
        result["reduced_gamma_form_available"] = False
        result["reduced_gamma_form_reason"] = "C=P(1)=0, so the integral has no gamma coefficient"
        if not logs:
            # Here the defining linear form contains neither gamma nor logs.
            result["exact_integral"] = text(harmonic_shift)
        return result

    result["reduced_gamma_form_available"] = not logs
    if logs:
        result["reduced_gamma_form_reason"] = "original logarithm terms have not cancelled"
        return result

    shift = -harmonic_shift / gamma_coefficient
    numerator, denominator = shift.numerator, shift.denominator
    multiplier = Q(denominator, 1) / gamma_coefficient
    first, second = multiplier * lower, multiplier * upper
    integer_lower, integer_upper = min(first, second), max(first, second)
    if integer_lower >= 0:
        sign = "positive"
    elif integer_upper <= 0:
        sign = "negative"
    else:
        sign = "unresolved"
    result["reduced_gamma_shift"] = {
        "expression": f"gamma {'-' if numerator >= 0 else '+'} {abs(numerator)}/{denominator}",
        "integer_form": f"{denominator}*gamma {'-' if numerator >= 0 else '+'} {abs(numerator)}",
        "p": str(numerator),
        "q": str(denominator),
        "strict_integer_form_interval": interval_text(integer_lower, integer_upper),
        "integer_form_nonzero_certified": sign != "unresolved",
        "integer_form_sign": sign,
        "orientation_accounted_for": "the two scaled endpoints were sorted after multiplication by q/C",
    }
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
