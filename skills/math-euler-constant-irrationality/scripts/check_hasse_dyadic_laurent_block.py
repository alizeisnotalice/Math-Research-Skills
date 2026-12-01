#!/usr/bin/env python3
"""Check finite bounded-parameter Laurent blocks for Euler's constant exactly.

The input contains integer u_n on one dyadic support [N,2N), an order s,
the number k of initial inverse-factorial coefficients forced to vanish, and
an optional exact tail limit.  It checks every finite arithmetic row from the
ordinary-index construction, then either proves the supplied rational tail
sign test or reports that the chosen finite tail did not decide it.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import comb, gcd, lcm
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def show(value: Q | int) -> str:
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def factors(number: int) -> dict[int, int]:
    answer: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            answer[divisor] = answer.get(divisor, 0) + 1
            number //= divisor
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        answer[number] = 1
    return answer


def harmonic(number: int) -> Q:
    return sum((Q(1, index) for index in range(1, number + 1)), Q())


def rising(value: Q, count: int) -> Q:
    answer = Q(1)
    for offset in range(count):
        answer *= value + offset
    return answer


def shift_weight(n: int, order: int, shift: int) -> int:
    answer = (-2) ** shift
    for index in range(shift):
        answer *= 2 * n + 2 * index - 1
    for index in range(shift, order):
        answer *= n + index
    return answer


def inverse_factorial_weight(n: int, order: int, index: int) -> Q:
    return rising(Q(2 * order + 3, 2), index) / rising(Q(n + order), index + 1)


def validate_payload(raw: Any) -> tuple[int, int, int, int, dict[int, int]]:
    required = {"start", "order", "initial_vanishing", "tail_limit", "coefficients"}
    if not isinstance(raw, dict) or set(raw) != required:
        raise ValueError("input must contain exactly start, order, initial_vanishing, tail_limit, coefficients")
    start, order, initial, limit = (raw[name] for name in ("start", "order", "initial_vanishing", "tail_limit"))
    if any(isinstance(value, bool) or not isinstance(value, int) for value in (start, order, initial, limit)):
        raise ValueError("start, order, initial_vanishing, tail_limit must be integers")
    if start < 2 or order < 1 or initial < 0 or limit < order + initial:
        raise ValueError("require start >= 2, order >= 1, initial_vanishing >= 0, tail_limit >= order + initial_vanishing")
    raw_coefficients = raw["coefficients"]
    if not isinstance(raw_coefficients, dict) or not raw_coefficients:
        raise ValueError("coefficients must be a nonempty object indexed by ordinary n")
    coefficients: dict[int, int] = {}
    for key, value in raw_coefficients.items():
        try:
            n = int(key)
        except (TypeError, ValueError) as error:
            raise ValueError(f"coefficient index {key!r} is not an integer") from error
        if str(n) != key or isinstance(value, bool) or not isinstance(value, str):
            raise ValueError("coefficient indices and values must be canonical integer strings")
        try:
            coefficient = int(value)
        except ValueError as error:
            raise ValueError(f"coefficient at {n} is not an integer") from error
        if str(coefficient) != value:
            raise ValueError(f"coefficient at {n} is not canonical")
        if not start <= n < 2 * start:
            raise ValueError(f"coefficient index {n} lies outside [start, 2*start)")
        if n < order + 2:
            raise ValueError("support indices must be at least order + 2 for the tail bound")
        if coefficient:
            coefficients[n] = coefficient
    if not coefficients:
        raise ValueError("at least one coefficient must be nonzero")
    return start, order, initial, limit, coefficients


def tail_bound(coefficients: dict[int, int], order: int, initial: int, degree: int) -> Q:
    leading_degree = order + initial
    total = Q()
    for n, coefficient in coefficients.items():
        factor = inverse_factorial_weight(n, order, degree + 1)
        for index in range(1, order + 2):
            factor *= Q(2 * (n + order + degree + 2 - index), 2 * n - 1 - 2 * index)
        total += abs(coefficient) * factor
    return comb(order + degree + 1 - leading_degree, order) * total


def certificate(raw: Any) -> dict[str, Any]:
    start, order, initial, limit, coefficients = validate_payload(raw)
    moment_rows = [sum(Q(value) * n ** exponent for n, value in coefficients.items()) for exponent in range(order)]
    if any(moment_rows):
        raise ValueError("the first ordinary moment rows do not vanish, so y^order does not divide C")

    blocks = []
    for shift in range(order + 1):
        logs: dict[int, int] = {}
        A, B = Q(), Q()
        for n, value in coefficients.items():
            weight = shift_weight(n, order, shift) * value
            B += weight
            A += weight * harmonic(n + shift - 1)
            for prime, exponent in factors(n + shift).items():
                logs[prime] = logs.get(prime, 0) + weight * exponent
        if any(logs.values()):
            raise ValueError(f"shift {shift} has a nonzero prime-log row")
        blocks.append({"shift": shift, "A": show(A), "B": show(B), "prime_rows": len(logs)})
    A0, B0 = Q(blocks[0]["A"]), Q(blocks[0]["B"])
    for block in blocks:
        shift = block["shift"]
        if Q(block["A"]) != (-4) ** shift * A0 or Q(block["B"]) != (-4) ** shift * B0:
            raise ValueError("the harmonic or endpoint shifts fail the exact (-4)^j identity")

    leading_degree = order + initial
    coefficients_series = [sum(Q(value) * inverse_factorial_weight(n, order, degree)
                               for n, value in coefficients.items()) for degree in range(limit + 1)]
    if any(coefficients_series[:initial]):
        raise ValueError("the required initial inverse-factorial coefficients do not vanish")
    leading = coefficients_series[leading_degree]
    orientation = 0 if not leading else (1 if leading > 0 else -1)
    partial = abs(leading)
    selected: int | None = None
    margin: Q | None = None
    for degree in range(leading_degree, limit + 1):
        if degree > leading_degree:
            partial += comb(order + degree - leading_degree, order) * min(Q(), orientation * coefficients_series[degree])
        bound = tail_bound(coefficients, order, initial, degree)
        if orientation and partial > bound:
            selected, margin = degree, partial - bound
            break
    common_scale = lcm(B0.denominator, A0.denominator)
    result: dict[str, Any] = {
        "certificate": "hasse-dyadic-bounded-parameter-block",
        "start": start,
        "order": order,
        "initial_vanishing": initial,
        "support_size": len(coefficients),
        "common_integral_scale": str(common_scale),
        "B": show(B0),
        "A": show(A0),
        "A_integral_at_input_normalization": A0.denominator == 1,
        "blocks": blocks,
        "leading_inverse_factorial_degree": leading_degree,
        "leading_inverse_factorial_coefficient": show(leading),
        "orientation": "zero" if orientation == 0 else ("positive" if orientation > 0 else "negative"),
        "tail_limit": limit,
    }
    if selected is None:
        result.update({
            "status": "inconclusive_tail_test",
            "scope": "all finite arithmetic rows passed; the selected rational tail cutoff did not certify a sign",
        })
    else:
        result.update({
            "status": "certified_nonzero_finite_block",
            "certifying_series_degree": selected,
            "tail_margin": show(margin),
            "conclusion": "The rational inverse-factorial tail test certifies B gamma - A has the displayed orientation.",
            "scope": "This certifies one finite form. The output records whether A is already integral. It does not give an infinite family with a controlled coefficient height or prove irrationality of Euler's constant.",
        })
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
