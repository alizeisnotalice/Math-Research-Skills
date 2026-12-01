#!/usr/bin/env python3
"""Certify the exact Lipschitz scale of a clamped planar unit direction field."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


Q = Fraction


def rational(value: object, name: str) -> Q:
    if type(value) is not int and not isinstance(value, str):
        raise ValueError(f"{name} must be an exact integer or rational string")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be a valid exact rational") from error


def pair(value: object, name: str) -> tuple[Q, Q]:
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{name} must be a two-entry array")
    return rational(value[0], f"{name}[0]"), rational(value[1], f"{name}[1]")


def certificate(payload: dict[str, object]) -> dict[str, object]:
    fields = {"linear", "offset", "clamp", "inner_to_a_star", "outer_to_a_star"}
    if not isinstance(payload, dict) or set(payload) != fields:
        raise ValueError("provide linear, offset, clamp, inner_to_a_star and outer_to_a_star")
    a, b = pair(payload["linear"], "linear")
    offset = rational(payload["offset"], "offset")
    low, high = pair(payload["clamp"], "clamp")
    inner = rational(payload["inner_to_a_star"], "inner_to_a_star")
    outer = rational(payload["outer_to_a_star"], "outer_to_a_star")
    if low > high or not 0 < inner < outer:
        raise ValueError("require clamp low <= high and 0 < inner_to_a_star < outer_to_a_star")
    distance_to_zero = max(low, -high, Q())
    constant = (a == b == 0) or low == high
    factor_squared = Q() if constant else 4 * (a*a + b*b) / (1 + distance_to_zero**2)**2
    product_squared = factor_squared * outer**2
    if constant:
        status = "constant-direction"
        multiple = None
    elif product_squared > 1:
        status = "outer-radius-exceeds-short-scale"
        multiple = None
    elif product_squared == 1:
        status = "direct-source-outer-radius"
        multiple = 1
    else:
        status = "difference-of-two-truncations"
        multiple = 2
    return {
        "field": {"linear": [str(a), str(b)], "offset": str(offset),
                  "clamp": [str(low), str(high)], "ambient_dimension": 2},
        "unit_directions": True,
        "exact_lipschitz_constant_squared": str(factor_squared),
        "largest_outer_to_a_star_squared": None if constant else str(1/factor_squared),
        "outer_lipschitz_product_over_a_star_squared": str(product_squared),
        "constant_direction": constant,
        "status": status,
        "scale_gate_verified": product_squared <= 1,
        "multiple_of_source_l2_constant": multiple,
        "scope": "Scale admission for one fixed outer truncation of the planar frozen-direction transform.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        record = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps(record, sort_keys=True))
    return 0 if record["scale_gate_verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
