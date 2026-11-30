#!/usr/bin/env python3
"""Exact finite Walsh/Vilenkin-prefix scope gate for G04."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Iterable


COEFFICIENTS = (2, -1, 3, 0, 1, -2, 0, 1)
GROUP_SIZE = 8


class InputError(ValueError):
    """A supplied finite Walsh-prefix instance misses this tool's scope."""


def walsh_character(point: int, frequency: int) -> int:
    """Character of a finite binary Walsh prefix under the binary dot product."""
    return -1 if ((point & frequency).bit_count() % 2) else 1


def values(
    frequencies: Iterable[int],
    coefficients: tuple[Fraction, ...] = COEFFICIENTS,
) -> tuple[Fraction, ...]:
    group_size = len(coefficients)
    return tuple(
        sum((coefficients[k] * walsh_character(x, k) for k in frequencies), Fraction())
        for x in range(group_size)
    )


def squared_norm(vector: Iterable[Fraction], group_size: int = GROUP_SIZE) -> Fraction:
    return Fraction(sum((entry * entry for entry in vector), Fraction()), group_size)


def interval_frequencies(left: int, right: int, group_size: int = GROUP_SIZE) -> tuple[int, ...]:
    if not (0 <= left <= right < group_size):
        raise ValueError(f"interval endpoints must lie in [0, {group_size - 1}]")
    return tuple(range(left, right + 1))


def emit(payload: dict[str, object]) -> None:
    print(json.dumps(payload, sort_keys=True))


def positive() -> int:
    intervals = ((0, 2), (3, 5), (6, 7))
    blocks = [interval_frequencies(*item) for item in intervals]
    input_norm = squared_norm(values(range(GROUP_SIZE)))
    block_norm = sum((squared_norm(values(block)) for block in blocks), Fraction())
    assert input_norm == Fraction(sum(number * number for number in COEFFICIENTS))
    assert block_norm == input_norm
    emit({
        "case": "positive",
        "group": "(Z/2Z)^3",
        "input_squared_norm": str(input_norm),
        "block_squared_norm": str(block_norm),
        "marker": "VILENKIN_PREFIX_PASS",
    })
    return 0


def overlap() -> int:
    intervals = ((0, 3), (2, 5), (6, 7))
    blocks = [interval_frequencies(*item) for item in intervals]
    input_norm = squared_norm(values(range(GROUP_SIZE)))
    block_norm = sum((squared_norm(values(block)) for block in blocks), Fraction())
    assert block_norm > input_norm
    emit({
        "case": "overlap",
        "input_squared_norm": str(input_norm),
        "block_squared_norm": str(block_norm),
        "marker": "VILENKIN_PREFIX_REJECT_OVERLAP",
    })
    return 2


def noninterval() -> int:
    proposed = (0, 2, 4)
    contiguous = proposed == tuple(range(proposed[0], proposed[-1] + 1))
    assert not contiguous
    emit({
        "case": "noninterval",
        "proposed_frequencies": proposed,
        "marker": "VILENKIN_PREFIX_REJECT_NONINTERVAL",
    })
    return 2


def parse_coefficient(value: object, index: int) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise InputError(f"coefficient {index} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise InputError(f"coefficient {index} is not an exact rational") from error


def parse_intervals(raw: object, group_size: int) -> tuple[tuple[int, int], ...]:
    if not isinstance(raw, list):
        raise InputError("intervals must be a JSON array")
    intervals: list[tuple[int, int]] = []
    for index, item in enumerate(raw):
        if (
            not isinstance(item, list)
            or len(item) != 2
            or any(isinstance(endpoint, bool) or not isinstance(endpoint, int) for endpoint in item)
        ):
            raise InputError(f"interval {index} must be an inclusive integer pair [left, right]")
        left, right = item
        if not (0 <= left <= right < group_size):
            raise InputError(f"interval {index} lies outside [0, {group_size - 1}]")
        intervals.append((left, right))
    intervals.sort()
    for previous, current in zip(intervals, intervals[1:]):
        if current[0] <= previous[1]:
            raise InputError(f"overlapping_intervals: {list(previous)} and {list(current)}")
    return tuple(intervals)


def input_instance(path: str) -> int:
    try:
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise InputError("top-level JSON value must be an object")
        coefficients_raw = raw.get("coefficients")
        if not isinstance(coefficients_raw, list) or not coefficients_raw:
            raise InputError("coefficients must be a nonempty dense JSON array")
        group_size = len(coefficients_raw)
        if group_size & (group_size - 1):
            raise InputError("coefficient count must be a power of two")
        coefficients = tuple(
            parse_coefficient(value, index) for index, value in enumerate(coefficients_raw)
        )
        intervals = parse_intervals(raw.get("intervals"), group_size)
        support = tuple(index for index, value in enumerate(coefficients) if value)
        uncovered = [
            index
            for index in support
            if not any(left <= index <= right for left, right in intervals)
        ]
        if uncovered:
            raise InputError(f"uncovered_nonzero_support: {uncovered}")
        input_norm = squared_norm(values(range(group_size), coefficients), group_size)
        block_norm = sum(
            (
                squared_norm(
                    values(interval_frequencies(left, right, group_size), coefficients),
                    group_size,
                )
                for left, right in intervals
            ),
            Fraction(),
        )
        coefficient_norm = sum((value * value for value in coefficients), Fraction())
        assert input_norm == coefficient_norm
        assert block_norm == input_norm
    except (OSError, json.JSONDecodeError, InputError) as error:
        emit({
            "case": "input",
            "input": path,
            "marker": "VILENKIN_INPUT_REJECT",
            "reason": str(error),
        })
        return 2
    emit({
        "case": "input",
        "input": path,
        "group": f"(Z/2Z)^{group_size.bit_length() - 1}",
        "coefficient_count": group_size,
        "intervals": [list(interval) for interval in intervals],
        "input_squared_norm": str(input_norm),
        "block_squared_norm": str(block_norm),
        "marker": "VILENKIN_INPUT_PASS",
    })
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--case", choices=("positive", "overlap", "noninterval"))
    source.add_argument("--input", help="JSON file with dense rational coefficients and intervals")
    args = parser.parse_args()
    if args.input:
        return input_instance(args.input)
    return {"positive": positive, "overlap": overlap, "noninterval": noninterval}[args.case]()


if __name__ == "__main__":
    sys.exit(main())
