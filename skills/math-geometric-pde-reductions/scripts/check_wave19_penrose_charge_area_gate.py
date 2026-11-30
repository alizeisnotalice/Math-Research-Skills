#!/usr/bin/env python3
"""Exact gate for the *numerical* charged Penrose area-radius interface.

This is deliberately only an algebra/normalization checker.  It neither checks
the dominant energy condition, flux conservation, trapping, nor proves a
Penrose inequality.  Its source theorems make those geometric hypotheses
essential.  The gate accepts an already supplied rational triple (m, q, x),
where x is the area-power radius: r_A in spatial dimension 3 and
X_A=r_A^(n-2) in the higher-dimensional purely-electric theorem.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

import sympy as sp


def fraction(value: str | int | Fraction) -> Fraction:
    """Parse an exact integer, decimal, or a/b rational."""
    return value if isinstance(value, Fraction) else Fraction(str(value))


def certify(m: Fraction, q: Fraction, x: Fraction) -> dict[str, Any]:
    """Return the exact branch and the conclusion valid for that branch."""
    if m < 0 or q < 0 or x <= 0:
        raise ValueError("require m >= 0, q >= 0, and x > 0")

    if x <= q:
        return {
            "branch": "charge_threshold",
            "required_bound": q,
            "satisfied": m >= q,
            "equivalent_cross_product": None,
            "warning": (
                "Below or at x=q, source theorems state only the mass-charge "
                "bound; do not impose the outer-branch polynomial."
            ),
        }

    # x>q is the outer branch.  Avoid floating-point radius or square root.
    numerator = x * x + q * q
    required = numerator / (2 * x)
    return {
        "branch": "outer_area",
        "required_bound": required,
        "satisfied": 2 * m * x >= numerator,
        "equivalent_cross_product": {
            "left": 2 * m * x,
            "right": numerator,
        },
        "warning": (
            "This checks only a supplied finite numerical certificate; it does "
            "not supply the full-cut/area, Maxwell flux, or geometric hypotheses."
        ),
    }


def render(value: Any) -> Any:
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    return value


def symbolic_identity_check() -> None:
    """Independently verify the outer-branch factorization with SymPy."""
    m, q, x = sp.symbols("m q x", positive=True)
    assert sp.factor(2 * m * x - x**2 - q**2) == -(-2 * m * x + q**2 + x**2)
    # Equality m=(x+q^2/x)/2 gives the RN/Tangherlini root identity.
    m_eq = (x + q**2 / x) / 2
    assert sp.factor(m_eq**2 - q**2 - (x - m_eq) ** 2) == 0


def self_test() -> None:
    symbolic_identity_check()
    assert certify(Fraction(17, 5), Fraction(3), Fraction(5))["satisfied"]
    assert certify(Fraction(3), Fraction(3), Fraction(3))["branch"] == "charge_threshold"
    below = certify(Fraction(3), Fraction(3), Fraction(2))
    assert below["satisfied"] and below["required_bound"] == 3
    assert not certify(Fraction(10, 3), Fraction(3), Fraction(5))["satisfied"]
    assert certify(Fraction(2), Fraction(0), Fraction(4))["satisfied"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", type=Path, help="JSON with rational strings m, q, x")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("ok: Fraction branch tests and SymPy identity test passed")
    if args.certificate:
        raw = json.loads(args.certificate.read_text())
        result = certify(fraction(raw["m"]), fraction(raw["q"]), fraction(raw["x"]))
        print(json.dumps(render(result), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
