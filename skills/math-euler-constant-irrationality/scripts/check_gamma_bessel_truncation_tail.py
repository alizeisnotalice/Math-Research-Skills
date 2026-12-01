#!/usr/bin/env python3
"""Exact R88--R90 gate for one dyadic Bessel truncation half-line.

This is deliberately a *finite* arithmetic certificate.  Given ``h`` it
checks the reduced rational forms for 6m <= K < 8m, and uses one exact
dyadic/Farey enclosure at K=8m for every later K, where m=2**h.  It never
evaluates gamma numerically.  The analytic Bessel inequalities and the
monotonicity lemma which connect the rational calculation to gamma are stated
in ``references/bessel-log-free-rational-tails.md``.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from math import ceil, floor
from pathlib import Path
import sys
from typing import Any


def text(value: Q | int) -> str:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    return str(value)


def floor_log2(value: Q) -> int:
    """Return floor(log2(value)) for a strictly positive exact rational."""
    if value <= 0:
        raise ValueError("floor_log2 requires a positive rational")
    top = value.numerator.bit_length() - value.denominator.bit_length()
    power = Q(1 << top) if top >= 0 else Q(1, 1 << -top)
    return top if power <= value else top - 1


def harmonic(n: int) -> Q:
    if n < 0:
        raise ValueError("harmonic index must be nonnegative")
    return sum((Q(1, j) for j in range(1, n + 1)), Q())


def moment(z: int, cutoff: int) -> tuple[Q, int, int]:
    """Return R_K(z), D_K(z), B_K(z) by the integer R88 recurrence."""
    denominator, numerator, power = 1, 0, 1
    for j in range(1, cutoff + 1):
        power *= z * z
        numerator = j * j * numerator + j * denominator
        denominator = j * j * denominator + power
    return harmonic(cutoff) - Q(numerator, denominator), denominator, numerator


def tail_bounds(z: int, cutoff: int, ratio_value: Q, denominator: int) -> tuple[Q, Q]:
    """Exact lower/upper bounds for R_infinity(z)-R_K(z) from R88."""
    first = Q(z ** (2 * (cutoff + 1)), (cutoff + 1) ** 2 * denominator)
    ratio = Q(z * z, (cutoff + 2) ** 2)
    gap = harmonic(cutoff + 1) - ratio_value
    if not (0 < ratio < 1 and gap > 0):
        raise ArithmeticError("the Bessel-tail hypotheses failed")
    lower = first * gap / (1 + first / (1 - ratio))
    upper = first * (gap / (1 - ratio) + ratio / ((cutoff + 2) * (1 - ratio) ** 2))
    if not (0 < lower <= upper):
        raise ArithmeticError("the Bessel-tail interval is malformed")
    return lower, upper


def bessel_remainder_bounds(z: int) -> tuple[Q, Q]:
    """Elementary rational bounds for K_0(2z)/I_0(2z)."""
    return Q(4, 11) ** (4 * z) / (6 * z), 10 * Q(3, 8) ** (4 * z)


def outward(lower: Q, upper: Q, bits: int) -> tuple[Q, Q]:
    if bits < 1 or lower > upper:
        raise ValueError("invalid dyadic outward enclosure")
    scale = 1 << bits
    return Q(floor(lower * scale), scale), Q(ceil(upper * scale), scale)


def farey_interval_minimum(lower: Q, upper: Q) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
    """Parents around (lower, upper] and its least-denominator interior mediant.

    Pairs are ``(denominator, numerator)``.  The loop uses only integer
    arithmetic and batched continued-fraction/Farey updates.
    """
    if lower >= upper:
        raise ValueError("a nonempty interval is required")
    left, right = (1, floor(lower)), (0, 1)

    def add(first: tuple[int, int], second: tuple[int, int], count: int = 1) -> tuple[int, int]:
        return first[0] + count * second[0], first[1] + count * second[1]

    def error(vector: tuple[int, int], point: Q) -> Q:
        return vector[0] * point - vector[1]

    while True:
        middle = add(left, right)
        if error(middle, lower) >= 0:
            left = add(left, right, floor(error(left, lower) / -error(right, lower)))
        elif error(middle, upper) < 0:
            right = add(right, left, ceil(-error(right, upper) / error(left, upper)) - 1)
        else:
            break
    if left[0] * right[1] - left[1] * right[0] != 1:
        raise ArithmeticError("Farey parents lost determinant one")
    if not (Q(left[1], left[0]) <= lower < Q(middle[1], middle[0]) <= upper < Q(right[1], right[0])):
        raise ArithmeticError("Farey interval certificate is malformed")
    return left, right, middle


def positive_integer(raw: Any, name: str) -> int:
    if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
        raise ValueError(f"{name} must be a positive integer")
    return raw


def parse(raw: Any) -> tuple[int, int, dict[str, str], dict[str, Any]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required, optional = {"h", "rounding_bits"}, {"expected", "source"}
    if not required <= raw.keys() <= required | optional:
        raise ValueError("input fields are h, rounding_bits, optional expected, and optional source")
    h = positive_integer(raw["h"], "h")
    if h > 8:
        raise ValueError("h above 8 is outside the R90 finite replay range")
    bits = positive_integer(raw["rounding_bits"], "rounding_bits")
    source = raw.get("source", {})
    if not isinstance(source, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in source.items()):
        raise ValueError("source must be a string map when supplied")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object when supplied")
    return h, bits, source, expected


def certificate(raw: Any) -> dict[str, Any]:
    h, rounding_bits, source, expected = parse(raw)
    m, first_cutoff, tail_cutoff = 1 << h, 6 << h, 8 << h
    remainder_lower_m, _ = bessel_remainder_bounds(m)
    _, remainder_upper_2m = bessel_remainder_bounds(2 * m)
    gamma_gap = (h + 1) * remainder_lower_m - h * remainder_upper_2m
    if gamma_gap <= 0:
        raise ArithmeticError("the rational Bessel lower gap is not positive")

    low, _, _ = moment(m, tail_cutoff)
    high, high_denominator, _ = moment(2 * m, tail_cutoff)
    truncation_width = h * tail_bounds(2 * m, tail_cutoff, high, high_denominator)[1]
    required_bits = 9 - floor_log2(truncation_width)
    if rounding_bits < required_bits:
        raise ValueError(f"rounding_bits insufficient: need at least {required_bits}")
    rational_value = (h + 1) * low - h * high
    lower, upper = outward(rational_value - truncation_width, rational_value, rounding_bits)
    left, right, inside = farey_interval_minimum(lower, upper)
    tail_minimum_denominator = inside[0]
    if tail_minimum_denominator * gamma_gap <= 1:
        raise ArithmeticError("tail Farey denominator does not beat the rational Bessel gap")

    # Recompute the finite prefix by the two positive integer recurrences.
    d_m = d_2m = u_m = u_2m = 1
    b_m = b_2m = 0
    harmonic_value = Q()
    prefix_minimum: int | None = None
    prefix_argmin: int | None = None
    for cutoff in range(1, tail_cutoff):
        u_m *= m * m
        u_2m *= (2 * m) ** 2
        b_m, d_m = cutoff * cutoff * b_m + cutoff * d_m, cutoff * cutoff * d_m + u_m
        b_2m, d_2m = cutoff * cutoff * b_2m + cutoff * d_2m, cutoff * cutoff * d_2m + u_2m
        harmonic_value += Q(1, cutoff)
        if cutoff >= first_cutoff:
            value = harmonic_value - (h + 1) * Q(b_m, d_m) + h * Q(b_2m, d_2m)
            denominator = value.denominator
            if denominator * gamma_gap <= 1:
                raise ArithmeticError(f"prefix denominator gate failed at K={cutoff}")
            if prefix_minimum is None or denominator < prefix_minimum:
                prefix_minimum, prefix_argmin = denominator, cutoff
    if prefix_minimum is None or prefix_argmin is None:
        raise ArithmeticError("finite prefix unexpectedly empty")

    all_cutoffs_gap = min(prefix_minimum, tail_minimum_denominator) * gamma_gap
    result = {
        "status": "finite_bessel_tail_certificate",
        "scope": (
            "For this one dyadic center, the R88--R90 lemmas imply A_K-q_K*gamma > 1 for every "
            "K >= 6m, where V_K=A_K/q_K is reduced. This is a finite-center exclusion only; it does "
            "not establish an infinite family, gamma irrationality, or a bound at other centers."
        ),
        "h": h,
        "m": m,
        "source": source,
        "checked_from": first_cutoff,
        "infinite_tail_from": tail_cutoff,
        "rounding_bits": rounding_bits,
        "required_rounding_bits": required_bits,
        "prefix_minimum_denominator_bits": prefix_minimum.bit_length(),
        "prefix_argmin": prefix_argmin,
        "tail_interval": {"lower": text(lower), "upper": text(upper), "strict_right": True},
        "farey_parents_q_a": {"left": list(left), "right": list(right), "determinant": 1},
        "interval_minimum_denominator": tail_minimum_denominator,
        "rational_bessel_gap_lower": text(gamma_gap),
        "all_cutoffs_lower_bound_log2_floor": floor_log2(all_cutoffs_gap),
        "uses_gamma_digits": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    fixture = json.loads((examples / "gamma-bessel-truncation-tail-r90-m16.json").read_text())
    accepted = certificate(fixture)
    low_precision = dict(fixture)
    low_precision["rounding_bits"] = accepted["required_rounding_bits"] - 1
    try:
        certificate(low_precision)
    except ValueError as error:
        rejected = "insufficient" in str(error)
    else:
        rejected = False
    return {
        "status": "self-test",
        "fixture": "gamma-bessel-truncation-tail-r90-m16.json",
        "h": accepted["h"],
        "all_cutoffs_lower_bound_log2_floor": accepted["all_cutoffs_lower_bound_log2_floor"],
        "insufficient_precision_rejected": rejected,
        "all_checks_passed": accepted["status"] == "finite_bessel_tail_certificate" and rejected,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = self_test() if args.self_test else certificate(json.loads(args.input.read_text()))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        if args.self_test and not result["all_checks_passed"]:
            raise SystemExit(1)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
