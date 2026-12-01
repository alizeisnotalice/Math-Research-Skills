#!/usr/bin/env python3
"""Exact finite certificates for Bostan--Chamizo--Sundqvist identity (1).

For rational ``a > b > 0`` and nonnegative integers in ``0..max_n``, this
program verifies in Q[u] the rational change of variables used in the first
proof of identity (1):

  x = b(1-u)/(b+u).

It also records the shared discriminant and coefficient recurrence of the two
generating functions.  This is a finite algebraic certificate for the stated
integral transformation only.  It does not evaluate a logarithmic integral,
prove an irrationality statement, or specialize the identity to Euler's
constant.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

Poly = list[Fraction]  # coefficients in increasing powers of u


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an integer or rational string, not a float/bool")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise ValueError(f"{label} must be an integer or rational string")


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def trim(poly: Poly) -> Poly:
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add(left: Poly, right: Poly) -> Poly:
    answer = [Fraction(0) for _ in range(max(len(left), len(right)))]
    for index, value in enumerate(left):
        answer[index] += value
    for index, value in enumerate(right):
        answer[index] += value
    return trim(answer)


def sub(left: Poly, right: Poly) -> Poly:
    return add(left, [-value for value in right])


def mul(left: Poly, right: Poly) -> Poly:
    answer = [Fraction(0) for _ in range(len(left) + len(right) - 1)]
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i + j] += x * y
    return trim(answer)


def power(base: Poly, exponent: int) -> Poly:
    answer: Poly = [Fraction(1)]
    while exponent:
        if exponent & 1:
            answer = mul(answer, base)
        base = mul(base, base)
        exponent //= 2
    return answer


def scale(factor: Fraction, poly: Poly) -> Poly:
    return trim([factor * coefficient for coefficient in poly])


def coefficient_string(poly: Poly) -> list[str]:
    return [show(value) for value in poly]


def certificate_for_n(a: Fraction, b: Fraction, n: int) -> dict[str, Any]:
    # Each displayed numerator is over b+u before the indicated power.
    x_num = [b, -b]
    one_minus_x_num = [Fraction(0), b + 1]
    x_plus_a_num = [(a + 1) * b, a - b]
    x_plus_b_num = [b * (b + 1)]
    jacobian_num = [b * (b + 1)]
    base_den = [b, Fraction(1)]
    u = [Fraction(0), Fraction(1)]
    one_minus_u = [Fraction(1), Fraction(-1)]

    # LHS after substitution: x^n(1-x)^n |dx/du| /
    # ((x+a)^(n+1)(x+b)^(n+1)).  Keeping numerator and denominator
    # separately makes equality a check in Q[u], rather than sampling points.
    left_num = mul(mul(power(x_num, n), power(one_minus_x_num, n)), jacobian_num)
    left_den = mul(power(base_den, 2 * n + 2), mul(power(x_plus_a_num, n + 1), power(x_plus_b_num, n + 1)))
    # Factors from x+a and x+b each carry (b+u)^(-1), so move their
    # denominators into the numerator of the overall quotient.
    left_num = mul(left_num, power(base_den, 2 * n + 2))
    right_num = mul(power(u, n), power(one_minus_u, n))
    right_den = power(x_plus_a_num, n + 1)
    difference = sub(mul(left_num, right_den), mul(right_num, left_den))

    # The preceding unsimplified quotient has common (b+u) factors on both
    # sides.  Directly form the reduced rational functions as a second check.
    reduced_left_num = scale(
        b**n * (b + 1) ** n * b * (b + 1),
        mul(power(one_minus_u, n), power(u, n)),
    )
    reduced_left_den = scale(
        (b * (b + 1)) ** (n + 1), power(x_plus_a_num, n + 1)
    )
    reduced_difference = sub(mul(reduced_left_num, right_den), mul(right_num, reduced_left_den))
    return {
        "n": n,
        "substitution": {
            "x_numerator": coefficient_string(x_num),
            "common_denominator_b_plus_u": coefficient_string(base_den),
            "one_minus_x_numerator": coefficient_string(one_minus_x_num),
            "x_plus_a_numerator": coefficient_string(x_plus_a_num),
            "x_plus_b_numerator": coefficient_string(x_plus_b_num),
            "absolute_jacobian_numerator": coefficient_string(jacobian_num),
        },
        "reduced_difference_coefficients": coefficient_string(reduced_difference),
        "reduced_identity_exact": reduced_difference == [0],
        "unreduced_cross_product_difference_coefficients": coefficient_string(difference),
        "unreduced_identity_exact": difference == [0],
    }


def audit(document: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    a = rational(document.get("a"), "a")
    b = rational(document.get("b"), "b")
    max_n = document.get("max_n")
    if isinstance(max_n, bool) or not isinstance(max_n, int) or not 0 <= max_n <= 32:
        raise ValueError("max_n must be an integer in [0, 32]")
    if not (a > b > 0):
        return ({
            "scope": "identity (1) requires a > b > 0 and n >= 0",
            "a": show(a), "b": show(b), "max_n": max_n,
            "domain_a_gt_b_gt_zero": False,
            "status": "REJECT",
        }, False)

    rows = [certificate_for_n(a, b, n) for n in range(max_n + 1)]
    c = 2 * a * b + a + b
    d = (a - b) ** 2
    discriminant = [d, -2 * c, Fraction(1)]  # constant through t^2
    all_exact = all(row["reduced_identity_exact"] and row["unreduced_identity_exact"] for row in rows)
    result: dict[str, Any] = {
        "scope": "finite exact Q[u] verification of the rational change of variables in Bostan--Chamizo--Sundqvist identity (1), plus its generating-function algebra; not an integral evaluation or an irrationality proof",
        "source_interface": "Bostan--Chamizo--Sundqvist, On an Integral Identity, identity (1), §1--§2; arXiv:2002.10682v1 / Amer. Math. Monthly 128 (2021), 737--743",
        "a": show(a),
        "b": show(b),
        "max_n": max_n,
        "domain_a_gt_b_gt_zero": True,
        "identity": "integral x^n(1-x)^n/((x+a)(x+b))^(n+1) equals integral u^n(1-u)^n/(((a-b)u+(a+1)b)^(n+1)",
        "change_of_variables": "x=b(1-u)/(b+u), reversing [0,1] with |dx/du|=b(b+1)/(b+u)^2",
        "all_requested_n_exact": all_exact,
        "per_n": rows,
        "generating_function": {
            "P1": "(x+a)(x+b)-t*x*(1-x)",
            "P2": "(a-b)*x+(a+1)*b-t*x*(1-x)",
            "common_discriminant_coefficients_constant_to_t2": coefficient_string(discriminant),
            "common_B_plus_2C": f"{show(c)} - t",
            "coefficient_recurrence": f"{show(d)}*(m+1)*A_(m+1) - {show(c)}*(2*m+1)*A_m + m*A_(m-1) + 2*[m=0] = 0",
            "derivation_scope": "the recurrence is the coefficient form of the common first-order ODE in §3; it is recorded, not used to claim an exact logarithmic initial value",
        },
        "gamma_boundary": "No specialization to Euler's constant gamma, no denominator ledger, and no certified approximation remainder is supplied or inferred here.",
        "status": "PASS" if all_exact else "REJECT",
    }
    return result, all_exact


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    arguments = parser.parse_args()
    try:
        raw = json.loads(arguments.input.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("top-level JSON must be an object")
        result, accepted = audit(raw)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"REJECT: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if accepted else 2


if __name__ == "__main__":
    raise SystemExit(main())
