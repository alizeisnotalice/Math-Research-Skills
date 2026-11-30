#!/usr/bin/env python3
"""Exact local Weyl-dimension check used by the random-plane retention step.

This program deliberately checks only a finite highest-weight instance.  It is
not an implementation of the coordinate-sweep model or of its mixing theorem.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from typing import Sequence


def parse_weight(value: str) -> tuple[int, ...]:
    try:
        weight = tuple(int(item.strip()) for item in value.split(",") if item.strip())
    except ValueError as exc:
        raise argparse.ArgumentTypeError("highest weight must be comma-separated integers") from exc
    if not weight:
        raise argparse.ArgumentTypeError("highest weight must not be empty")
    if any(part < 0 for part in weight):
        raise argparse.ArgumentTypeError("highest weight entries must be nonnegative")
    if any(weight[i] < weight[i + 1] for i in range(len(weight) - 1)):
        raise argparse.ArgumentTypeError("highest weight must be weakly decreasing")
    return weight


def pad(weight: Sequence[int], dimension: int) -> tuple[int, ...]:
    if len(weight) > dimension:
        raise ValueError("highest weight has more entries than the ambient dimension")
    return tuple(weight) + (0,) * (dimension - len(weight))


def weyl_dimension(weight: Sequence[int], dimension: int) -> int:
    """Dimension of the polynomial U(dimension) irrep with partition weight."""
    lam = pad(weight, dimension)
    answer = Fraction(1, 1)
    for i in range(dimension):
        for j in range(i + 1, dimension):
            answer *= Fraction(lam[i] - lam[j] + j - i, j - i)
    if answer.denominator != 1:
        raise ArithmeticError("Weyl dimension was unexpectedly nonintegral")
    return answer.numerator


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Exact local retention-factor certificate for one U(H) highest weight."
    )
    parser.add_argument("--ambient-dimension", "-H", type=int, required=True)
    parser.add_argument("--plane-dimension", "-r", type=int, required=True)
    parser.add_argument("--highest-weight", "-nu", type=parse_weight, required=True)
    parser.add_argument(
        "--slot-budget",
        "-N",
        type=int,
        required=True,
        help="Source-style ambient slot count; must be at least the number of boxes.",
    )
    args = parser.parse_args()
    H, r, nu, N = args.ambient_dimension, args.plane_dimension, args.highest_weight, args.slot_budget
    if H < 2 or not 1 <= r < H:
        parser.error("require H >= 2 and 1 <= r < H")
    if len(nu) > H:
        parser.error("highest weight has more entries than H")

    nu = pad(nu, H)
    boxes = sum(nu)
    if N < boxes:
        parser.error("slot budget N must be at least the number of boxes |nu|")

    ambient_dimension = weyl_dimension(nu, H)
    complement_weight = nu[r:]
    complement_dimension = weyl_dimension(complement_weight, H - r)
    retention = Fraction(complement_dimension, ambient_dimension)
    source_floor = Fraction(1, (N + H) ** (r * H))

    def fraction_json(value: Fraction) -> dict[str, int]:
        return {"numerator": value.numerator, "denominator": value.denominator}

    result = {
        "certificate": "random-plane-weyl-retention-local-v1",
        "ambient_dimension_H": H,
        "plane_dimension_r": r,
        "highest_weight_nu": list(nu),
        "slot_budget_N": N,
        "boxes_abs_nu": boxes,
        "ambient_UH_dimension": ambient_dimension,
        "complement_UH_minus_r_dimension": complement_dimension,
        "relative_trace_factor": fraction_json(retention),
        "source_floor": fraction_json(source_floor),
        "floor_holds": retention >= source_floor,
        "scope": (
            "Exact Weyl relative-dimension check only; not a construction of the "
            "random-plane tensor test and not a coordinate-sweep mixing certificate."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
