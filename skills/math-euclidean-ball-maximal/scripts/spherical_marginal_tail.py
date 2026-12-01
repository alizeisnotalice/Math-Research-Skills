#!/usr/bin/env python3
"""Bound a spherical coordinate tail using exact even moments."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def marginal_tail(dimension: int, threshold_squared: Fraction, moment_limit: int) -> tuple[Fraction, int | None]:
    """Return an upper bound for Pr(|U·v|² >= threshold_squared), with unit v."""
    if type(dimension) is not int or dimension < 2:
        raise ValueError("dimension must be an integer at least 2")
    if not 0 <= threshold_squared <= 1:
        raise ValueError("threshold_squared must lie in [0,1]")
    if type(moment_limit) is not int or moment_limit < 0:
        raise ValueError("moment_limit must be a nonnegative integer")
    if threshold_squared == 0:
        return Fraction(1), 0
    if threshold_squared == 1:
        return Fraction(0), None

    bound = Fraction(1)
    order = 0
    while order < moment_limit:
        ratio = Fraction(2 * order + 1, dimension + 2 * order) / threshold_squared
        # Ratios increase with order when dimension >= 2.
        if ratio >= 1:
            break
        bound *= ratio
        order += 1
    return bound, order


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    arguments = parser.parse_args()
    try:
        data = json.loads(arguments.input_json.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or set(data) != {"dimension", "threshold_squared", "moment_limit"}:
            raise ValueError("input fields are dimension, threshold_squared and moment_limit")
        threshold = data["threshold_squared"]
        if type(threshold) not in {int, str}:
            raise ValueError("threshold_squared must be an exact rational string or integer")
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        bound, order = marginal_tail(data["dimension"], Fraction(threshold), data["moment_limit"])
        print(json.dumps({
            "single_cap_probability_upper": str(bound),
            "dimension": data["dimension"],
            "threshold_squared": str(Fraction(threshold)),
            "even_moment_order": None if order is None else 2 * order,
        }, sort_keys=True))
        return 0
    except (OSError, ValueError, ZeroDivisionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
