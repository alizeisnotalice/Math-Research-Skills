#!/usr/bin/env python3
"""Exact conditional checker for Markov brothers' polynomial derivative bound.

The supplied uniform norm is an external certificate contract: this program
checks its syntax and consequences, but cannot establish that premise from
samples.  It has no relation to the probabilistic Markov tail inequality.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an exact integer or rational literal, not a boolean")
    if isinstance(value, int) or isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{name} is not an exact rational literal") from error
    raise ValueError(f"{name} must be an exact integer or rational literal")


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def polynomial(raw: object) -> list[Fraction]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("polynomial_coefficients_descending must be a nonempty exact-rational list")
    coefficients = [rational(value, "polynomial coefficient") for value in raw]
    while len(coefficients) > 1 and coefficients[0] == 0:
        coefficients.pop(0)
    return coefficients


def derivative(coefficients: list[Fraction], order: int) -> list[Fraction]:
    result = coefficients[:]
    for _ in range(order):
        degree = len(result) - 1
        if degree <= 0:
            return [Fraction(0)]
        result = [coefficient * (degree - index) for index, coefficient in enumerate(result[:-1])]
    return result


def evaluate(coefficients: list[Fraction], point: Fraction) -> Fraction:
    result = Fraction(0)
    for coefficient in coefficients:
        result = result * point + coefficient
    return result


def chebyshev_constant(n: int, k: int) -> Fraction:
    """||T_n^(k)|| on [-1, 1], with 0 <= k <= n."""
    if k == 0:
        return Fraction(1)
    numerator = n * n
    denominator = 1
    for j in range(1, k):
        numerator *= n * n - j * j
        denominator *= 2 * j + 1
    return Fraction(numerator, denominator)


def require_external_uniform_norm(data: dict, left: Fraction, right: Fraction, bound: Fraction) -> dict:
    contract = data.get("uniform_norm_certificate")
    if not isinstance(contract, dict):
        raise ValueError("uniform_norm_certificate must be an external certificate object; probability moments or samples are insufficient")
    kind = contract.get("kind")
    if kind != "external":
        if isinstance(kind, str) and "probability" in kind.lower():
            raise ValueError("the probability Markov inequality cannot certify a polynomial uniform norm")
        raise ValueError("uniform_norm_certificate.kind must be 'external'")
    for key in ("assertion", "reference"):
        value = contract.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"uniform_norm_certificate.{key} must be a nonempty string")
    return {
        "kind": "external",
        "assertion": contract["assertion"],
        "reference": contract["reference"],
        "declared_bound": show(bound),
        "declared_interval": [show(left), show(right)],
        "verification": "not checked by this program",
    }


def certify(data: object) -> dict:
    if not isinstance(data, dict):
        raise ValueError("top-level JSON value must be an object")
    coefficients = polynomial(data.get("polynomial_coefficients_descending"))
    n = data.get("degree_bound")
    k = data.get("derivative_order")
    if type(n) is not int or n < 1:
        raise ValueError("degree_bound must be a positive integer")
    if type(k) is not int or not 0 <= k <= n:
        raise ValueError("derivative_order must be an integer with 0 <= derivative_order <= degree_bound")
    actual_degree = 0 if len(coefficients) == 1 and coefficients[0] == 0 else len(coefficients) - 1
    if actual_degree > n:
        raise ValueError("polynomial degree exceeds degree_bound")
    interval = data.get("interval")
    if not isinstance(interval, list) or len(interval) != 2:
        raise ValueError("interval must be a two-item [left, right] exact-rational list")
    left, right = rational(interval[0], "interval left"), rational(interval[1], "interval right")
    if left >= right:
        raise ValueError("interval must have left < right")
    uniform_bound = rational(data.get("uniform_norm_bound"), "uniform_norm_bound")
    if uniform_bound < 0:
        raise ValueError("uniform_norm_bound must be nonnegative")
    external_contract = require_external_uniform_norm(data, left, right, uniform_bound)

    base_constant = chebyshev_constant(n, k)
    scale = (Fraction(2, 1) / (right - left)) ** k
    derivative_bound = base_constant * scale * uniform_bound
    derivative_coefficients = derivative(coefficients, k)
    result = {
        "status": "CONDITIONAL_CERTIFICATE",
        "scope": "Markov brothers' derivative inequality for this rational polynomial on this finite interval, conditional on the declared external uniform-norm certificate",
        "not_probability_markov_inequality": True,
        "degree_bound": n,
        "actual_polynomial_degree": actual_degree,
        "derivative_order": k,
        "interval": [show(left), show(right)],
        "uniform_norm_bound": show(uniform_bound),
        "uniform_norm_certificate": external_contract,
        "chebyshev_constant_on_minus1_1": show(base_constant),
        "affine_scale": show(scale),
        "derivative_upper_bound": show(derivative_bound),
        "derivative_coefficients_descending": [show(value) for value in derivative_coefficients],
    }
    point_raw = data.get("evaluation_point")
    if point_raw is not None:
        point = rational(point_raw, "evaluation_point")
        if not left <= point <= right:
            raise ValueError("evaluation_point must lie in the closed interval")
        value = evaluate(derivative_coefficients, point)
        result["evaluation"] = {"point": show(point), "derivative_value": show(value), "absolute_value": show(abs(value))}
        if abs(value) > derivative_bound:
            raise ValueError("declared external uniform norm is inconsistent with the exact derivative evaluation and Markov brothers' bound")
    expected = data.get("expected_derivative_upper_bound")
    if expected is not None and rational(expected, "expected_derivative_upper_bound") != derivative_bound:
        raise ValueError("expected_derivative_upper_bound does not match the exact Markov brothers calculation")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input with an external uniform-norm certificate contract")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(certify(data), ensure_ascii=False, indent=2, sort_keys=True))
    except (OSError, TypeError, ValueError, ZeroDivisionError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "REJECT", "reason": str(error)}, ensure_ascii=False))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
