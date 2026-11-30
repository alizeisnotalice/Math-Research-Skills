#!/usr/bin/env python3
"""Exact audit for the finite frozen-slot routing identity of Lemma 5.2."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def number(value: Any) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError("all scalars must be integers or string rationals, never booleans/floats")
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError("all scalars must be integers or string rationals")


def shown(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def dot(left: list[Fraction], right: list[Fraction]) -> Fraction:
    return sum((x * y for x, y in zip(left, right)), Fraction())


def square(vector: list[Fraction]) -> Fraction:
    return dot(vector, vector)


def minus(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    return [x - y for x, y in zip(left, right)]


def parse_vector(raw: Any, dimension: int | None = None) -> list[Fraction]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("every vector must be a nonempty list")
    vector = [number(value) for value in raw]
    if dimension is not None and len(vector) != dimension:
        raise ValueError("vector dimensions must agree with their slot")
    return vector


def parse(document: Any) -> tuple[list[list[Fraction]], list[tuple[list[list[Fraction]], list[Fraction]]]]:
    if not isinstance(document, dict) or set(document) != {"slots", "points"}:
        raise ValueError("input must have exactly keys 'slots' and 'points'")
    slots_raw, points_raw = document["slots"], document["points"]
    if not isinstance(slots_raw, list) or not slots_raw:
        raise ValueError("slots must be a nonempty list")
    slots = [parse_vector(raw) for raw in slots_raw]
    for slot in slots:
        if square(slot) != 1:
            raise ValueError("each slot must have exact Euclidean square norm 1")
    if not isinstance(points_raw, list) or not points_raw:
        raise ValueError("points must be a nonempty list")
    points: list[tuple[list[list[Fraction]], list[Fraction]]] = []
    for point in points_raw:
        if not isinstance(point, dict) or set(point) != {"blocks", "v"}:
            raise ValueError("every point must have exactly keys 'blocks' and 'v'")
        blocks_raw, v_raw = point["blocks"], point["v"]
        if not isinstance(blocks_raw, list) or len(blocks_raw) != len(slots):
            raise ValueError("each point must have one block for every slot")
        blocks = [parse_vector(block, len(slot)) for block, slot in zip(blocks_raw, slots)]
        if not isinstance(v_raw, list):
            raise ValueError("v must be a list")
        v = [number(value) for value in v_raw]
        points.append((blocks, v))
    v_dimension = len(points[0][1])
    if any(len(v) != v_dimension for _, v in points):
        raise ValueError("all points must have the same v dimension")
    if v_dimension != len(slots):
        raise ValueError("the finite source-order routing needs one v coordinate per slot")
    return slots, points


def route(slots: list[list[Fraction]], point: tuple[list[list[Fraction]], list[Fraction]]) -> dict[str, Any]:
    blocks, v = point
    alpha = [dot(slot, block) for slot, block in zip(slots, blocks)]
    perpendicular = [
        [coordinate - coefficient * slot_coordinate for coordinate, slot_coordinate in zip(block, slot)]
        for block, slot, coefficient in zip(blocks, slots, alpha)
    ]
    recovered = [
        [coordinate + coefficient * slot_coordinate for coordinate, slot_coordinate in zip(perp, slot)]
        for perp, slot, coefficient in zip(perpendicular, slots, alpha)
    ]
    if recovered != blocks:
        raise AssertionError("the finite inverse formula failed")
    if any(dot(slot, perp) != 0 for slot, perp in zip(slots, perpendicular)):
        raise AssertionError("a supposed perpendicular component has nonzero slot coefficient")
    input_square = sum((square(block) for block in blocks), square(v))
    output_square = sum((square(perp) for perp in perpendicular), Fraction()) + square(alpha) + square(v)
    if input_square != output_square:
        raise AssertionError("the frozen routing did not preserve the exact square norm")
    return {
        "alpha": [shown(value) for value in alpha],
        "perpendicular_blocks": [[shown(value) for value in block] for block in perpendicular],
        "routed_C_source_order": [shown(value) for pair in zip(v, alpha) for value in pair],
        "recovered_blocks": [[shown(value) for value in block] for block in recovered],
        "input_square_norm": shown(input_square),
        "output_square_norm": shown(output_square),
    }


def metric_square(slots: list[list[Fraction]], first: tuple[list[list[Fraction]], list[Fraction]], second: tuple[list[list[Fraction]], list[Fraction]]) -> Fraction:
    blocks_a, v_a = first
    blocks_b, v_b = second
    input_square = sum((square(minus(a, b)) for a, b in zip(blocks_a, blocks_b)), square(minus(v_a, v_b)))
    routed_a, routed_b = route(slots, first), route(slots, second)
    perpendicular_a = [[Fraction(value) for value in block] for block in routed_a["perpendicular_blocks"]]
    perpendicular_b = [[Fraction(value) for value in block] for block in routed_b["perpendicular_blocks"]]
    alpha_a = [Fraction(value) for value in routed_a["alpha"]]
    alpha_b = [Fraction(value) for value in routed_b["alpha"]]
    output_square = (
        sum((square(minus(a, b)) for a, b in zip(perpendicular_a, perpendicular_b)), Fraction())
        + square(minus(alpha_a, alpha_b))
        + square(minus(v_a, v_b))
    )
    if input_square != output_square:
        raise AssertionError("a pair distance square was not preserved")
    return input_square


def audit(slots: list[list[Fraction]], points: list[tuple[list[list[Fraction]], list[Fraction]]]) -> dict[str, Any]:
    images = [route(slots, point) for point in points]
    pairs = [
        {"pair_1_based": [i + 1, j + 1], "input_and_output_distance_square": shown(metric_square(slots, first, second))}
        for (i, first), (j, second) in itertools.combinations(enumerate(points), 2)
    ]
    return {
        "scope": "finite exact Euclidean slot routing with explicitly supplied unit slots",
        "slot_count": len(slots),
        "point_count": len(points),
        "images": images,
        "all_inverse_identities_exact": True,
        "all_pair_distance_squares_exact": True,
        "not_certified": [
            "input-dependent moving slots",
            "global bi-Lipschitz bounds for the limiting Hilbert map",
            "surjectivity of an infinite-dimensional limit",
            "non-linear-isomorphism of Banach spaces",
        ],
        "pairs": pairs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text(encoding="utf-8"))
        slots, points = parse(document)
        print(json.dumps(audit(slots, points), ensure_ascii=False, indent=2, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError, AssertionError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
