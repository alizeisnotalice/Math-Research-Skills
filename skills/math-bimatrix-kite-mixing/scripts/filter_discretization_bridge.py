#!/usr/bin/env python3
"""Exact one-step Euler/filter discretization ledger from Cogentic Lemma 2.1(a)."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
from typing import Any


def q(value: Any) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("Boolean values are not rational input")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise ValueError(f"expected integer or p/q string, got {value!r}")


def vector(raw: Any, name: str) -> list[Fraction]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{name} must be a nonempty list")
    out = [q(item) for item in raw]
    if any(item < 0 for item in out) or sum(out, Fraction()) != 1:
        raise ValueError(f"{name} must be a probability vector")
    return out


def l1(left: list[Fraction], right: list[Fraction]) -> Fraction:
    return sum((abs(a - b) for a, b in zip(left, right, strict=True)), Fraction())


def encode(items: list[Fraction]) -> list[str]:
    return [str(item) for item in items]


def verify(data: dict[str, Any]) -> dict[str, Any]:
    alpha, h, prior = q(data["alpha"]), q(data["h"]), q(data["prior_error_bound"])
    if alpha <= 0 or h <= 0 or prior < 0:
        raise ValueError("alpha and h must be positive and prior_error_bound nonnegative")
    z = alpha * h
    if not 0 < z < 1:
        raise ValueError("z = alpha*h must lie strictly between 0 and 1")
    x, u, x_next = vector(data["x"], "x"), vector(data["u"], "u"), vector(data["x_next"], "x_next")
    if len(x) != len(u) or len(x) != len(x_next):
        raise ValueError("x, u, and x_next must have the same dimension")
    D = data["D"]
    if isinstance(D, bool) or not isinstance(D, int) or D < 1:
        raise ValueError("D must be a positive integer")
    if any((entry * D).denominator != 1 for entry in x_next):
        raise ValueError("x_next must be a denominator-D simplex point")
    w = [(1 - z) * xi + z * ui for xi, ui in zip(x, u, strict=True)]
    observed_rounding_error = l1(x_next, w)
    uniform_rounding_bound = Fraction(len(x), D)
    if observed_rounding_error > uniform_rounding_bound:
        raise ValueError("x_next is farther than d/D from the Euler point")
    euler_continuous_defect_bound = z * z
    contracted_prior_bound = (1 - z / 2) * prior
    observed_bound = contracted_prior_bound + euler_continuous_defect_bound + observed_rounding_error
    uniform_bound = contracted_prior_bound + euler_continuous_defect_bound + uniform_rounding_bound
    return {
        "status": "certified-local-ledger",
        "z": str(z),
        "euler_point": encode(w),
        "observed_rounding_l1": str(observed_rounding_error),
        "uniform_rounding_l1_bound": str(uniform_rounding_bound),
        "exponential_defect_l1_bound": str(euler_continuous_defect_bound),
        "contracted_prior_error_bound": str(contracted_prior_bound),
        "next_error_bound_using_observed_rounding": str(observed_bound),
        "next_error_bound_using_d_over_D": str(uniform_bound),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("input must be a JSON object")
        print(json.dumps(verify(data), indent=2, sort_keys=True))
    except (OSError, ValueError, KeyError, ZeroDivisionError, json.JSONDecodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
