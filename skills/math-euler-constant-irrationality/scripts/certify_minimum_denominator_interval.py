#!/usr/bin/env python3
"""Certify a rational of least positive denominator in a rational interval.

The input is a JSON object with exact ``lower`` and ``upper`` rational strings
and Boolean ``lower_included`` and ``upper_included`` flags.  The result is a
finite Stern--Brocot/Farey certificate; it makes no assertion about any
particular mathematical constant.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any, Callable


Q = Fraction


def rational_text(value: Q) -> str:
    """Use a stable exact JSON representation for a rational."""
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_rational(value: Any, name: str) -> Q:
    """Accept only integer or exact ``p/q`` JSON strings, never binary floats."""
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an exact rational string or integer, not Boolean")
    if isinstance(value, int):
        return Q(value)
    if not isinstance(value, str) or not value or any(ch.isspace() for ch in value):
        raise ValueError(f"{name} must be an exact integer or p/q string without whitespace")
    try:
        parsed = Q(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from error
    return parsed


def read_case(path: Path) -> dict[str, Any]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read input JSON: {error}") from error
    if not isinstance(raw, dict):
        raise ValueError("input JSON must be an object")
    return raw


def interval_data(raw: dict[str, Any]) -> tuple[Q, Q, bool, bool]:
    required = {"lower", "upper", "lower_included", "upper_included"}
    missing = sorted(required.difference(raw))
    if missing:
        raise ValueError(f"missing required key(s): {', '.join(missing)}")
    unexpected = sorted(set(raw).difference(required))
    if unexpected:
        raise ValueError(f"unexpected key(s): {', '.join(unexpected)}")
    lower = parse_rational(raw["lower"], "lower")
    upper = parse_rational(raw["upper"], "upper")
    lower_included = raw["lower_included"]
    upper_included = raw["upper_included"]
    if type(lower_included) is not bool or type(upper_included) is not bool:
        raise ValueError("lower_included and upper_included must be Boolean")
    if lower >= upper:
        raise ValueError("the interval must satisfy lower < upper")
    return lower, upper, lower_included, upper_included


def contains(value: Q, lower: Q, upper: Q, lower_included: bool, upper_included: bool) -> bool:
    """Return membership in the specified open/closed finite interval."""
    return (value > lower or (lower_included and value == lower)) and (
        value < upper or (upper_included and value == upper)
    )


def strictly_left(value: Q, lower: Q, lower_included: bool) -> bool:
    """Whether value is excluded at or to the left of the lower endpoint."""
    return value < lower or (value == lower and not lower_included)


def strictly_right(value: Q, upper: Q, upper_included: bool) -> bool:
    """Whether value is excluded at or to the right of the upper endpoint."""
    return value > upper or (value == upper and not upper_included)


def largest_true(predicate: Callable[[int], bool]) -> int:
    """Find max k >= 1 with a monotone true-then-false predicate."""
    if not predicate(1):
        raise ArithmeticError("accelerated Stern--Brocot step was not available")
    low, high = 1, 2
    while predicate(high):
        low, high = high, 2 * high
    while low + 1 < high:
        middle = (low + high) // 2
        if predicate(middle):
            low = middle
        else:
            high = middle
    return low


def payload(value: Q) -> dict[str, str]:
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "value": rational_text(value),
    }


def stern_brocot_proper_interval(
    lower: Q, upper: Q, lower_included: bool, upper_included: bool
) -> tuple[Q, Q, Q, list[dict[str, int | str]]]:
    """Return Farey parents and their first admissible mediant in a subinterval of [0,1].

    The interval contains no integer.  Each accelerated update replaces one
    parent by the last of a run of conventional Stern--Brocot mediants.
    """
    if not (Q(0) <= lower < upper <= Q(1)):
        raise ArithmeticError("translated interval is not contained in [0,1]")
    if lower == 0 and lower_included:
        raise ArithmeticError("a contained integer should have been selected first")
    if upper == 1 and upper_included:
        raise ArithmeticError("a contained integer should have been selected first")

    left, right = Q(0), Q(1)
    updates: list[dict[str, int | str]] = []
    while True:
        mediant = Q(left.numerator + right.numerator, left.denominator + right.denominator)
        if contains(mediant, lower, upper, lower_included, upper_included):
            return left, right, mediant, updates
        if strictly_left(mediant, lower, lower_included):
            repetitions = largest_true(
                lambda count: strictly_left(
                    Q(left.numerator + count * right.numerator,
                      left.denominator + count * right.denominator),
                    lower,
                    lower_included,
                )
            )
            left = Q(left.numerator + repetitions * right.numerator,
                     left.denominator + repetitions * right.denominator)
            updates.append({"side": "left", "repetitions": repetitions})
            continue
        if strictly_right(mediant, upper, upper_included):
            repetitions = largest_true(
                lambda count: strictly_right(
                    Q(right.numerator + count * left.numerator,
                      right.denominator + count * left.denominator),
                    upper,
                    upper_included,
                )
            )
            right = Q(right.numerator + repetitions * left.numerator,
                      right.denominator + repetitions * left.denominator)
            updates.append({"side": "right", "repetitions": repetitions})
            continue
        raise ArithmeticError("Stern--Brocot comparison did not classify the mediant")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    """Construct the exact finite minimum-denominator certificate."""
    lower, upper, lower_included, upper_included = interval_data(raw)

    # The first integer at or right of lower, respecting an open integral lower endpoint.
    lower_floor = lower.numerator // lower.denominator
    integer = lower_floor if lower.denominator == 1 and lower_included else lower_floor + 1
    integer_value = Q(integer)
    if contains(integer_value, lower, upper, lower_included, upper_included):
        return {
            "claim_scope": "finite rational-interval minimum-denominator certificate only",
            "interval": {
                "lower": rational_text(lower), "upper": rational_text(upper),
                "lower_included": lower_included, "upper_included": upper_included,
            },
            "method": "integer-first",
            "selected": payload(integer_value),
            "least_positive_denominator": "1",
            "proof": {
                "finite_reason": "A reduced rational has a positive integer denominator. The selected contained integer has denominator 1, so no smaller positive denominator exists.",
                "endpoint_membership_checked": True,
            },
        }

    shift = lower_floor
    translated_lower, translated_upper = lower - shift, upper - shift
    left, right, selected_translated, updates = stern_brocot_proper_interval(
        translated_lower, translated_upper, lower_included, upper_included
    )
    selected = selected_translated + shift
    actual_left, actual_right = left + shift, right + shift
    determinant = actual_left.numerator * actual_right.denominator - actual_left.denominator * actual_right.numerator
    if determinant != -1:
        raise ArithmeticError("Farey-parent determinant was not -1")
    if not strictly_left(actual_left, lower, lower_included):
        raise ArithmeticError("left Farey parent is not excluded below the interval")
    if not strictly_right(actual_right, upper, upper_included):
        raise ArithmeticError("right Farey parent is not excluded above the interval")
    if not contains(selected, lower, upper, lower_included, upper_included):
        raise ArithmeticError("selected mediant is not in the requested interval")
    if selected.denominator != actual_left.denominator + actual_right.denominator:
        raise ArithmeticError("mediant denominator does not equal the parent denominator sum")

    return {
        "claim_scope": "finite rational-interval minimum-denominator certificate only",
        "interval": {
            "lower": rational_text(lower), "upper": rational_text(upper),
            "lower_included": lower_included, "upper_included": upper_included,
        },
        "method": "accelerated Stern--Brocot mediants with Farey parents",
        "integer_shift": str(shift),
        "translated_interval": {
            "lower": rational_text(translated_lower), "upper": rational_text(translated_upper),
        },
        "selected": payload(selected),
        "least_positive_denominator": str(selected.denominator),
        "farey_parents": {
            "left_excluded": payload(actual_left),
            "right_excluded": payload(actual_right),
            "unimodular_determinant": str(determinant),
            "denominator_sum": str(actual_left.denominator + actual_right.denominator),
        },
        "accelerated_updates": updates,
        "proof": {
            "mediant_identity": "selected numerator and denominator are the sums of the corresponding Farey-parent coordinates.",
            "finite_reason": "The determinant -1 makes the parents unimodular Farey neighbours. Every reduced rational strictly between them has denominator at least the sum of their positive denominators. Both parents are excluded on the respective sides of the requested interval, while the mediant is included; hence no interval member has a smaller denominator.",
            "endpoint_membership_checked": True,
        },
    }


def gamma_kernel_certificate(raw: dict[str, Any]) -> dict[str, Any]:
    """Compose this finite geometry tool with the local exact Gregory enclosure.

    This optional adapter deliberately accepts the Gregory program's *input*,
    reruns it, and requires its original logarithms to cancel.  It certifies
    only the denominator exclusion implied by that one strict finite interval.
    """
    from guillera_sondow_gregory_enclosure import certificate as gregory_certificate

    kernel = gregory_certificate(raw)
    if not kernel.get("original_log_terms_cancel"):
        raise ValueError("the Gregory kernel retains logarithm terms and cannot yield a gamma-only interval")
    reduced = kernel.get("reduced_gamma_shift")
    if not isinstance(reduced, dict):
        raise ValueError("the Gregory kernel did not yield a reduced gamma integer form")
    interval = reduced.get("strict_integer_form_interval")
    if not isinstance(interval, list) or len(interval) != 2:
        raise ValueError("the Gregory kernel did not yield a strict integer-form interval")
    p = parse_rational(reduced.get("p"), "kernel reduced p")
    q = parse_rational(reduced.get("q"), "kernel reduced q")
    if p.denominator != 1 or q.denominator != 1 or q <= 0:
        raise ValueError("the Gregory kernel reduced integer form is malformed")
    form_lower = parse_rational(interval[0], "kernel integer-form lower bound")
    form_upper = parse_rational(interval[1], "kernel integer-form upper bound")
    if form_lower >= form_upper:
        raise ValueError("the Gregory kernel strict interval is malformed")
    gamma_lower, gamma_upper = (form_lower + p) / q, (form_upper + p) / q
    geometry = certificate({
        "lower": rational_text(gamma_lower),
        "upper": rational_text(gamma_upper),
        "lower_included": False,
        "upper_included": False,
    })
    selected_denominator = int(geometry["least_positive_denominator"])
    return {
        "claim_scope": "finite gamma-interval denominator exclusion from the supplied exact Gregory kernel only; not an irrationality proof",
        "method": "exact Gregory enclosure followed by accelerated Stern--Brocot certificate",
        "source_integer_form": reduced["integer_form"],
        "strict_gamma_interval": {
            "lower": rational_text(gamma_lower),
            "upper": rational_text(gamma_upper),
            "lower_included": False,
            "upper_included": False,
        },
        "minimum_denominator_certificate": geometry,
        "consequence": {
            "excluded_reduced_denominators_at_most": str(selected_denominator - 1),
            "reason": "Any rational in the strict gamma interval has denominator at least the selected minimum denominator.",
        },
    }


def brute_minimum(
    lower: Q, upper: Q, lower_included: bool, upper_included: bool, maximum_denominator: int
) -> Q | None:
    """Independent bounded enumeration used only by the built-in tests."""
    for denominator in range(1, maximum_denominator + 1):
        start = (lower.numerator * denominator) // lower.denominator - 1
        stop = (upper.numerator * denominator) // upper.denominator + 2
        for numerator in range(start, stop + 1):
            value = Q(numerator, denominator)
            if value.denominator == denominator and contains(value, lower, upper, lower_included, upper_included):
                return value
    return None


def self_test() -> None:
    """Compare the accelerated certificate against an independent small enumeration."""
    endpoints = sorted({Q(numerator, denominator) for denominator in range(1, 8) for numerator in range(-4, 5)})
    cases = 0
    for position in range(len(endpoints) - 1):
        for span in range(1, min(5, len(endpoints) - position)):
            lower, upper = endpoints[position], endpoints[position + span]
            for lower_included in (False, True):
                for upper_included in (False, True):
                    result = certificate({
                        "lower": rational_text(lower), "upper": rational_text(upper),
                        "lower_included": lower_included, "upper_included": upper_included,
                    })
                    selected = Q(result["selected"]["value"])
                    brute = brute_minimum(lower, upper, lower_included, upper_included, 256)
                    if brute is None or brute.denominator != selected.denominator:
                        raise AssertionError(f"brute mismatch for {lower}, {upper}, {lower_included}, {upper_included}: {selected} vs {brute}")
                    cases += 1
    large = certificate({
        "lower": "0", "upper": "1/1000000", "lower_included": False, "upper_included": False,
    })
    if large["selected"]["value"] != "1/1000001" or len(large["accelerated_updates"]) > 2:
        raise AssertionError("large-partial-quotient acceleration failed")
    print(json.dumps({"self_test": "passed", "enumerated_cases": cases, "huge_quotient_case": "1/1000001"}, sort_keys=True))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--input", type=Path, help="exact rational interval JSON input")
    modes.add_argument("--gamma-kernel", type=Path, help="input for the local exact Gregory gamma enclosure")
    modes.add_argument("--self-test", action="store_true", help="run independent exact bounded tests")
    args = parser.parse_args()
    if args.self_test:
        try:
            self_test()
        except (ArithmeticError, AssertionError, ValueError) as error:
            print(f"self-test failure: {error}", file=sys.stderr)
            return 1
        return 0
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = (
            gamma_kernel_certificate(read_case(args.gamma_kernel))
            if args.gamma_kernel is not None
            else certificate(read_case(args.input))
        )
        print(json.dumps(result, indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
