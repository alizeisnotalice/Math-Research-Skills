#!/usr/bin/env python3
"""Certify finite Guillera--Sondow positive-kernel gamma linear forms.

The input gives a polynomial P(t) which is nonnegative on [0,1]. The
certificate expands the positive integral with t=xy in the Guillera--Sondow
kernel and replaces gamma by a finite Hasse sum with a directed remainder.
It reports every remaining logarithm as exact prime exponents.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def factor(value: int) -> dict[int, int]:
    """Return the prime factorization of a positive integer."""
    if type(value) is not int or value < 1:
        raise ValueError("a logarithm argument must be a positive integer")
    result: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


def add_logs(target: dict[int, Q], source: dict[int, Q], multiplier: Q = Q(1)) -> None:
    for prime, exponent in source.items():
        target[prime] = target.get(prime, Q()) + multiplier * exponent
        if target[prime] == 0:
            del target[prime]


def harmonic(index: int) -> Q:
    return sum((Q(1, value) for value in range(1, index + 1)), Q())


def power_coefficients(raw: dict[str, Any]) -> tuple[list[int], str]:
    basis = raw.get("basis")
    coefficients = raw.get("coefficients")
    if basis not in {"power", "bernstein"}:
        raise ValueError("basis must be power or bernstein")
    if not isinstance(coefficients, list) or not coefficients:
        raise ValueError("coefficients must be a nonempty list of nonnegative integers")
    if any(type(value) is not int or value < 0 for value in coefficients):
        raise ValueError("coefficients must be nonnegative integers")
    if basis == "power":
        if not any(coefficients):
            raise ValueError("the polynomial must have a nonzero coefficient")
        return coefficients, "nonnegative-power-coefficients"

    degree = len(coefficients) - 1
    if coefficients[-1] == 0:
        raise ValueError("the final Bernstein coefficient must be positive to retain gamma")
    expanded = [0] * (degree + 1)
    for index, value in enumerate(coefficients):
        for extra in range(degree - index + 1):
            expanded[index + extra] += value * comb(degree, index) * comb(degree - index, extra) * (-1) ** extra
    return expanded, "nonnegative-Bernstein-coefficients"


def polynomial_mass(raw: dict[str, Any], coefficients: list[int]) -> Q:
    """Return the exact integral of the certified nonnegative polynomial."""
    if raw["basis"] == "bernstein":
        degree = len(raw["coefficients"]) - 1
        return Q(sum(raw["coefficients"]), degree + 1)
    return sum((Q(value, index + 1) for index, value in enumerate(coefficients)), Q())


def original_linear_form(coefficients: list[int]) -> tuple[int, Q, dict[int, Q]]:
    """Return C, harmonic shift, and prime exponents of the original logs."""
    endpoint = sum(coefficients)
    shift = Q()
    logs: dict[int, Q] = {}
    for power, coefficient in enumerate(coefficients):
        if coefficient:
            shift -= coefficient * harmonic(power)
            add_logs(logs, factor(power + 1), Q(coefficient))
    return endpoint, shift, logs


def stringify(logs: dict[int, Q]) -> dict[str, str]:
    return {str(prime): str(logs[prime]) for prime in sorted(logs)}


def hasse_rows(terms: int) -> tuple[list[dict[str, Any]], dict[int, Q]]:
    rows: list[dict[str, Any]] = []
    combined: dict[int, Q] = {}
    for index in range(1, terms + 1):
        logs: dict[int, Q] = {}
        for inner in range(1, index + 1):
            add_logs(logs, factor(inner + 1), Q((-1) ** (inner + 1) * comb(index, inner), index + 1))
        add_logs(combined, logs)
        rows.append({"n": index, "hasse_log_prime_coefficients": stringify(logs)})
    return rows, combined


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    """Return the exact finite Hasse positive-kernel certificate."""
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    terms = raw.get("hasse_terms")
    if type(terms) is not int or not 1 <= terms <= 10000:
        raise ValueError("hasse_terms must be an integer from 1 through 10000")
    coefficients, positivity = power_coefficients(raw)
    gamma_coefficient, harmonic_shift, limiting_logs = original_linear_form(coefficients)
    if gamma_coefficient <= 0:
        raise ValueError("the polynomial must have positive value at t=1")

    mass = polynomial_mass(raw, coefficients)
    if mass <= 0:
        raise ArithmeticError("the certified nonnegative polynomial has nonpositive mass")
    rows, hasse_logs = hasse_rows(terms)
    finite_logs = dict(limiting_logs)
    add_logs(finite_logs, hasse_logs, Q(gamma_coefficient))
    logs_cancel = not finite_logs
    result = {
        "basis": raw["basis"],
        "positivity_certificate": positivity,
        "power_coefficients": coefficients,
        "kernel_strictly_positive_almost_everywhere": True,
        "gamma_coefficient": gamma_coefficient,
        "kernel_identity": "I(P)=C*gamma + sum_j c_j*(log(j+1)-H_j)",
        "harmonic_rational_shift": str(harmonic_shift),
        "limiting_log_prime_coefficients": stringify(limiting_logs),
        "original_log_terms_cancel": not limiting_logs,
        "polynomial_integral": str(mass),
        "strict_integral_interval": [str(mass / 2), str(mass)],
        "hasse_terms": terms,
        "hasse_rows": rows,
        "finite_certificate_log_prime_coefficients": stringify(finite_logs),
        "residual_log_terms_cancel": logs_cancel,
        "strict_positive_remainder_interval": ["0", str(Q(gamma_coefficient, terms + 1))],
        "claim_scope": "finite positive-integral and Hasse-tail certificate only",
    }
    if not limiting_logs:
        shift = -harmonic_shift / gamma_coefficient
        numerator, denominator = shift.numerator, shift.denominator
        result["reduced_gamma_shift"] = {
            "expression": f"gamma {'-' if numerator >= 0 else '+'} {abs(numerator)}/{denominator}",
            "integer_form": f"{denominator}*gamma {'-' if numerator >= 0 else '+'} {abs(numerator)}",
            "p": str(numerator),
            "q": str(denominator),
            "strict_integer_form_interval": [
                str(denominator * mass / (2 * gamma_coefficient)),
                str(denominator * mass / gamma_coefficient),
            ],
        }
    if raw.get("require_log_cancellation", False) is True:
        result["log_cancellation_required"] = True
        result["log_cancellation_requirement_met"] = logs_cancel
    elif "require_log_cancellation" in raw and raw["require_log_cancellation"] is not False:
        raise ValueError("require_log_cancellation must be Boolean")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        data = json.loads(arguments.input.read_text(encoding="utf-8"))
        result = certificate(data)
        print(json.dumps(result, indent=2, sort_keys=True))
        if result.get("log_cancellation_required") and not result["log_cancellation_requirement_met"]:
            return 1
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
