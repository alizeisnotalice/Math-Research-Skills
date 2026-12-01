#!/usr/bin/env python3
"""Certify one finite quadratic harmonic form for Euler's constant exactly.

The input is a sparse integer vector on [N, 2N).  This program checks the
two polynomial rows, every quadratic prime-log row, integrality of the
harmonic coefficient, and the first inverse-moment sign enclosure.  It does
not construct the integer kernel and it makes no infinite-family claim.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd
import json
from pathlib import Path
import re
import sys
from typing import Any


def show(value: Q | int) -> str:
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


@cache
def harmonic(index: int) -> Q:
    return sum((Q(1, item) for item in range(1, index + 1)), Q())


def factors(number: int) -> dict[int, int]:
    result: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            number //= divisor
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        result[number] = 1
    return result


def canonical_integer(raw: Any, label: str) -> int:
    if not isinstance(raw, str) or re.fullmatch(r"0|-?[1-9][0-9]*", raw) is None:
        raise ValueError(f"{label} must be a canonical integer string")
    return int(raw)


def parse(raw: Any) -> tuple[int, dict[int, int], dict[str, Any] | None]:
    if not isinstance(raw, dict) or set(raw) - {"start", "coefficients", "expected"}:
        raise ValueError("input permits only start, coefficients, and optional expected")
    start = raw.get("start")
    if type(start) is not int or start < 2:
        raise ValueError("start must be an integer at least 2")
    rows = raw.get("coefficients")
    if not isinstance(rows, list) or not rows:
        raise ValueError("coefficients must be a nonempty sparse list")
    coefficients: dict[int, int] = {}
    prior = start - 1
    for row in rows:
        if not isinstance(row, list) or len(row) != 2 or type(row[0]) is not int:
            raise ValueError("each coefficient must be [index, canonical integer string]")
        index, value = row[0], canonical_integer(row[1], f"coefficient at {row[0]}")
        if not prior < index < 2 * start:
            raise ValueError("coefficient indices must strictly increase in [start, 2*start)")
        if not value:
            raise ValueError("zero coefficients must be omitted")
        coefficients[index] = value
        prior = index
    expected = raw.get("expected")
    if expected is not None and not isinstance(expected, dict):
        raise ValueError("expected must be an object when supplied")
    return start, coefficients, expected


def certificate(raw: Any) -> dict[str, Any]:
    start, coefficients, expected = parse(raw)
    total = sum(coefficients.values())
    first_moment = sum(index * value for index, value in coefficients.items())
    if total or first_moment:
        raise ValueError("the required degree-zero and degree-one rows do not vanish")
    log_rows: Counter[int] = Counter()
    for index, value in coefficients.items():
        for prime, valuation in factors(index).items():
            log_rows[prime] += index * index * value * valuation
    if any(log_rows.values()):
        raise ValueError("a quadratic prime-log row does not vanish")
    endpoint = sum(index * index * value for index, value in coefficients.items())
    if endpoint <= 0:
        raise ValueError("the endpoint B must be positive in the chosen normalization")
    harmonic_value = sum((index * index * value * harmonic(index - 1)
                          for index, value in coefficients.items()), Q())
    if harmonic_value.denominator != 1:
        raise ValueError("the quadratic harmonic coefficient is not integral")
    rational_value = int(harmonic_value)
    inverse_second = sum((Q(value, index * index) for index, value in coefficients.items()), Q())
    remainder = sum((Q(abs(value), index ** 4) for index, value in coefficients.items()), Q()) / 252
    center = -inverse_second / 120
    lower, upper = center - remainder, center + remainder
    if lower <= 0 <= upper:
        raise ValueError("the first inverse-moment enclosure does not decide the sign")
    divisor = gcd(endpoint, rational_value)
    result: dict[str, Any] = {
        "status": "certified_nonzero_quadratic_harmonic_form",
        "scope": "One supplied finite integer vector. It certifies the stated sign of B*gamma-A by the quadratic inverse-moment enclosure.",
        "start": start,
        "support_size": len(coefficients),
        "height": max(abs(value) for value in coefficients.values()),
        "ordinary_rows": {"sum_u": str(total), "sum_n_u": str(first_moment)},
        "prime_log_rows_checked": len(log_rows),
        "B": str(endpoint),
        "A": str(rational_value),
        "B_divisible_by_four": endpoint % 4 == 0,
        "gcd_B_A": str(divisor),
        "primitive_pair": [str(endpoint // divisor), str(rational_value // divisor)],
        "inverse_second_moment": show(inverse_second),
        "remainder_upper": show(remainder),
        "B_gamma_minus_A_interval": [show(lower), show(upper)],
        "certified_sign": "positive" if lower > 0 else "negative",
        "conclusion": "This finite form is nonzero. It supplies no controlled infinite sequence and therefore no irrationality proof.",
    }
    if expected:
        for name, value in expected.items():
            if result.get(name) != value:
                raise ValueError(f"pinned field {name} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), ensure_ascii=False, indent=2))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
