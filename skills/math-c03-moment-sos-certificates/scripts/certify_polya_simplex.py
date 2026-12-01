#!/usr/bin/env python3
"""Exact Pólya coefficient certificate on the standard simplex.

The input is a rational homogeneous form f and an integer N.  The checker
expands (x_1 + ... + x_n)^N f with Fraction arithmetic and enumerates *every*
monomial of the resulting total degree.  Thus a coefficient cancelled from
the sparse expansion is checked as an implicit zero, rather than silently
being omitted.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any


def integer(value: object, label: str, *, minimum: int = 0) -> int:
    if isinstance(value, bool):
        raise ValueError(f"{label} must be an integer")
    try:
        result = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must be an integer") from exc
    if str(result) != str(value) or result < minimum:
        raise ValueError(f"{label} must be an integer >= {minimum}")
    return result


def rational(value: object, label: str) -> Fraction:
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{label} must be an exact rational string or integer")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} must be an exact rational string or integer") from exc


@lru_cache(maxsize=None)
def multiindices(total: int, variables: int) -> tuple[tuple[int, ...], ...]:
    if variables == 1:
        return ((total,),)
    return tuple(
        (first,) + tail
        for first in range(total + 1)
        for tail in multiindices(total - first, variables - 1)
    )


@lru_cache(maxsize=None)
def multinomial(total: int, exponent: tuple[int, ...]) -> int:
    result = math.factorial(total)
    for item in exponent:
        result //= math.factorial(item)
    return result


def serialise(coefficient: Fraction) -> str:
    return str(coefficient.numerator) if coefficient.denominator == 1 else str(coefficient)


def coefficient_array(exponent: tuple[int, ...], coefficient: Fraction) -> dict[str, object]:
    return {"exponents": list(exponent), "coefficient": serialise(coefficient)}


def parse_form(payload: dict[str, object]) -> tuple[int, int, dict[tuple[int, ...], Fraction]]:
    variables = integer(payload.get("variables"), "variables", minimum=1)
    raw_terms = payload.get("terms")
    if not isinstance(raw_terms, list) or not raw_terms:
        raise ValueError("terms must be a nonempty array")
    form: defaultdict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    degree: int | None = None
    for index, term in enumerate(raw_terms):
        if not isinstance(term, dict):
            raise ValueError(f"terms[{index}] must be an object")
        exponents = term.get("exponents")
        if not isinstance(exponents, list) or len(exponents) != variables:
            raise ValueError(f"terms[{index}].exponents must have length variables")
        exponent = tuple(integer(item, f"terms[{index}].exponents[{j}]") for j, item in enumerate(exponents))
        coefficient = rational(term.get("coefficient"), f"terms[{index}].coefficient")
        if coefficient == 0:
            continue
        term_degree = sum(exponent)
        if degree is None:
            degree = term_degree
        elif term_degree != degree:
            raise ValueError("the supplied form is not homogeneous")
        form[exponent] += coefficient
    form = defaultdict(Fraction, {key: value for key, value in form.items() if value})
    if not form or degree is None:
        raise ValueError("the supplied form is identically zero")
    return variables, degree, dict(form)


def expand_sum_power_times_form(
    form: dict[tuple[int, ...], Fraction], variables: int, multiplier: int
) -> dict[tuple[int, ...], Fraction]:
    result: defaultdict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    for beta in multiindices(multiplier, variables):
        scale = multinomial(multiplier, beta)
        for alpha, coefficient in form.items():
            result[tuple(left + right for left, right in zip(alpha, beta))] += scale * coefficient
    return {key: value for key, value in result.items() if value}


def full_coefficient_check(
    expanded: dict[tuple[int, ...], Fraction], variables: int, degree: int, strict: bool
) -> dict[str, object]:
    support = multiindices(degree, variables)
    values = [(exponent, expanded.get(exponent, Fraction())) for exponent in support]
    failing = [(exponent, coefficient) for exponent, coefficient in values if coefficient <= 0] if strict else [
        (exponent, coefficient) for exponent, coefficient in values if coefficient < 0
    ]
    minimum = min(coefficient for _, coefficient in values)
    minimum_terms = [
        coefficient_array(exponent, coefficient)
        for exponent, coefficient in values
        if coefficient == minimum
    ]
    return {
        "checked_coefficients": len(values),
        "positive_coefficients": sum(coefficient > 0 for _, coefficient in values),
        "zero_coefficients": sum(coefficient == 0 for _, coefficient in values),
        "negative_coefficients": sum(coefficient < 0 for _, coefficient in values),
        "minimum_coefficient": serialise(minimum),
        "minimum_coefficient_monomials": minimum_terms,
        "failing_coefficients": [coefficient_array(exponent, coefficient) for exponent, coefficient in failing],
        "passed": not failing,
    }


def lower_bound_certificate(
    raw: object, form: dict[tuple[int, ...], Fraction], variables: int, degree: int
) -> tuple[dict[str, object], Fraction]:
    if not isinstance(raw, dict):
        raise ValueError("lower_bound_certificate must be an object")
    lam = rational(raw.get("lambda"), "lower_bound_certificate.lambda")
    if lam <= 0:
        raise ValueError("lower_bound_certificate.lambda must be strictly positive")
    multiplier = integer(raw.get("multiplier_exponent"), "lower_bound_certificate.multiplier_exponent")
    shifted: defaultdict[tuple[int, ...], Fraction] = defaultdict(Fraction, form)
    for exponent in multiindices(degree, variables):
        shifted[exponent] -= lam * multinomial(degree, exponent)
    expanded = expand_sum_power_times_form(dict(shifted), variables, multiplier)
    check = full_coefficient_check(expanded, variables, degree + multiplier, strict=False)
    return {
        "lambda": serialise(lam),
        "multiplier_exponent": multiplier,
        "coefficient_requirement": "nonnegative",
        "certificate_check": check,
        "certifies": "f(x) >= lambda for x_i >= 0 and sum_i x_i = 1" if bool(check["passed"]) else None,
    }, lam


def powers_reznick_bound(
    form: dict[tuple[int, ...], Fraction], degree: int, lam: Fraction
) -> dict[str, object]:
    """Calculate the stated published bound after an exact lambda certificate."""
    if degree < 1:
        raise ValueError("powers_reznick_bound requires a form of positive degree")
    normalized_l = max(abs(coefficient) / multinomial(degree, exponent) for exponent, coefficient in form.items())
    raw_threshold = Fraction(degree * (degree - 1), 2) * normalized_l / lam - degree
    least_multiplier = max(0, raw_threshold.numerator // raw_threshold.denominator + 1)
    return {
        "normalized_coefficient_L": serialise(normalized_l),
        "strict_threshold_N_greater_than": serialise(raw_threshold),
        "least_nonnegative_integer_N": least_multiplier,
        "formula": "N > d(d-1)L/(2 lambda)-d",
        "scope": "published homogeneous-simplex sufficient bound; lambda is accepted only because the supplied exact lower_bound_certificate passed",
    }


def verify(payload: dict[str, object]) -> dict[str, object]:
    variables, degree, form = parse_form(payload)
    multiplier = integer(payload.get("multiplier_exponent"), "multiplier_exponent")
    requirement = payload.get("coefficient_requirement", "strict_positive")
    if requirement not in {"strict_positive", "nonnegative"}:
        raise ValueError("coefficient_requirement must be strict_positive or nonnegative")
    strict = requirement == "strict_positive"
    expanded = expand_sum_power_times_form(form, variables, multiplier)
    check = full_coefficient_check(expanded, variables, degree + multiplier, strict)
    result: dict[str, Any] = {
        "status": "verified-polya-simplex-coefficients" if bool(check["passed"]) else "rejected-polya-simplex-coefficients",
        "variables": variables,
        "form_degree": degree,
        "multiplier_exponent": multiplier,
        "expanded_degree": degree + multiplier,
        "coefficient_requirement": requirement,
        "coefficient_check": check,
        "certifies": "(sum_i x_i)^N f has the requested coefficient sign on the nonnegative orthant" if bool(check["passed"]) else None,
        "scope": "finite exact certificate only; it neither searches for N nor solves a positivity optimization problem. The optional published L/lambda bound is reported only when explicitly requested.",
    }
    lower_certificate: dict[str, object] | None = None
    lam: Fraction | None = None
    if "lower_bound_certificate" in payload:
        lower_certificate, lam = lower_bound_certificate(
            payload["lower_bound_certificate"], form, variables, degree
        )
        result["lower_bound_certificate"] = lower_certificate
    bound_requested = payload.get("powers_reznick_bound", False)
    if not isinstance(bound_requested, bool):
        raise ValueError("powers_reznick_bound must be a boolean")
    if bound_requested:
        if lam is None:
            raise ValueError("powers_reznick_bound requires a passing lower_bound_certificate")
        if not bool(lower_certificate["certificate_check"]["passed"]):
            result["status"] = "rejected-lower-bound-certificate"
            result["certifies"] = None
        else:
            result["powers_reznick_bound"] = powers_reznick_bound(form, degree, lam)
    elif lower_certificate is not None and not bool(lower_certificate["certificate_check"]["passed"]):
        result["status"] = "rejected-lower-bound-certificate"
        result["certifies"] = None
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON rational homogeneous-form certificate")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = verify(payload)
        print(json.dumps(result, sort_keys=True))
        return 0 if str(result["status"]).startswith("verified-") else 1
    except (OSError, ValueError, json.JSONDecodeError, ZeroDivisionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
