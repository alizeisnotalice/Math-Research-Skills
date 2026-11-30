#!/usr/bin/env python3
"""Check Equation (4.6) of the cited doubly-warped Ricci-flow source.

This is a pointwise algebra check only.  It does not establish that supplied
numbers arise from a Ricci flow or that any barrier/comparison hypothesis holds.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def Q(value: object, name: str) -> Fraction:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be an integer or rational string") from exc


def fail(message: str) -> int:
    print(json.dumps({"accepted": False, "reason": message}, ensure_ascii=False))
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        p = Q(data["p"], "p")
        q = Q(data["q"], "q")
        if p != 2 or q.denominator != 1 or q < 10:
            return fail("source scope requires p=2 and an integer q>=10")
        ratio = Q(data["phi_over_r"], "phi_over_r")
        z = Q(data["z"], "z")
        f = Q(data["f"], "f")
        r_f_r = Q(data["r_f_r"], "r_f_r")
        r_z_r = Q(data["r_z_r"], "r_z_r")
        observed = Q(data["r2_scalar_curvature"], "r2_scalar_curvature")
        if ratio <= 0 or z < 0:
            return fail("phi_over_r must be positive and z must be nonnegative")
    except (KeyError, json.JSONDecodeError, ValueError) as exc:
        return fail(str(exc))

    predicted = (
        p * (p - 1) / (ratio * ratio)
        + q * (q - 1) * (1 - z)
        - p * z * ((p + 1) * f * f + (2 * q - 2) * f + 2 * r_f_r)
        - (p * f + q) * r_z_r
    )
    cone = (
        p * (p - 1) / ((p - 1) / (q - 1))
        + q * (q - 1) * (1 - (q - 1) / (p + q - 1))
        - p * ((q - 1) / (p + q - 1)) * ((p + 1) + (2 * q - 2))
    )
    ok = predicted == observed and cone == 0
    print(json.dumps({
        "accepted": ok,
        "predicted_r2_scalar_curvature": str(predicted),
        "observed_r2_scalar_curvature": str(observed),
        "cone_cancellation": str(cone),
        "source_equation": "(4.6), physical p. 9",
    }, ensure_ascii=False, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
