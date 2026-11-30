#!/usr/bin/env python3
"""Check a supplied finite point on the SK tail-conditioned quadratic slice."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, name: str) -> Fraction:
    if type(value) not in (int, str):
        raise ValueError(f"{name} entries must be exact integer or rational strings")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} has an invalid rational value") from error


def rational_list(value: object, name: str) -> list[Fraction]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{name} must be a nonempty list")
    return [rational(item, name) for item in value]


def certificate(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    variances = rational_list(data.get("variances"), "variances")
    coordinates = rational_list(data.get("head_coordinates"), "head_coordinates")
    if len(variances) != len(coordinates):
        raise ValueError("variances and head_coordinates must have the same length")
    if any(value <= 0 for value in variances):
        raise ValueError("variances must be strictly positive")
    energy = rational(data.get("renormalized_energy"), "renormalized_energy")
    tail = rational(data.get("tail_centered_square_sum"), "tail_centered_square_sum")
    radius_squared = energy + sum(variances) - tail
    if radius_squared <= 0:
        raise ValueError("the conditional angular radius squared must be strictly positive")
    squared_norm = sum(value * value for value in coordinates)
    if squared_norm != radius_squared:
        raise ValueError(
            "head_coordinates do not satisfy the supplied tail-conditioned quadratic constraint"
        )
    return {
        "mode": "sk-angular-angular-constraint",
        "head_dimension": len(coordinates),
        "conditional_radius_squared": str(radius_squared),
        "provided_squared_norm": str(squared_norm),
        "compatible": True,
        "scope": "finite exact compatibility only; no conditional-density or convergence claim",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        print(json.dumps(certificate(data), indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
