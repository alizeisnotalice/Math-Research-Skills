#!/usr/bin/env python3
"""Exact check of the three zero-profile midpoint variations in (2.9).

For psi(s)=s**n/n!, n=1,2,3, this recomputes the defining integral on
u_w(y)=(w**2-y**2)/2 by a rational binomial expansion.  It does not solve a
nonlinear arc equation or establish a matching domain for a perturbed profile.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction


def rational(value: str) -> Fraction:
    if any(marker in value.lower() for marker in (".", "e")):
        raise argparse.ArgumentTypeError("use an integer or a/b rational, not decimal/scientific notation")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise argparse.ArgumentTypeError(f"invalid rational {value!r}: {error}") from error


def direct_variation(width: Fraction, degree: int) -> Fraction:
    """Evaluate (2w)^-1 integral_-w^w (u_w(y)^degree/degree!) dy exactly."""
    integral = Fraction()
    for power in range(degree + 1):
        coefficient = Fraction(math.comb(degree, power) * (-1) ** power, 2**degree)
        endpoint_integral = Fraction(2, 2 * power + 1) * width ** (2 * power + 1)
        integral += coefficient * width ** (2 * (degree - power)) * endpoint_integral
    return integral / (2 * width * math.factorial(degree))


def source_formula(width: Fraction, degree: int) -> Fraction:
    return Fraction(2**degree * math.factorial(degree), math.factorial(2 * degree + 1)) * width ** (2 * degree)


def source_width_derivative(width: Fraction, degree: int) -> Fraction:
    return Fraction(2 ** (degree + 1) * degree * math.factorial(degree), math.factorial(2 * degree + 1)) * width ** (2 * degree - 1)


def text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=rational, default=Fraction(1), help="positive rational width w (default: 1)")
    parser.add_argument("--degrees", type=int, nargs="+", default=[1, 2, 3], help="a nonempty selection from 1, 2, 3")
    args = parser.parse_args()
    if args.width <= 0:
        parser.error("width must be positive")
    if not args.degrees or any(n not in (1, 2, 3) for n in args.degrees):
        parser.error("degrees must be selected from 1, 2, 3")
    if len(set(args.degrees)) != len(args.degrees):
        parser.error("degrees must be distinct")

    rows = []
    for n in args.degrees:
        direct = direct_variation(args.width, n)
        formula = source_formula(args.width, n)
        derivative = source_width_derivative(args.width, n)
        if direct != formula:
            raise AssertionError(f"direct integral disagrees with (2.9) at degree {n}")
        rows.append({
            "psi": f"s^{n}/{n}!",
            "delta_M_direct_integral": text(direct),
            "delta_M_source_formula": text(formula),
            "partial_w_delta_M_source_formula": text(derivative),
            "exact_match": True,
        })
    print(json.dumps({
        "source": "Two limit cycles for quintic Lienard systems, physical p. 6, equation (2.9)",
        "width": text(args.width),
        "profile": "u_w(y)=(w^2-y^2)/2 on [-w,w]",
        "rows": rows,
        "scope": "exact first variations of the zero-profile midpoint for the three displayed monomial perturbations",
        "not_certified": "a perturbed nonlinear arc, transverse axis extension, a matching interval, zeros of Delta, or any limit-cycle count",
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1) from error
