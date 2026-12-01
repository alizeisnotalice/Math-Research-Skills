#!/usr/bin/env python3
"""Certify a finite R53 all-input zero-output bound in exact arithmetic.

The input represents the *whole* bounded Hasse family at one dyadic scale.
The script recomputes the prime cells from ``start`` and derives the two
analytic majorants from the R53 endpoint formula.  It proves that every
admissible form has ``A=B=0`` only after the supplied Hasse hypotheses have
already been established by the prime-cell checker.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import floor, isqrt
from pathlib import Path
import sys
from typing import Any

from brent_mcmillan_interval import gamma_interval, integer_log


def text(value: Q | int) -> str:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    return str(value)


# These are public 60-decimal rational bounds.  The checker verifies at every
# invocation that the exact Brent--McMillan B3 enclosure is contained here.
# Keeping the exposed interval modest avoids serializing the enormous
# denominators produced by the B3 finite sums.
GAMMA_LOWER = Q(577215664901532860606512090082402431042159335939923598805767, 10**60)
GAMMA_UPPER = GAMMA_LOWER + Q(1, 10**60)


def rational(raw: Any, name: str) -> Q:
    if isinstance(raw, bool) or not isinstance(raw, (int, str)):
        raise ValueError(f"{name} must be an exact rational string or integer")
    try:
        return Q(str(raw))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def positive_integer(raw: Any, name: str) -> int:
    if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
        raise ValueError(f"{name} must be a positive integer")
    return raw


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * ((limit - p * p) // p + 1)
    return [n for n, flag in enumerate(sieve) if flag]


def cell_data(start: int) -> tuple[list[int], list[int], list[int], int, int]:
    """R53 cells for s=1, including its endpoint convention."""
    primes = [p for p in primes_through(2 * start - 1) if p > start + 1]
    nodes = sorted(set([start - 1, *primes, 2 * start - 1]))
    gaps = [right - left for left, right in zip(nodes, nodes[1:])]
    if not gaps or sum(gaps) != start:
        raise ArithmeticError("prime-cell partition is malformed")
    return primes, nodes, gaps, max(gaps), sum(gap * gap for gap in gaps)


def farey_parents(limit: int, lower: Q, upper: Q) -> tuple[tuple[int, int, int, int], Q]:
    """Return the two Farey parents enclosing gamma through denominator limit."""
    a, b, c, d = 0, 1, 1, 1
    while b + d <= limit:
        numerator, denominator = a + c, b + d
        if numerator < denominator * lower:
            a, b = numerator, denominator
        elif numerator > denominator * upper:
            c, d = numerator, denominator
        else:
            raise ArithmeticError("gamma enclosure is too wide for a strict Farey separation")
    if b * c - a * d != 1 or max(b, d) > limit or b + d <= limit:
        raise ArithmeticError("Farey parents do not certify the requested denominator range")
    separation = min(b * lower - a, c - d * upper)
    if separation <= 0:
        raise ArithmeticError("Farey parents fail to enclose the gamma interval")
    return (a, b, c, d), separation


def parse(raw: dict[str, Any]) -> tuple[int, int, int, dict[str, str]]:
    required = {"start", "height_bound"}
    optional = {"source", "expected", "gamma_b3_n"}
    if not isinstance(raw, dict) or not required <= raw.keys() <= required | optional:
        raise ValueError("input fields are start, height_bound, and optional source, expected, gamma_b3_n")
    start = positive_integer(raw["start"], "start")
    if start < 32 or start & (start - 1):
        raise ValueError("start must be a dyadic integer at least 32")
    height = positive_integer(raw["height_bound"], "height_bound")
    b3_n = raw.get("gamma_b3_n", 138)
    if type(b3_n) is not int or b3_n < 138:
        raise ValueError("gamma_b3_n must be an integer at least 138")
    source = raw.get("source", {})
    if not isinstance(source, dict) or any(
        not isinstance(key, str) or not isinstance(value, str) or len(value) != 64
        or any(ch not in "0123456789abcdef" for ch in value)
        for key, value in source.items()
    ):
        raise ValueError("source must be a SHA-256 map when supplied")
    return start, height, b3_n, source


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    start, height, b3_n, source = parse(raw)
    primes, nodes, gaps, delta, squared_sum = cell_data(start)
    centered_cost = sum(gap * gap // 4 for gap in gaps)
    strict_gate_left = 2 * height * delta
    if strict_gate_left >= start:
        raise ValueError("2*height_bound*max_gap must be strictly below start")

    log_lower, log_upper = integer_log(2, Q(1, 1 << 160))
    b3_lower, b3_upper = gamma_interval(b3_n)
    if not b3_lower < b3_upper:
        raise ArithmeticError("Brent--McMillan gamma enclosure is malformed")
    if not (GAMMA_LOWER <= b3_lower and b3_upper <= GAMMA_UPPER):
        raise ArithmeticError("Brent--McMillan enclosure exceeds the fixed public gamma envelope")
    gamma_lower, gamma_upper = GAMMA_LOWER, GAMMA_UPPER
    j1_start = Q(5, (start + 1) * (2 * start - 3))
    j1_next = Q(5, (start + 2) * (2 * start - 1))
    unit_height = Q(centered_cost) * (1 + log_upper) / (start.bit_length() - 1) / log_lower
    unit_error = Q(13, 480) * centered_cost * (j1_start - j1_next)
    max_endpoint_denominator = floor(height * unit_height)
    if max_endpoint_denominator < 1:
        raise ValueError("the endpoint-size bound is too small to form a nonzero Farey range")
    parents, separation = farey_parents(max_endpoint_denominator, gamma_lower, gamma_upper)
    error = height * unit_error
    if error >= min(Q(1), separation):
        raise ValueError("the form upper bound does not exclude a nonzero integer output")
    a, b, c, d = parents
    result = {
        "status": "all_admissible_outputs_zero",
        "scope": (
            "Finite R53 consequence for every integer input at this one scale that satisfies the full s=1 Hasse "
            "prime-log, harmonic-integrality, and prime-cell hypotheses. This checker derives no such input family."
        ),
        "start": start,
        "height_bound": height,
        "source": source,
        "cell_count": len(gaps),
        "interior_prime_count": len(primes),
        "max_gap_delta": delta,
        "squared_gap_sum": squared_sum,
        "centered_distance_cost": centered_cost,
        "strict_prime_cell_gate": {"left": str(strict_gate_left), "right": str(start), "holds": True},
        "gamma_enclosure": {"method": "Brent--McMillan B3 exact rational enclosure", "n": b3_n,
                            "lower": text(gamma_lower), "upper": text(gamma_upper)},
        "log_two_enclosure": {"lower": text(log_lower), "upper": text(log_upper)},
        "endpoint_coefficient_upper": text(height * unit_height),
        "max_endpoint_denominator": max_endpoint_denominator,
        "farey_parents": {"left": [a, b], "right": [c, d], "determinant": "1",
                          "denominator_sum": b + d},
        "nonzero_form_separation_lower": text(separation),
        "form_error_upper": text(error),
        "zero_output_reason": (
            "For B=0 the strict error bound below one forces A=0. For 1<=|B|<=max_endpoint_denominator, "
            "Farey separation makes |B*gamma-A| exceed form_error_upper, so B*gamma-A cannot be a valid nonzero form."
        ),
        "source_formula": "|B| <= H*C2*(1+log(2))/log(N); |B*gamma-A| <= (13/480)*H*C2*(J1(N)-J1(N+1)).",
    }
    expected = raw.get("expected")
    if expected is not None:
        if not isinstance(expected, dict):
            raise ValueError("expected must be an object")
        for key, value in expected.items():
            if result.get(key) != value:
                raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certificate(json.loads((examples / "hasse-prime-cell-zero-output-r53-n1024.json").read_text()))
    high = certificate(json.loads((examples / "hasse-prime-cell-zero-output-r53-n4194304.json").read_text()))
    bad = json.loads((examples / "hasse-prime-cell-zero-output-r53-height-rejected.json").read_text())
    try:
        certificate(bad)
    except ValueError as error:
        rejected = "strictly below start" in str(error)
    else:
        rejected = False
    return {
        "status": "self-test",
        "n1024_height": accepted["height_bound"],
        "n1024_denominator": accepted["max_endpoint_denominator"],
        "n4194304_height": high["height_bound"],
        "rejected_height_gate": rejected,
        "all_checks_passed": accepted["status"] == high["status"] == "all_admissible_outputs_zero" and rejected,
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
