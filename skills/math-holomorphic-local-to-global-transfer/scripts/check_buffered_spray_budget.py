#!/usr/bin/env python3
"""Check a supplied exact buffered-spray split and quadratic-error budget."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(data: object, name: str) -> Fraction:
    if type(data) not in (int, str):
        raise ValueError(f"{name} must be an integer or an exact rational string")
    value = Fraction(data)
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


def strict_positive(data: object, name: str) -> Fraction:
    value = rational(data, name)
    if value == 0:
        raise ValueError(f"{name} must be strictly positive")
    return value


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def certificate(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValueError("the top-level input must be an object")
    base_buffer = strict_positive(data.get("base_buffer"), "base_buffer")
    fiber_radius = strict_positive(data.get("fiber_radius"), "fiber_radius")
    loss = strict_positive(data.get("buffer_loss"), "buffer_loss")
    constant = strict_positive(data.get("certified_cousin_constant"), "certified_cousin_constant")
    error = rational(data.get("transition_error"), "transition_error")
    exponent = data.get("loss_exponent")
    if type(exponent) is not int or exponent < 0:
        raise ValueError("loss_exponent must be a nonnegative integer")
    split_budget = strict_positive(data.get("split_budget"), "split_budget")
    correction_budget = strict_positive(data.get("correction_budget"), "correction_budget")
    if loss >= base_buffer:
        raise ValueError("buffer_loss must be strictly below the supplied base buffer")
    if loss >= fiber_radius:
        raise ValueError("buffer_loss must be strictly below the supplied fibre radius")

    loss_factor = loss ** exponent
    split_bound = constant * error / loss_factor
    quadratic_bound = constant * error * error / loss_factor
    claimed_split = rational(data.get("claimed_split_bound"), "claimed_split_bound")
    claimed_quadratic = rational(data.get("claimed_quadratic_bound"), "claimed_quadratic_bound")
    if claimed_split != split_bound:
        raise ValueError("claimed_split_bound disagrees with C*h^(-p)*e")
    if claimed_quadratic != quadratic_bound:
        raise ValueError("claimed_quadratic_bound disagrees with C*h^(-p)*e^2")
    if split_bound > split_budget:
        raise ValueError("the exact Cousin split bound exceeds split_budget")
    if quadratic_bound > correction_budget:
        raise ValueError("the exact quadratic correction bound exceeds correction_budget")

    return {
        "status": "accepted",
        "split_bound": display(split_bound),
        "quadratic_correction_bound": display(quadratic_bound),
        "base_buffer_after_loss": display(base_buffer - loss),
        "fibre_radius_after_loss": display(fiber_radius - loss),
        "scope": (
            "exact budget ledger only. Holomorphic sprays, buffered overlap geometry, "
            "the supplied Cousin constant, inverse existence, and the gluing conclusion remain hypotheses"
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text(encoding="utf-8"))), sort_keys=True))
    except (OSError, ValueError, ZeroDivisionError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
