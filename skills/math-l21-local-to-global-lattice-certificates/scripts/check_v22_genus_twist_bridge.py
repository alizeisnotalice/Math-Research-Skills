#!/usr/bin/env python3
"""Verify the finite bracket selector and negative quadratic twist map."""

import argparse
from fractions import Fraction
import json
from math import gcd, prod
from pathlib import Path
import sys


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be a rational string or integer")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not a rational number") from error


def check(data):
    if not isinstance(data, dict) or set(data) != {"D", "genus_factors", "quadratic_radicand", "point"}:
        raise ValueError("supply D, genus_factors, quadratic_radicand and point")
    D = data["D"]
    if type(D) is not int or D <= 0 or D % 8 != 5:
        raise ValueError("D must be a positive integer congruent to 5 modulo 8")
    factors = data["genus_factors"]
    if not isinstance(factors, list) or len(factors) < 2 or any(type(a) is not int or a <= 1 for a in factors):
        raise ValueError("genus_factors must list at least two integers greater than one")
    if prod(factors) != D or any(gcd(a, b) != 1 for i, a in enumerate(factors) for b in factors[i + 1:]):
        raise ValueError("genus factors must be pairwise coprime with product D")
    residues = [a % 8 for a in factors]
    if residues != [7, 3] + [1] * (len(factors) - 2):
        raise ValueError("the second genus bracket requires residues 7, 3, followed by ones")
    radicand = data["quadratic_radicand"]
    if type(radicand) is not int or radicand != -D:
        raise ValueError("the twist field uses the integer radicand -D")

    raw_point = data["point"]
    if not isinstance(raw_point, dict) or set(raw_point) != {"x", "y"}:
        raise ValueError("point must supply rational x and y")
    X = rational(raw_point["x"], "point.x")
    Y = rational(raw_point["y"], "point.y")
    if Y == 0 or Y**2 != X**3 - D**2 * X:
        raise ValueError("point must be on the twist curve with nonzero y")
    x = -X / D
    y_coefficient = Y / D**2
    if radicand * y_coefficient**2 != x**3 - x:
        raise ArithmeticError("twisting did not preserve the curve equation")
    inverse_X = -D * x
    inverse_Y = -D * radicand * y_coefficient
    if (inverse_X, inverse_Y) != (X, Y):
        raise ArithmeticError("the twist did not return the original point")
    return {
        "status": "verified-genus-bracket-and-twist-coordinates",
        "D": D,
        "selected_factor_residues": residues,
        "quadratic_radicand": radicand,
        "E1_x": str(x),
        "E1_y_sqrt_coefficient": str(y_coefficient),
        "anti_invariant": True,
        "round_trip": {"x": str(inverse_X), "y": str(inverse_Y)},
        "scope": "Finite bracket residue and supplied affine point checks. The genus sum, the squarefree hypothesis of the genus criterion, the isogeny input and existence or rank are external.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text())), sort_keys=True))
    except (OSError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
