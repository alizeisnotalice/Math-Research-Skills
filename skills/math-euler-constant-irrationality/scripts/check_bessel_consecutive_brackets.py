#!/usr/bin/env python3
"""Exact finite R94 consecutive-centre Bessel brackets for Euler's constant.

The check combines the R93 least-term bracket at each centre with four
remote rational harmonic moments.  Their coefficient product cancels the
logarithm exactly.  An independently computed Euler--Maclaurin interval is
then used to verify containment and strict nesting on a supplied finite run
of consecutive centres.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
from typing import Any

from check_bessel_minimal_term_brackets import (
    floor_log2,
    gamma_euler_maclaurin_interval,
    moment,
    normalized_bracket,
)
from certify_minimum_denominator_interval import certificate as minimum_denominator_certificate


def fraction_text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def positive_integer(raw: Any, name: str) -> int:
    if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
        raise ValueError(f"{name} must be a positive integer")
    return raw


def remote_weights(m: int) -> dict[int, int]:
    """Return the combined remote-moment weights from the R94 construction."""
    if m < 2:
        raise ValueError("R94 consecutive brackets require m at least two")
    exponent = m.bit_length() - 1
    dyadic_base = 1 << exponent
    multiplier = (3 * m + dyadic_base - 1) // dyadic_base
    raw = ((3 * m, exponent), (6 * m, -exponent),
           (multiplier * dyadic_base, 1), (multiplier * m, -1))
    weights: dict[int, int] = {}
    for argument, weight in raw:
        weights[argument] = weights.get(argument, 0) + weight
    return {argument: weight for argument, weight in sorted(weights.items()) if weight}


def verify_log_cancellation(m: int, weights: dict[int, int]) -> None:
    """Check both exact cancellations, including coincident remote arguments."""
    if sum(weights.values()) != 0:
        raise ArithmeticError("remote weights did not cancel the constant term")
    product = Q(m)
    for argument, weight in weights.items():
        if not 3 * m <= argument <= 6 * m:
            raise ArithmeticError("remote Bessel argument left the prescribed range")
        product *= Q(argument) ** weight
    if product != 1:
        raise ArithmeticError("remote weights did not cancel log(m) exactly")


def bracket(m: int) -> tuple[Q, Q, dict[int, int]]:
    """Return the exact R94 endpoints and its combined remote weights."""
    midpoint, radius = normalized_bracket(m, 6 * m)
    weights = remote_weights(m)
    verify_log_cancellation(m, weights)
    for argument, weight in weights.items():
        midpoint += weight * moment(argument, 4 * argument)[0]
    lower, upper = midpoint - radius, midpoint + radius
    if not lower < upper:
        raise ArithmeticError("R94 bracket has nonpositive width")
    return lower, upper, weights


def parse(raw: Any) -> tuple[int, int, int, bool, dict[str, str], dict[str, Any]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required, optional = {"start", "end", "rounding_bits"}, {"verify_gamma", "source", "expected"}
    if not required <= raw.keys() <= required | optional:
        raise ValueError("input fields are start, end, rounding_bits, optional verify_gamma, source and expected")
    start = positive_integer(raw["start"], "start")
    end = positive_integer(raw["end"], "end")
    rounding_bits = positive_integer(raw["rounding_bits"], "rounding_bits")
    if start < 2 or end < start:
        raise ValueError("start must be at least two and end must be at least start")
    verify_gamma = raw.get("verify_gamma", True)
    if type(verify_gamma) is not bool:
        raise ValueError("verify_gamma must be Boolean when supplied")
    source, expected = raw.get("source", {}), raw.get("expected", {})
    if not isinstance(source, dict) or any(not isinstance(key, str) or not isinstance(value, str) for key, value in source.items()):
        raise ValueError("source must be a string map when supplied")
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return start, end, rounding_bits, verify_gamma, source, expected


def certificate(raw: Any) -> dict[str, Any]:
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    start, end, rounding_bits, verify_gamma, source, expected = parse(raw)
    exact_rows: list[tuple[int, Q, Q, dict[int, int]]] = []
    required_bits = 1
    for m in range(start, end + 1):
        lower, upper, weights = bracket(m)
        radius = (upper - lower) / 2
        required_bits = max(required_bits, 48 - floor_log2(radius))
        exact_rows.append((m, lower, upper, weights))
    if verify_gamma and rounding_bits < required_bits:
        raise ValueError(f"rounding_bits insufficient: need at least {required_bits}")

    gamma_interval = gamma_euler_maclaurin_interval(rounding_bits) if verify_gamma else None
    rows = []
    summary_rows = []
    nesting = []
    previous: tuple[int, Q, Q] | None = None
    for m, lower, upper, weights in exact_rows:
        if gamma_interval is not None:
            gamma_lower, gamma_upper = gamma_interval
            if not (lower < gamma_lower <= gamma_upper < upper):
                raise ArithmeticError("independent Euler--Maclaurin interval does not lie strictly in an R94 bracket")
        if previous is not None:
            previous_m, previous_lower, previous_upper = previous
            if not (previous_lower < lower < upper < previous_upper):
                raise ArithmeticError("successive R94 brackets are not strictly nested")
            nesting.append([previous_m, m])
        radius = (upper - lower) / 2
        minimum = minimum_denominator_certificate({
            "lower": fraction_text(lower),
            "upper": fraction_text(upper),
            "lower_included": True,
            "upper_included": True,
        })
        rows.append({
            "m": m,
            "remote_weights": [[argument, weight] for argument, weight in weights.items()],
            "log_cancellation_ratio": "1",
            "bracket_width_log2_floor": floor_log2(2 * radius),
            "exact_closed_interval": minimum["interval"],
            "least_positive_denominator": minimum["least_positive_denominator"],
            "least_rational": minimum["selected"],
            "farey_parents": minimum.get("farey_parents"),
        })
        summary_rows.append({
            "m": m,
            "remote_weights": [[argument, weight] for argument, weight in weights.items()],
            "log_cancellation_ratio": "1",
            "bracket_width_log2_floor": floor_log2(2 * radius),
            "least_positive_denominator": minimum["least_positive_denominator"],
        })
        previous = m, lower, upper

    result = {
        "status": "finite_r94_consecutive_bessel_brackets",
        "scope": (
            "A finite exact certificate for the displayed consecutive centres. It verifies the R94 "
            "remote logarithm cancellation, strict nesting within this finite run and exact closed-interval "
            "Farey data. " + (
                "It also strictly contains an independent gamma interval. " if verify_gamma else
                "Gamma containment was not requested. "
            ) + "It does not prove eventual nesting, unbounded minimum denominators or the irrationality of gamma."
        ),
        "start": start,
        "end": end,
        "rounding_bits": rounding_bits,
        "required_rounding_bits": required_bits if verify_gamma else None,
        "gamma_containment_checked": verify_gamma,
        "source": source,
        "rows": rows,
        "summary_rows": summary_rows,
        "strict_nesting_pairs": nesting,
        "independent_gamma_enclosure": "exact Euler--Maclaurin with rational atanh-series log bounds" if verify_gamma else None,
        "uses_gamma_digits": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certificate(json.loads((examples / "bessel-consecutive-brackets-cross-dyadic.json").read_text(encoding="utf-8")))
    rejected_input = json.loads((examples / "bessel-consecutive-brackets-cross-dyadic.json").read_text(encoding="utf-8"))
    rejected_input["rounding_bits"] = accepted["required_rounding_bits"] - 1
    try:
        certificate(rejected_input)
    except ValueError as error:
        rejected = "insufficient" in str(error)
    else:
        rejected = False
    single_input = json.loads((examples / "bessel-consecutive-brackets-cross-dyadic.json").read_text(encoding="utf-8"))
    single_input["end"] = single_input["start"]
    single_input.pop("expected")
    single = certificate(single_input)
    high_centre = certificate(json.loads((examples / "bessel-consecutive-brackets-m100-endpoints.json").read_text(encoding="utf-8")))
    return {
        "status": "self-test",
        "fixture": "bessel-consecutive-brackets-cross-dyadic.json",
        "strict_nesting_pairs": accepted["strict_nesting_pairs"],
        "single_centre_has_no_pair": single["strict_nesting_pairs"] == [],
        "m100_endpoint_and_farey_certificate": high_centre["rows"][0]["farey_parents"] is not None,
        "insufficient_precision_rejected": rejected,
        "all_checks_passed": accepted["status"] == "finite_r94_consecutive_bessel_brackets" and rejected and single["strict_nesting_pairs"] == [] and high_centre["rows"][0]["farey_parents"] is not None,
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
        result = self_test() if args.self_test else certificate(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        if args.self_test and not result["all_checks_passed"]:
            raise SystemExit(1)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
