#!/usr/bin/env python3
"""Exact finite replay of the Daugavet-L1 clipping step.

The input gives one atomic probability space, one unit centre x, one unit
direction y, and a supplied member b of an epsilon-net for the clipped
function C(y). This checker verifies the sign-functional calculation for
that one direction. It does not prove that a supplied list is a net of an
infinite unit ball, measure precompactness, the Daugavet property, or either
asymptotic-modulus formula.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def q(value: object) -> Fraction:
    return Fraction(str(value))


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def l1(weights: list[Fraction], vector: list[Fraction]) -> Fraction:
    return sum(weight * abs(value) for weight, value in zip(weights, vector))


def sign(value: Fraction) -> Fraction:
    return Fraction(1) if value > 0 else Fraction(-1) if value < 0 else Fraction(0)


def vector(data: dict[str, object], name: str, n: int) -> list[Fraction]:
    raw = data.get(name)
    require(isinstance(raw, list) and len(raw) == n, f"{name} must be a vector of length {n}")
    return [q(value) for value in raw]


def check(data: dict[str, object]) -> dict[str, object]:
    raw_weights = data.get("weights")
    require(isinstance(raw_weights, list) and raw_weights, "weights must be a nonempty list")
    weights = [q(value) for value in raw_weights]
    require(all(weight > 0 for weight in weights) and sum(weights) == 1,
            "weights must be positive and sum exactly to 1")
    n = len(weights)
    x, y, b = (vector(data, name, n) for name in ("center_x", "direction_y", "net_point_b"))
    t, epsilon = q(data["t"]), q(data["epsilon"])
    require(t > 0 and epsilon > 0, "t and epsilon must be positive")
    require(l1(weights, x) == 1 and l1(weights, y) == 1,
            "center_x and direction_y must both have L1 norm exactly 1")

    clip = [sign(value) * min(abs(value), abs(center) / t) for center, value in zip(x, y)]
    net_distance = l1(weights, [left - right for left, right in zip(clip, b)])
    require(net_distance < epsilon, "net_point_b is not within strict epsilon of the supplied clip")
    sigma = [sign(value) for value in b]
    kernel_moment = sum(weight * functional * value for weight, functional, value in zip(weights, sigma, y))
    require(kernel_moment == 0, "direction_y is not in the supplied sign-functional kernel")

    clip_norm = l1(weights, clip)
    source_clip_upper = Fraction(1, 2) + epsilon
    require(clip_norm <= source_clip_upper, "finite sign-functional calculation does not certify the source clip bound")
    plus = l1(weights, [center + t * value for center, value in zip(x, y)])
    minus = l1(weights, [center - t * value for center, value in zip(x, y)])
    increment = (plus + minus) / 2 - 1
    lower = max(t / 2 - t * epsilon, t - 1)
    require(increment >= lower, "direct L1 identity contradicts the claimed finite lower bound")
    return {
        "mode": "finite-daugavet-clip",
        "clip": [show(value) for value in clip],
        "clip_norm": show(clip_norm),
        "net_distance": show(net_distance),
        "sign_kernel_moment": show(kernel_moment),
        "source_clip_upper": show(source_clip_upper),
        "actual_averaged_increment": show(increment),
        "source_lower_bound": show(lower),
        "finite_witness_certified": True,
        "scope": "one supplied atomic L1 direction and supplied net point only; it does not certify an epsilon-net, measure precompactness, the Daugavet property, or an asymptotic modulus",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    try:
        require(isinstance(data, dict), "input must be a JSON object")
        result = check(data)
    except (KeyError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
