#!/usr/bin/env python3
"""Compile and recover finite log-free Guillera--Sondow polynomial kernels.

For the monomial e_n(t)=t^(n-1), the logarithm in the elementary
Guillera--Sondow identity is log n.  This program gives an exact triangular
basis for the rational kernel of that finite log map.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from guillera_sondow_positive_kernel import factor, harmonic, original_linear_form, stringify


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, label: str) -> Q:
    if type(value) is int:
        return Q(value)
    if isinstance(value, str):
        try:
            return Q(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{label} must be an integer or rational string") from error
    raise ValueError(f"{label} must be an integer or rational string")


def integer(value: Any, label: str, minimum: int) -> int:
    if type(value) is not int or value < minimum:
        raise ValueError(f"{label} must be an integer at least {minimum}")
    return value


def is_prime(index: int) -> bool:
    return index >= 2 and len(factor(index)) == 1 and next(iter(factor(index).values())) == 1


def permitted_indices(limit: int) -> list[int]:
    return [1, *(index for index in range(4, limit + 1) if not is_prime(index))]


def parse_coordinates(raw: Any, limit: int) -> dict[int, Q]:
    if not isinstance(raw, dict) or not raw:
        raise ValueError("kernel_coordinates must be a nonempty object")
    allowed = set(permitted_indices(limit))
    coordinates: dict[int, Q] = {}
    for key, value in raw.items():
        try:
            index = int(key)
        except (TypeError, ValueError) as error:
            raise ValueError("kernel coordinate keys must be decimal indices") from error
        if str(index) != key or index not in allowed:
            raise ValueError("kernel coordinates may use index 1 and composite indices through max_log_argument")
        coefficient = rational(value, f"kernel_coordinates[{key}]")
        if coefficient:
            coordinates[index] = coefficient
    if not coordinates:
        raise ValueError("kernel_coordinates must contain a nonzero coefficient")
    return coordinates


def basis_vector(index: int, limit: int) -> list[Q]:
    """Return b_1=e_1 or b_n=e_n-sum_p v_p(n)e_p for composite n."""
    if index not in set(permitted_indices(limit)):
        raise ValueError("basis index is not permitted")
    vector = [Q()] * limit
    vector[index - 1] = Q(1)
    if index > 1:
        for prime, exponent in factor(index).items():
            vector[prime - 1] -= exponent
    return vector


def compile_coordinates(coordinates: dict[int, Q], limit: int) -> list[Q]:
    coefficients = [Q()] * limit
    for index, coefficient in coordinates.items():
        vector = basis_vector(index, limit)
        for position, value in enumerate(vector):
            coefficients[position] += coefficient * value
    return coefficients


def parse_power(raw: Any) -> list[Q]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("power_coefficients must be a nonempty list")
    return [rational(value, f"power_coefficients[{index}]") for index, value in enumerate(raw)]


def log_coefficients(coefficients: list[Q]) -> dict[int, Q]:
    result: dict[int, Q] = {}
    for index, coefficient in enumerate(coefficients, start=1):
        if coefficient:
            for prime, exponent in factor(index).items():
                result[prime] = result.get(prime, Q()) + coefficient * exponent
                if result[prime] == 0:
                    del result[prime]
    return result


def decompile_power(coefficients: list[Q]) -> tuple[dict[int, Q], list[Q]]:
    """Recover triangular coordinates, then return their exact reconstruction."""
    limit = len(coefficients)
    coordinates: dict[int, Q] = {}
    if coefficients[0]:
        coordinates[1] = coefficients[0]
    for index in range(4, limit + 1):
        if not is_prime(index) and coefficients[index - 1]:
            coordinates[index] = coefficients[index - 1]
    return coordinates, compile_coordinates(coordinates, limit)


def gamma_form(coefficients: list[Q]) -> dict[str, object]:
    endpoint = sum(coefficients, Q())
    harmonic_shift = -sum((coefficient * harmonic(index) for index, coefficient in enumerate(coefficients)), Q())
    if endpoint == 0:
        return {"gamma_coefficient": "0", "harmonic_rational_shift": text(harmonic_shift),
                "reduced_gamma_form_available": False,
                "reason": "P(1)=0, so the integral has no gamma coefficient"}
    shift = -harmonic_shift / endpoint
    return {"gamma_coefficient": text(endpoint), "harmonic_rational_shift": text(harmonic_shift),
            "reduced_gamma_form_available": True,
            "expression": f"gamma {'-' if shift >= 0 else '+'} {text(abs(shift))}",
            "integer_form": f"{shift.denominator}*gamma {'-' if shift >= 0 else '+'} {abs(shift.numerator)}",
            "p": text(shift.numerator), "q": str(shift.denominator)}


def certificate(raw: dict[str, Any]) -> dict[str, object]:
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    operation = raw.get("operation")
    if operation == "compile":
        if set(raw) != {"operation", "max_log_argument", "kernel_coordinates"}:
            raise ValueError("compile input has operation, max_log_argument and kernel_coordinates")
        limit = integer(raw["max_log_argument"], "max_log_argument", 1)
        coordinates = parse_coordinates(raw["kernel_coordinates"], limit)
        coefficients = compile_coordinates(coordinates, limit)
        status = "verified-log-free-kernel"
    elif operation == "decompile":
        if set(raw) != {"operation", "power_coefficients"}:
            raise ValueError("decompile input has operation and power_coefficients")
        coefficients = parse_power(raw["power_coefficients"])
        limit = len(coefficients)
        coordinates, reconstruction = decompile_power(coefficients)
        residual = log_coefficients(coefficients)
        status = "verified-log-free-kernel" if not residual and reconstruction == coefficients else "rejected-not-log-free"
        if status != "verified-log-free-kernel":
            return {"status": status, "operation": operation, "max_log_argument": limit,
                    "power_coefficients": [text(value) for value in coefficients],
                    "residual_log_prime_coefficients": stringify(residual),
                    "triangular_reconstruction_matches": reconstruction == coefficients,
                    "claim_scope": "exact finite log-map kernel check only"}
    else:
        raise ValueError("operation must be compile or decompile")

    residual = log_coefficients(coefficients)
    if residual:
        raise ArithmeticError("the triangular log-free construction left a prime logarithm")
    source_endpoint, source_shift, source_logs = original_linear_form(coefficients)
    form = gamma_form(coefficients)
    if Q(source_endpoint) != sum(coefficients, Q()) or source_shift != Q(form["harmonic_rational_shift"]):
        raise ArithmeticError("independent Guillera--Sondow linear-form calculation disagrees")
    if source_logs:
        raise ArithmeticError("the source linear-form calculation retained logarithms")
    return {"status": status, "operation": operation, "max_log_argument": limit,
            "kernel_basis": "b_1=1; b_n=t^(n-1)-sum_{p prime} v_p(n)t^(p-1) for composite n",
            "permitted_coordinate_indices": permitted_indices(limit),
            "kernel_coordinates": {str(index): text(value) for index, value in sorted(coordinates.items())},
            "power_coefficients": [text(value) for value in coefficients],
            "residual_log_prime_coefficients": {}, "original_log_terms_cancel": True,
            "triangular_reconstruction_matches": True, "gamma_linear_form": form,
            "claim_scope": "finite exact compiler for the rational kernel of the displayed logarithm map; it supplies neither positivity nor an irrationality proof"}


def self_test() -> dict[str, object]:
    raw = {"operation": "compile", "max_log_argument": 12,
           "kernel_coordinates": {"1": "1", "4": "2", "6": "-1", "12": "3"}}
    compiled = certificate(raw)
    recovered = certificate({"operation": "decompile", "power_coefficients": compiled["power_coefficients"]})
    rejected = certificate({"operation": "decompile", "power_coefficients": ["0", "0", "0", "1"]})
    return {"status": "self-test", "compiled_status": compiled["status"],
            "recovered_status": recovered["status"], "rejected_status": rejected["status"],
            "power_round_trip": compiled["power_coefficients"] == recovered["power_coefficients"],
            "all_checks_passed": compiled["status"] == recovered["status"] == "verified-log-free-kernel"
                                 and rejected["status"] == "rejected-not-log-free"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8")) if args.input else None
        result = self_test() if args.self_test else certificate(raw)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] in {"verified-log-free-kernel", "self-test"} and result.get("all_checks_passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
