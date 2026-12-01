#!/usr/bin/env python3
"""Certify the polynomial Lucas congruence at one rational specialization."""

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys

from check_zq_v22_native_pole_witness import rational


def lucas(a, t, b):
    return t*t - (a*a-1)*t*b + (a-1)**2*b*b - 1


def vanishes_mod(value, prime, exponent):
    return value.denominator % prime != 0 and value.numerator % prime**exponent == 0


def certificate(raw):
    fields = ("a", "t", "b", "A", "T", "B")
    if not isinstance(raw, dict) or set(raw) != {"prime", *fields}:
        raise ValueError("supply prime and exact values of a,t,b,A,T,B")
    prime = raw["prime"]
    if (type(prime) is not int or prime < 3
            or any(prime % d == 0 for d in range(2, isqrt(prime) + 1))):
        raise ValueError("prime must be an odd prime")
    a, t, b, A, T, B = (rational(raw[field], field) for field in fields)
    if any(x.denominator != 1 for x in (a, t, b)) or not a:
        raise ValueError("labels a,t,b must be integers and a must be nonzero")

    delta = lucas(a, t, b)
    if vanishes_mod(a, prime, 3):
        branch = "label_multiple"
    else:
        prerequisites = (
            ("scaled scalar error", a*(A-a), 3),
            ("third label error", T-t, 4),
            ("fourth label error", B-b, 4),
            ("approximate Lucas residual", lucas(A, T, B), 4),
        )
        if not all(vanishes_mod(x, prime, 0) for x in (A, T, B)):
            raise ValueError("the three approximate labels must be locally integral")
        for label, value, exponent in prerequisites:
            if not vanishes_mod(value, prime, exponent):
                raise ValueError(f"{label} fails divisibility at exponent {exponent}")
        branch = "scaled_transport"

    if not vanishes_mod(a*delta, prime, 3):
        raise ArithmeticError("the computed scaled residual violates the certified divisibility")
    return {
        "status": "certified-lucas-residual-transport",
        "scope": "one prime and exact rational labels",
        "branch": branch,
        "prime": prime,
        "integer_residual": str(delta),
        "scaled_integer_residual": str(a*delta),
        "certified_divisor": prime**3,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.input.read_text()))
    except (ValueError, OSError, ArithmeticError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
