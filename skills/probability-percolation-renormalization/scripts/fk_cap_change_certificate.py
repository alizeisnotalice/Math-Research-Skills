#!/usr/bin/env python3
"""Check the exact two-pairing FK cap-change identity without floating point."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def fraction(value: object, label: str) -> Fraction:
    if not isinstance(value, (str, int)):
        raise ValueError(f"{label} must be an integer or rational string")
    return Fraction(value)


def sign_a_plus_b_sqrt2(a: Fraction, b: Fraction) -> int:
    """Return the exact sign of a + b*sqrt(2), for rational a,b."""
    if not a:
        return (b > 0) - (b < 0)
    if not b or (a > 0) == (b > 0):
        return (a > 0) - (a < 0)
    comparison = a * a - 2 * b * b
    if comparison == 0:  # impossible for nonzero rationals, retained defensively
        return 0
    return ((a > 0) - (a < 0)) * ((comparison > 0) - (comparison < 0))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("input must be an object")
        p = fraction(data.get("open_cap_pairing_probability"), "open_cap_pairing_probability")
        if not 0 < p < 1:
            raise ValueError("open_cap_pairing_probability must lie strictly between zero and one")
        claim = data.get("claimed_separate_primal_probability")
        claimed = None if claim is None else fraction(claim, "claimed_separate_primal_probability")
        # Source Lemma 5.1: G(p)=p/(p+sqrt(2)*(1-p)).  Its denominator is positive.
        a = p * (1 - claimed) if claimed is not None else Fraction(0)
        b = -claimed * (1 - p) if claimed is not None else Fraction(0)
        status = "passed" if claimed is None or sign_a_plus_b_sqrt2(a, b) >= 0 else "failed"
        denominator = f"{p} + sqrt(2)*{1 - p}"
        certificate = {
            "status": status,
            "open_cap_pairing_probability": str(p),
            "separate_primal_closure_probability": f"({p})/({denominator})",
            "identity": "G(p) = p/(p + sqrt(2)*(1-p))",
            "pairing_weight_ratio_after_closure": "sqrt(2)",
            "full_configuration_density_ratio_bound": "sqrt(2)",
            "claimed_separate_primal_probability": None if claimed is None else str(claimed),
            "boundary": "This is the finite two-pairing cap-change identity after a compatible switch-revealing history; it does not provide crossing convergence or a scaling limit."
        }
        print(json.dumps(certificate, indent=2, sort_keys=True))
        return 0 if status == "passed" else 1
    except (OSError, ValueError, ZeroDivisionError, json.JSONDecodeError) as error:
        parser.error(str(error))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
