#!/usr/bin/env python3
"""Check the fixed-chart polynomial phase identities at a rational basepoint."""

from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path

import sympy as sp


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("rational data must use integers or exact strings")
    number = Fraction(value)
    return sp.Rational(number.numerator, number.denominator)


def certify(data):
    if not isinstance(data, dict) or set(data) != {"monomials", "basepoint"}:
        raise ValueError("input needs monomials and basepoint")
    if not isinstance(data["monomials"], list) or not isinstance(data["basepoint"], list) or len(data["basepoint"]) != 4:
        raise ValueError("expected monomials and a basepoint (t,y1,y2,y3)")
    variables = sp.symbols("t y1 y2 y3")
    t, *y = variables
    point = dict(zip(variables, map(rational, data["basepoint"]), strict=True))
    if point[t] != 0:
        raise ValueError("the fixed chart is anchored at t=0")
    terms = []
    for item in data["monomials"]:
        if not isinstance(item, list) or len(item) != 2 or not isinstance(item[1], list) or len(item[1]) != 4:
            raise ValueError("a monomial is [coefficient, four powers]")
        coefficient, powers = item
        if any(type(power) is not int or power < 0 for power in powers):
            raise ValueError("monomial powers must be nonnegative integers")
        terms.append(rational(coefficient) * sp.prod(v**power for v, power in zip(variables,powers,strict=True)))

    phase = sp.Add(*terms)
    curvature = sp.hessian(sp.diff(phase,t),y)
    time_derivative = curvature.diff(t)
    determinant = curvature.det().expand()
    determinant_at_point = determinant.subs(point)
    anchored = phase.subs(t,0).expand() == 0
    nonsingular = determinant_at_point != 0
    common_scalar = None
    independent_of_direction = False
    if nonsingular:
        index = next(i for i, item in enumerate(curvature) if item.subs(point) != 0)
        pivot = curvature[index]
        derivative = time_derivative[index]
        identities = [sp.expand(left*pivot - right*derivative)
                      for left,right in zip(time_derivative,curvature,strict=True)]
        if all(value == 0 for value in identities):
            common_scalar = sp.cancel(derivative / pivot)
            independent_of_direction = all(sp.cancel(sp.diff(common_scalar, variable)) == 0 for variable in y)
    return {
        "mixed_rank": 3,
        "psi_at_t_zero_is_zero": anchored,
        "determinant_at_basepoint": str(determinant_at_point),
        "common_scalar": None if common_scalar is None else str(common_scalar),
        "scalar_independent_of_direction": independent_of_direction,
        "certified_local_phase": anchored and nonsingular and common_scalar is not None and independent_of_direction,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    args = parser.parse_args()
    try:
        result = certify(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if result["certified_local_phase"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
