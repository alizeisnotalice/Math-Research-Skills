#!/usr/bin/env python3
"""Enclose a checked dyadic Hasse form using exact Gregory moments.

The finite arithmetic input is first checked by
``check_hasse_dyadic_laurent_block``.  This script then applies the compact
Gregory moment identity from the project R47 note.  It returns an enclosure
both for the raw form ``B*gamma-A`` and, when ``A/B=p/q``, for the primitive
error ``q*gamma-p``.  All arithmetic is ``fractions.Fraction`` arithmetic.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
from typing import Any

from check_hasse_dyadic_laurent_block import (  # shared finite-block gates
    certificate as finite_certificate,
    inverse_factorial_weight,
    validate_payload,
)
from enclose_next_hausdorff_moment import solve
from gregory_series_interval import gregory_coefficients


Q = Fraction


def show(value: Q | int) -> str:
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rising(value: Q, count: int) -> Q:
    result = Q(1)
    for offset in range(count):
        result *= value + offset
    return result


def floor_log2(value: Q) -> int:
    if value <= 0:
        raise ValueError("floor_log2 requires a positive rational")
    numerator, denominator = value.numerator, value.denominator
    exponent = numerator.bit_length() - denominator.bit_length()
    if exponent >= 0:
        return exponent if numerator >= denominator << exponent else exponent - 1
    return exponent if (numerator << -exponent) >= denominator else exponent - 1


def as_fraction(text: str) -> Q:
    return Q(text)


def compact_moments(count: int) -> list[Q]:
    """Return b_i=i!/(3/2)_i*|G_{i+1}| for 0<=i<=count."""
    signed = gregory_coefficients(count + 1)
    beta = Q(1)
    values: list[Q] = []
    for index in range(count + 1):
        values.append(beta * abs(signed[index + 1]))
        beta *= Q(2 * index + 2, 2 * index + 3)
    return values


def orthogonal_weights(order: int, initial: int, last: int) -> tuple[list[Q], Q, list[Q]]:
    """Return monic P, h and h*theta_0,...,h*theta_last exactly."""
    base = compact_moments(initial + 2 * order + last)
    factor = rising(Q(3, 2), order)
    moments = [factor * value for value in base[initial:]]
    matrix = [[moments[i + j] for i in range(order)] for j in range(order)]
    lower = solve(matrix, [-moments[order + j] for j in range(order)])
    polynomial = lower + [Q(1)]
    mixed = [sum(coefficient * moments[i + order + j] for i, coefficient in enumerate(polynomial))
             for j in range(last + 1)]
    norm = mixed[0]
    endpoint = sum(polynomial)
    if norm <= 0 or endpoint <= 0 or any(value <= 0 for value in mixed):
        raise ValueError("the checked compact Gregory weights are not positive")
    if any(value / norm > Q(1, endpoint) for value in mixed):
        raise ValueError("the project uniform theta bound failed")
    return polynomial, norm, mixed


def resolve(raw: Any, source: Path) -> tuple[dict[str, Any], int]:
    if not isinstance(raw, dict) or set(raw) != {"block", "gregory_cutoff"}:
        raise ValueError("input must contain exactly block and gregory_cutoff")
    cutoff = raw["gregory_cutoff"]
    if isinstance(cutoff, bool) or not isinstance(cutoff, int):
        raise ValueError("gregory_cutoff must be an integer")
    block = raw["block"]
    if isinstance(block, str):
        path = (source.parent / block).resolve()
        try:
            block = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"could not load block {path}: {error}") from error
    if not isinstance(block, dict):
        raise ValueError("block must be a finite-block object or a relative JSON file name")
    start, order, initial, _limit, _coefficients = validate_payload(block)
    if cutoff < order + initial:
        raise ValueError("gregory_cutoff must be at least order + initial_vanishing")
    return block, cutoff


def enclosure(raw: Any, source: Path) -> dict[str, Any]:
    block, cutoff = resolve(raw, source)
    start, order, initial, _limit, coefficients = validate_payload(block)
    finite = finite_certificate(block)
    A, B = as_fraction(finite["A"]), as_fraction(finite["B"])
    _polynomial, h, mixed = orthogonal_weights(order, initial, cutoff - order - initial)
    endpoint = sum(_polynomial)
    terms = {n: Q(1, n + order) for n in coefficients}
    center = Q()
    radius = Q()
    for degree in range(cutoff + 1):
        coefficient = sum(value * terms[n] for n, value in coefficients.items())
        if degree < initial and coefficient:
            raise ValueError("shared finite checker and Gregory recurrence disagree on initial vanishing")
        if degree >= order + initial:
            center += mixed[degree - order - initial] * coefficient
            radius = h / endpoint * sum(
                abs(value) * term * Q(2 * (order + degree) + 3, 2 * n - 3)
                for n, value in coefficients.items() for term in [terms[n]]
            )
        terms = {
            n: term * Q(2 * (order + degree) + 3, 2 * (n + order + degree + 1))
            for n, term in terms.items()
        }
    raw_lower, raw_upper = sorted((center - radius, center + radius))
    nonzero = raw_lower > 0 or raw_upper < 0
    result: dict[str, Any] = {
        "certificate": "hasse-dyadic-gregory-rational-enclosure",
        "status": "CERTIFIED_NONZERO_ENCLOSURE" if nonzero else "INCONCLUSIVE_CUTOFF",
        "start": start,
        "order": order,
        "initial_vanishing": initial,
        "gregory_cutoff": cutoff,
        "finite_block_status": finite["status"],
        "A": show(A),
        "B": show(B),
        "raw_B_gamma_minus_A": {"lower": show(raw_lower), "upper": show(raw_upper)},
        "weighted_polynomial_norm_h": show(h),
        "uniform_theta_bound": show(Q(1, endpoint)),
        "scope": (
            "A finite rational enclosure derived from the admitted dyadic block and the Gregory moment identity. "
            "It neither constructs an asymptotic family nor proves irrationality of Euler's constant."
        ),
    }
    primitive_lower: Q | None = None
    primitive_upper: Q | None = None
    if B:
        slope = A / B
        p, q = slope.numerator, slope.denominator
        primitive_lower, primitive_upper = sorted((Q(q, 1) / B * raw_lower, Q(q, 1) / B * raw_upper))
        result.update({
            "slope_p": str(p),
            "slope_q": str(q),
            "primitive_q_gamma_minus_p": {"lower": show(primitive_lower), "upper": show(primitive_upper)},
        })
    else:
        result["primitive_scope"] = "B is zero, so no denominator-normalized primitive error is defined."
    if nonzero:
        result["raw_orientation"] = "positive" if raw_lower > 0 else "negative"
        if primitive_lower is not None and primitive_upper is not None:
            low_log = floor_log2(min(abs(primitive_lower), abs(primitive_upper)))
            high_log = floor_log2(max(abs(primitive_lower), abs(primitive_upper)))
            if low_log == high_log:
                result["primitive_error_floor_log2"] = low_log
            else:
                result["primitive_error_floor_log2_bounds"] = [low_log, high_log]
    else:
        result["scope"] = "The finite block is valid, but this requested Gregory cutoff leaves zero in the rigorous enclosure."
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(enclosure(json.loads(args.input.read_text()), args.input), indent=2, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=__import__("sys").stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
