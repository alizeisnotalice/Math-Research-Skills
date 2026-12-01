#!/usr/bin/env python3
"""Certify a rational enclosing-ball volume bound for an equal-radius lens.

For two open Euclidean balls with the same radius, the parallelogram
identity places their intersection in a ball about the midpoint.  This
program records that finite geometric fact using only exact rational
arithmetic.  For odd ambient dimension it compares squared volume ratios,
so it never approximates a square root or the unit-ball volume.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational, never a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must have exactly {dimension} coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def certify(raw: dict[str, Any]) -> tuple[dict[str, Any], int]:
    required = {"dimension", "first_center", "second_center", "radius", "claimed_volume_ratio"}
    if not isinstance(raw, dict) or set(raw) != required:
        raise ValueError("input fields are dimension, first_center, second_center, radius and claimed_volume_ratio")
    dimension = raw["dimension"]
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    first = vector(raw["first_center"], dimension, "first_center")
    second = vector(raw["second_center"], dimension, "second_center")
    radius = rational(raw["radius"], "radius")
    claimed = rational(raw["claimed_volume_ratio"], "claimed_volume_ratio")
    if radius <= 0:
        raise ValueError("radius must be positive")
    if not 0 <= claimed <= 1:
        raise ValueError("claimed_volume_ratio must lie in [0,1]")

    midpoint = tuple((left + right) / 2 for left, right in zip(first, second, strict=True))
    distance_squared = sum(((left - right) ** 2 for left, right in zip(first, second, strict=True)), Q(0))
    radius_squared = radius ** 2
    residual_squared = radius_squared - distance_squared / 4

    common = {
        "dimension": dimension,
        "first_center": [text(value) for value in first],
        "second_center": [text(value) for value in second],
        "midpoint": [text(value) for value in midpoint],
        "radius": text(radius),
        "center_distance_squared": text(distance_squared),
        "claimed_volume_ratio": text(claimed),
        "derivation": (
            "For x in both open balls, ||x-midpoint||^2 = "
            "(||x-first||^2+||x-second||^2)/2 - ||first-second||^2/4."
        ),
    }
    if residual_squared <= 0:
        result = {
            **common,
            "status": "accepted" if claimed >= 0 else "rejected",
            "claim_verified": True,
            "lens_is_empty": True,
            "container_radius_squared": text(residual_squared),
            "volume_ratio_upper": "0",
            "scope": "The two open balls are disjoint or tangent. This checks only their finite pair intersection.",
        }
        return result, 0

    relative_square = residual_squared / radius_squared
    ratio_squared = relative_square ** dimension
    claimed_squared = claimed ** 2
    accepted = ratio_squared <= claimed_squared
    result = {
        **common,
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "lens_is_empty": False,
        "container_radius_squared": text(residual_squared),
        "container_volume_ratio_upper": f"({text(relative_square)})^({dimension}/2)",
        "squared_ratio_upper": text(ratio_squared),
        "claimed_squared_ratio": text(claimed_squared),
        "squared_comparison": "container_ratio^2 <= claimed_volume_ratio^2",
        "strict_containment": "The open lens lies in the open midpoint ball with the displayed squared radius.",
        "scope": (
            "This is a finite equal-radius pair-lens certificate. It does not bound a union of lenses, "
            "account for source masses, or prove a maximal-function weak-type estimate."
        ),
    }
    return result, 0 if accepted else 1


def load(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read input JSON: {error}") from error
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    return data


def self_test() -> None:
    examples = Path(__file__).resolve().parents[1] / "examples"
    result, code = certify(load(examples / "pair-lens-positive.json"))
    assert code == 0 and result["squared_ratio_upper"] == "9/16"
    rejected, code = certify(load(examples / "pair-lens-rejected.json"))
    assert code == 1 and not rejected["claim_verified"]
    empty, code = certify(load(examples / "pair-lens-tangent.json"))
    assert code == 0 and empty["lens_is_empty"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input_json is not None:
                raise ValueError("--self-test takes no input")
            self_test()
            print(json.dumps({"self_test": "passed", "parallelogram_identity": True}, sort_keys=True))
            return 0
        if arguments.input_json is None:
            raise ValueError("input_json is required unless --self-test is supplied")
        result, code = certify(load(arguments.input_json))
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        return code
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
