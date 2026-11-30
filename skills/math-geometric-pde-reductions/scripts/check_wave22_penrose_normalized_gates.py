#!/usr/bin/env python3
"""Exact finite gates for three source-qualified Penrose interfaces (Wave 22).

The input JSON chooses one ``kind``: ``ads_local``, ``kerr_newman``, or
``boundary_graph_area``.  It checks supplied rational numerical data only;
none of the geometrical hypotheses of the three source theorems is inferred.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

import sympy as sp


def fraction(value: str | int | Fraction) -> Fraction:
    """Parse an exact integer, finite decimal, or ``a/b`` rational."""
    return value if isinstance(value, Fraction) else Fraction(str(value))


def ads_local(m: Fraction, x: Fraction) -> dict[str, Any]:
    """Check 4m^2 >= x(1+x)^2, valid only for supplied m>=0 and x>0."""
    if m < 0 or x <= 0:
        raise ValueError("ads_local requires m >= 0 and x = A/(4*pi) > 0")
    left = 4 * m * m
    right = x * (1 + x) ** 2
    return {
        "kind": "ads_local",
        "satisfied": left >= right,
        "normalized_x": x,
        "cross_product": {"left": left, "right": right},
        "warning": "Does not establish the Schwarzschild--AdS background, TT seed, actual small branch, or equality type.",
    }


def kerr_newman(m: Fraction, q: Fraction, j: Fraction, x: Fraction) -> dict[str, Any]:
    """Check the source physical-area branch and its cleared mass inequality."""
    if m < 0 or q < 0 or x <= 0:
        raise ValueError("kerr_newman requires m,q >= 0 and x = A/(4*pi) > 0")
    discriminant = q**4 + 4 * j * j
    branch_left = x * x
    mass_left = 4 * x * m * m
    mass_right = (x + q * q) ** 2 + 4 * j * j
    return {
        "kind": "kerr_newman",
        "satisfied": branch_left >= discriminant and mass_left >= mass_right,
        "physical_area_branch": {"satisfied": branch_left >= discriminant, "left": branch_left, "right": discriminant},
        "mass_inequality": {"satisfied": mass_left >= mass_right, "left": mass_left, "right": mass_right},
        "warning": "Does not establish axisymmetry, electrovacuum constraints, full-cut outer-area minimization, ADM normalization, or rigidity.",
    }


def boundary_graph_area(output_area: Fraction, source_enclosing_area: Fraction, scale: Fraction) -> dict[str, Any]:
    """Check an already justified rational lower area scale from Theorem 2.3."""
    if output_area < 0 or source_enclosing_area <= 0 or not (0 < scale <= 1):
        raise ValueError("boundary_graph_area requires output >= 0, source > 0, and 0 < scale <= 1")
    required = scale * source_enclosing_area
    return {
        "kind": "boundary_graph_area",
        "satisfied": output_area >= required,
        "required_area": required,
        "warning": "scale must already be justified as exp(-4*epsilon) or a valid lower bound; no graph deformation is constructed here.",
    }


def certify(raw: dict[str, Any]) -> dict[str, Any]:
    kind = raw["kind"]
    if kind == "ads_local":
        return ads_local(fraction(raw["m"]), fraction(raw["x"]))
    if kind == "kerr_newman":
        return kerr_newman(fraction(raw["m"]), fraction(raw["q"]), fraction(raw["j"]), fraction(raw["x"]))
    if kind == "boundary_graph_area":
        return boundary_graph_area(fraction(raw["output_area"]), fraction(raw["source_enclosing_area"]), fraction(raw["scale"]))
    raise ValueError(f"unknown kind {kind!r}")


def render(value: Any) -> Any:
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    return value


def symbolic_identity_check() -> None:
    """Independent symbolic normalization checks, separate from Fraction cases."""
    m, q, j, x = sp.symbols("m q j x", positive=True)
    ads_rhs = sp.sqrt(x) * (1 + x) / 2
    assert sp.factor(4 * ads_rhs**2 - x * (1 + x) ** 2) == 0
    kn_rhs = x / 4 + q**2 / 2 + (q**4 + 4 * j**2) / (4 * x)
    assert sp.simplify(4 * x * (m**2 - kn_rhs) - (4 * m**2 * x - (x + q**2) ** 2 - 4 * j**2)) == 0


def self_test() -> None:
    symbolic_identity_check()
    assert ads_local(Fraction(3), Fraction(1))['satisfied']
    assert not ads_local(Fraction(1, 2), Fraction(1))['satisfied']
    kn = kerr_newman(Fraction(5, 2), Fraction(1), Fraction(1), Fraction(3))
    assert kn['satisfied'] and kn['physical_area_branch']['satisfied']
    assert not kerr_newman(Fraction(1), Fraction(1), Fraction(1), Fraction(3))['satisfied']
    assert boundary_graph_area(Fraction(9), Fraction(12), Fraction(3, 4))['satisfied']
    assert not boundary_graph_area(Fraction(8), Fraction(12), Fraction(3, 4))['satisfied']


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", type=Path, help="JSON certificate")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--require-satisfied", action="store_true", help="exit nonzero when the exact gate fails")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("ok: Fraction gates and independent SymPy normalization identities passed")
    if args.certificate:
        result = certify(json.loads(args.certificate.read_text()))
        print(json.dumps(render(result), sort_keys=True, indent=2))
        if args.require_satisfied and not result["satisfied"]:
            raise SystemExit("rejected: supplied finite certificate fails this source-qualified gate")


if __name__ == "__main__":
    main()
