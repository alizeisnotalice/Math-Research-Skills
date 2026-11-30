#!/usr/bin/env python3
"""Check the rational contact jet in the affine lift of the infinity Laplacian."""

from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("jet entries must be integers or rational strings")
    return Fraction(value)


def read_row(entries, length):
    if not isinstance(entries, list) or len(entries) != length:
        raise ValueError("invalid jet row size")
    return [rational(entry) for entry in entries]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def contract(direction, matrix):
    return dot(direction, [dot(row, direction) for row in matrix])


def lift_jet(payload):
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    gradient = payload.get("gradient")
    if not isinstance(gradient, list) or len(gradient) < 2:
        raise ValueError("gradient must include at least one horizontal and one vertical coordinate")
    dimension = len(gradient)
    gradient = read_row(gradient, dimension)
    if gradient[-1] != 1:
        raise ValueError("the vertical derivative at contact must be 1")
    entries = payload.get("hessian")
    if not isinstance(entries, list) or len(entries) != dimension:
        raise ValueError("Hessian must be square with the same dimension as the gradient")
    hessian = [read_row(row, dimension) for row in entries]
    if any(hessian[i][j] != hessian[j][i] for i in range(dimension) for j in range(i)):
        raise ValueError("Hessian must be symmetric")
    contact = payload.get("contact")
    if contact not in ("upper", "lower"):
        raise ValueError("contact must be upper or lower")

    p = gradient[:-1]
    horizontal_sq = dot(p, p)
    curvature = contract(gradient, hessian)
    result = {
        "case": "vertical-line" if horizontal_sq == 0 else "affine-slice",
        "lifted_infinity_laplacian": str(curvature),
        "required_contact_sign_matches": curvature >= 0 if contact == "upper" else curvature <= 0,
    }

    supplied = payload.get("affine_slope")
    if horizontal_sq == 0:
        if supplied is not None:
            raise ValueError("affine_slope is available only for a nonzero horizontal gradient")
        return result

    slope = (read_row(supplied, len(p)) if supplied is not None
             else [coordinate / horizontal_sq for coordinate in p])
    if dot(p, slope) != 1:
        raise ValueError("affine_slope must satisfy p dot slope = 1")
    pulled = [
        [hessian[i][j] + hessian[i][-1] * slope[j] + slope[i] * hessian[-1][j]
         + hessian[-1][-1] * slope[i] * slope[j] for j in range(len(p))]
        for i in range(len(p))
    ]
    pulled_curvature = contract(p, pulled)
    if pulled_curvature != curvature:
        raise ArithmeticError("affine pullback equality failed")
    result.update(
        affine_slope=[str(value) for value in slope],
        pulled_hessian=[[str(value) for value in row] for row in pulled],
        pulled_infinity_laplacian=str(pulled_curvature),
    )
    return result


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: check_infty_laplace_lift.py INPUT.json")
    result = lift_jet(json.loads(Path(sys.argv[1]).read_text()))
    print(json.dumps(result, sort_keys=True))
    return 0 if result["required_contact_sign_matches"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, ZeroDivisionError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(2) from error
