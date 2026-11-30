#!/usr/bin/env python3
"""Certify the exact eight-leaf coordinate laminate on source physical p. 6."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be a valid rational") from error


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def coordinate_join(left: tuple[Fraction, Fraction, Fraction], right: tuple[Fraction, Fraction, Fraction], axis: int) -> tuple[Fraction, Fraction, Fraction]:
    result = []
    for index in range(3):
        if index == axis:
            if left[index] <= 0 or right[index] <= 0:
                raise ValueError("coordinate harmonic mean requires positive inputs")
            result.append(2 * left[index] * right[index] / (left[index] + right[index]))
        else:
            result.append((left[index] + right[index]) / 2)
    return tuple(result)


def check(payload: object) -> dict[str, object]:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    expected = {"M", "alpha", "d", "leaf_lower", "leaf_upper"}
    if set(payload) != expected:
        raise ValueError(f"expected exactly {sorted(expected)}")
    m = rational(payload["M"], "M")
    lower = rational(payload["leaf_lower"], "leaf_lower")
    upper = rational(payload["leaf_upper"], "leaf_upper")
    if not isinstance(payload["alpha"], list) or not isinstance(payload["d"], list):
        raise ValueError("alpha and d must be lists")
    if len(payload["alpha"]) != 3 or len(payload["d"]) != 3:
        raise ValueError("alpha and d must each have exactly three entries")
    alpha = tuple(rational(value, f"alpha[{index}]") for index, value in enumerate(payload["alpha"]))
    d = tuple(rational(value, f"d[{index}]") for index, value in enumerate(payload["d"]))
    if not 0 < lower < upper:
        raise ValueError("require 0 < leaf_lower < leaf_upper")
    if m <= 0 or any(value <= 0 or value >= m for value in alpha):
        raise ValueError("require M > alpha_i > 0 for all coordinates")
    if any(value <= 0 or value >= 1 for value in d):
        raise ValueError("require 0 < d_i < 1 for all coordinates")
    for index in range(3):
        if d[index] * d[index] != 1 - alpha[index] / m:
            raise ValueError(f"d[{index}]^2 must equal 1 - alpha[{index}]/M")

    leaves: dict[tuple[int, int, int], tuple[Fraction, Fraction, Fraction]] = {}
    for sign1 in (-1, 1):
        for sign2 in (-1, 1):
            for sign3 in (-1, 1):
                scalar = m * (1 + sign1 * d[0]) * (1 + sign2 * d[1]) * (1 + sign3 * d[2])
                if not lower < scalar < upper:
                    raise ValueError("every scalar leaf must lie strictly in the supplied leaf interval")
                leaves[(sign1, sign2, sign3)] = (scalar, scalar, scalar)

    stage1: dict[tuple[int, int], tuple[Fraction, Fraction, Fraction]] = {}
    for sign2 in (-1, 1):
        for sign3 in (-1, 1):
            stage1[(sign2, sign3)] = coordinate_join(leaves[(-1, sign2, sign3)], leaves[(1, sign2, sign3)], 0)
    stage2: dict[int, tuple[Fraction, Fraction, Fraction]] = {}
    for sign3 in (-1, 1):
        stage2[sign3] = coordinate_join(stage1[(-1, sign3)], stage1[(1, sign3)], 1)
    final = coordinate_join(stage2[-1], stage2[1], 2)
    if final != alpha:
        raise AssertionError("three exact coordinate joins did not recover alpha")

    return {
        "status": "pass",
        "M": display(m),
        "target_alpha": [display(value) for value in alpha],
        "d": [display(value) for value in d],
        "leaf_interval": [display(lower), display(upper)],
        "leaf_count": len(leaves),
        "stage_counts": [len(stage1), len(stage2), 1],
        "final_target": [display(value) for value in final],
        "scope": "Exact equal-weight coordinate-join arithmetic for the supplied rational finite tree on source p. 6. It does not construct a conductivity field or prove any Cauchy-data or Dirichlet-to-Neumann conclusion.",
    }


def self_test() -> None:
    passed = check({
        "M": "12",
        "alpha": ["9", "32/3", "45/4"],
        "d": ["1/2", "1/3", "1/4"],
        "leaf_lower": "2",
        "leaf_upper": "31",
    })
    assert passed["final_target"] == ["9", "32/3", "45/4"]
    try:
        check({
            "M": "12",
            "alpha": ["9", "32/3", "45/4"],
            "d": ["1/2", "2/3", "1/4"],
            "leaf_lower": "2",
            "leaf_upper": "31",
        })
    except ValueError as error:
        assert "d[1]^2" in str(error)
    else:
        raise AssertionError("inconsistent d must be rejected")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.input is None:
        if args.self_test:
            print("self-test: passed")
            return
        parser.error("input is required unless --self-test is used")
    try:
        result = check(json.loads(args.input.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
