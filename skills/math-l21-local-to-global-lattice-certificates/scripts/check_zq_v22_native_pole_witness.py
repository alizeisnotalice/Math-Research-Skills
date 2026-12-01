#!/usr/bin/env python3
"""Translate supplied rational elliptic-curve points into V22 pole equations."""

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import re
import sys


def rational(value, field):
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str) and re.fullmatch(r"-?\d+(?:/[1-9]\d*)?", value):
        return Fraction(value)
    raise ValueError(f"{field} requires an integer or numerator/denominator string")


def positive_integer(value, field):
    number = rational(value, field)
    if number <= 0 or number.denominator != 1:
        raise ValueError(f"{field} requires a positive integer")
    return number.numerator


def positive_root(value, field):
    if value <= 0:
        raise ValueError(f"{field} must be a positive rational square")
    top, bottom = isqrt(value.numerator), isqrt(value.denominator)
    if top**2 != value.numerator or bottom**2 != value.denominator:
        raise ValueError(f"{field} must be a positive rational square")
    return Fraction(top, bottom)


def point(raw, twist, label):
    if not isinstance(raw, dict) or set(raw) != {"x", "y"}:
        raise ValueError(f"{label} requires x and y")
    x, y = (rational(raw[coordinate], f"{label}.{coordinate}") for coordinate in ("x", "y"))
    if y == 0 or y*y != x**3 - twist**2*x:
        raise ValueError(f"{label} must be on its specified twist with nonzero y")
    return x, y


def certificate(raw):
    if not isinstance(raw, dict) or set(raw) not in ({"d"}, {"d", "n", "k", "point_n", "point_nk"}):
        raise ValueError("supply d alone, or d with n, k, point_n and point_nk")
    d = rational(raw["d"], "d")
    if not 0 < d < 1 or d.denominator % 2 == 0 or d.numerator % 16:
        raise ValueError("d must lie strictly between 0 and 1 with v_2(d) at least 4")
    positive_root(Fraction(d.denominator), "denominator of d")
    unit = d.numerator
    depth = 0
    while unit % 2 == 0:
        unit //= 2
        depth += 1
    if depth % 2 or (unit * pow(d.denominator, -1, 8)) % 8 != 7:
        raise ValueError("d must belong to the square class of 7 over Q_2")
    if set(raw) == {"d"}:
        eta = positive_root(1-d, "1-d")
        e, p, u, v, q = Fraction(1), Fraction(0), eta, eta, Fraction(0)
        branch = "square-complement"
    else:
        n, k = (positive_integer(raw[field], field) for field in ("n", "k"))
        eta = positive_root((1-d)/k, "(1-d)/k")
        x1, y1 = point(raw["point_n"], n, "point_n")
        x2, y2 = point(raw["point_nk"], n*k, "point_nk")
        # Scale from E_(n*k) to E_(n*(1-d)).
        x2, y2 = eta**2*x2, eta**3*y2
        a1 = positive_root(x1/d, "point_n.x/d")
        a2 = positive_root(x2/d, "scaled point_nk.x/d")
        e = Fraction(n)/(d*a1**2)
        p = y1/(d**2*a1**3)
        u = a2/a1
        v = e*(1-d)/u
        q = y2/(d**2*a1**3*u**2)
        branch = "supplied-curve-points"

    residuals = (e**2+d*p**2-1, u*v-e*(1-d), u**2-v**2-d*q**2)
    if any(residuals):
        raise ArithmeticError("constructed witness did not solve the three native pole equations")
    witness = dict(zip(("d", "e", "p", "U", "V", "q"), map(str, (d, e, p, u, v, q)), strict=True))
    return {"status": "certified-native-pole-witness", "branch": branch,
            "witness": witness, "equation_residuals": [str(r) for r in residuals]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.input.read_text()))
    except (ValueError, ArithmeticError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
