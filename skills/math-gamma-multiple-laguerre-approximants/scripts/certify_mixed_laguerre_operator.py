#!/usr/bin/env python3
"""Certify the finite mixed-Laguerre derivative identity at a positive rational point."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import comb, factorial, gcd, lcm


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def harmonic(index: int) -> Fraction:
    return sum((Fraction(1, term) for term in range(1, index + 1)), Fraction())


def input_fraction(value: str) -> Fraction:
    result = Fraction(value)
    if result <= 0:
        raise ValueError("x must be a positive exact rational")
    return result


def source_coefficients(n: int) -> tuple[list[Fraction], list[Fraction]]:
    """The L(I)_{n;1}, L(I)_{n;2} coefficients in Proposition 2.2."""
    first = []
    second = []
    for k in range(n + 1):
        coefficient = Fraction(comb(n, k) ** 2, factorial(k))
        first.append(coefficient * (3 * harmonic(k) - 2 * harmonic(n - k)))
        second.append(coefficient)
    return first, second


def transformed_coefficients(n: int) -> tuple[list[Fraction], list[Fraction], list[Fraction]]:
    """The F(I) coefficients in Proposition 2.5 and its differentiated pieces."""
    base_first, base_second = source_coefficients(n)
    first, second, correction = [], [], []
    for k, (left, right) in enumerate(zip(base_first, base_second)):
        binomial = comb(n + k, n)
        log_correction = sum(
            (Fraction((-1) ** exponent * comb(n + k, n - exponent), exponent)
             for exponent in range(1, n + 1)),
            Fraction(),
        )
        first.append(left * binomial + right * log_correction)
        second.append(right * binomial)
        correction.append(log_correction)
    return first, second, correction


def evaluate(coefficients: list[Fraction], point: Fraction) -> Fraction:
    return sum((coefficient * point ** exponent for exponent, coefficient in enumerate(coefficients)), Fraction())


def certificate(n: int, point: Fraction) -> dict:
    if n < 1:
        raise ValueError("n must be positive")
    base_first, base_second = source_coefficients(n)
    first, second, corrections = transformed_coefficients(n)
    for k in range(n + 1):
        derivative_binomial = Fraction(factorial(n + k), factorial(n) * factorial(k))
        if second[k] != base_second[k] * derivative_binomial:
            raise ArithmeticError("coefficient mismatch in the differentiated logarithmic term")
        if first[k] != base_first[k] * derivative_binomial + base_second[k] * corrections[k]:
            raise ArithmeticError("coefficient mismatch in the finite log correction")

    left = evaluate(first, point)
    right = evaluate(second, point)
    if right <= 0:
        raise ArithmeticError("positive point produced a nonpositive denominator")
    denominator = factorial(n) * lcm(*range(1, n + 1))
    common_scale = denominator * point.denominator ** n
    numerator = common_scale * left
    denominator_value = common_scale * right
    if numerator.denominator != 1 or denominator_value.denominator != 1:
        raise ArithmeticError("Proposition 2.6 rational-evaluation normalization failed")
    common_divisor = gcd(numerator.numerator, denominator_value.numerator)
    return {
        "status": "accepted",
        "scope": "finite Proposition 2.2/2.5 derivative and Proposition 2.6 rational-evaluation normalization only",
        "n": n,
        "x": show(point),
        "operator_coefficient_identities": True,
        "finite_log_corrections": [show(value) for value in corrections],
        "F1_at_x": show(left),
        "F2_at_x": show(right),
        "common_integer_scale": show(common_scale),
        "integer_linear_form": {
            "P": str(numerator.numerator),
            "Q": str(denominator_value.numerator),
            "gcd": str(common_divisor),
            "reduced_P": str(numerator.numerator // common_divisor),
            "reduced_Q": str(denominator_value.numerator // common_divisor),
            "relation": "P-Q*(gamma+log(x)) is the scaled finite mixed-Laguerre form",
        },
        "irrationality_claim": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", required=True, type=int)
    parser.add_argument("--x", required=True, type=input_fraction)
    arguments = parser.parse_args()
    try:
        print(json.dumps(certificate(arguments.n, arguments.x), indent=2))
    except (ArithmeticError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
