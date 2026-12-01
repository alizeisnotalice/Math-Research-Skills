#!/usr/bin/env python3
"""Classify finite p-adic cancellation between two exact rational terms.

The bounded part of this diagnostic intentionally stops after the requested
number of p-adic unit digits.  Thus it reports ``unresolved-at-requested-
digits`` when all of those digits cancel, even though the separate exact gcd
audit can of course reduce the displayed rational sum further.  This avoids
mistaking a finite residue computation for an unlimited p-adic conclusion.

Inputs are either two rational strings or the finite Aptekarev decomposition
``3 H_n + G_n/F_n``.  The latter adapter uses the existing public recurrence
and deliberately has no dependency on a private digit theorem.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import sys
from typing import Any

from aptekarev_factorial_normalized import direct_raw_pair, harmonic_prefix, normalize_from_raw
from aptekarev_reduced_prime_audit import valuation as v_p
from check_aptekarev_mixed_forms import is_prime, recurrence_pairs


def integer(value: Any, name: str, lower: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < lower:
        raise ValueError(f"{name} must be an integer at least {lower}")
    return value


def rational_valuation(value: Fraction, p: int) -> int | None:
    numerator = v_p(value.numerator, p)
    if numerator is None:
        return None
    denominator = v_p(value.denominator, p)
    assert denominator is not None
    return numerator - denominator


def rational_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_rational(value: Any, name: str) -> Fraction:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{name} must be a nonempty exact rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def aptekarev_terms(n: int) -> tuple[Fraction, Fraction, dict[str, str]]:
    """Return the two finite terms after independent recurrence and sum checks."""
    harmonics = harmonic_prefix(2 * n)
    raw = recurrence_pairs(n)[n]
    if raw != direct_raw_pair(n, harmonics):
        raise ArithmeticError("public recurrence and binomial-harmonic sum disagree")
    numerator, denominator = raw
    f, g = normalize_from_raw(n, raw, harmonics)
    return 3 * harmonics[n], Fraction(g, f), {
        "index": str(n), "P": str(numerator), "Q": str(denominator), "F": str(f), "G": str(g),
    }


def parse_input(path: Path) -> tuple[Fraction, Fraction, int, int, dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    mode = data.get("mode")
    p = integer(data.get("prime"), "prime", 2)
    digits = integer(data.get("digits", 8), "digits", 1)
    if not is_prime(p):
        raise ValueError("prime must be prime")
    if mode == "rational-terms":
        if set(data) - {"mode", "prime", "digits", "first", "second"}:
            raise ValueError("rational-terms fields are mode, prime, digits, first, second")
        return parse_rational(data.get("first"), "first"), parse_rational(data.get("second"), "second"), p, digits, {"mode": mode}
    if mode == "aptekarev":
        if set(data) - {"mode", "prime", "digits", "index"}:
            raise ValueError("aptekarev fields are mode, prime, digits, index")
        n = integer(data.get("index"), "index", 0)
        first, second, adapter = aptekarev_terms(n)
        return first, second, p, digits, {"mode": mode, "adapter": adapter}
    raise ValueError("mode must be rational-terms or aptekarev")


def unit_residue(value: Fraction, p: int, digits: int) -> int:
    valuation = rational_valuation(value, p)
    if valuation is None:
        raise ValueError("zero has no p-adic unit")
    numerator_power = v_p(value.numerator, p)
    denominator_power = v_p(value.denominator, p)
    assert numerator_power is not None and denominator_power is not None
    numerator = value.numerator // (p ** numerator_power)
    denominator = value.denominator // (p ** denominator_power)
    modulus = p ** digits
    return (numerator * pow(denominator % modulus, -1, modulus)) % modulus


def exact_gcd_audit(first: Fraction, second: Fraction, p: int) -> dict[str, Any]:
    """Keep exact common-denominator reduction distinct from the digit test."""
    raw_numerator = first.numerator * second.denominator + second.numerator * first.denominator
    raw_denominator = first.denominator * second.denominator
    common = gcd(raw_numerator, raw_denominator)
    reduced_numerator = raw_numerator // common
    reduced_denominator = raw_denominator // common
    return {
        "raw_numerator": str(raw_numerator),
        "raw_denominator": str(raw_denominator),
        "gcd": str(common),
        "gcd_p_valuation": v_p(common, p),
        "reduced_numerator": str(reduced_numerator),
        "reduced_denominator": str(reduced_denominator),
        "exact_sum_valuation": rational_valuation(Fraction(reduced_numerator, reduced_denominator), p),
        "interpretation": "This exact gcd reduction is a cross-check, not a license to replace an exhausted finite-digit decision by a p-adic proof.",
    }


def diagnose(first: Fraction, second: Fraction, p: int, digits: int, context: dict[str, Any]) -> dict[str, Any]:
    first_v = rational_valuation(first, p)
    second_v = rational_valuation(second, p)
    comparison: dict[str, Any] = {
        "prime": p,
        "requested_unit_digits": digits,
        "first_valuation": first_v,
        "second_valuation": second_v,
    }
    if first_v is None or second_v is None or first_v != second_v:
        finite_sum_v = second_v if first_v is None else first_v if second_v is None else min(first_v, second_v)
        comparison.update({
            "equal_order": False,
            "finite_digit_decision": "dominant-term-or-zero",
            "certified_sum_valuation": finite_sum_v,
            "sum_valuation_lower_bound": finite_sum_v,
        })
    else:
        modulus = p ** digits
        first_unit = unit_residue(first, p, digits)
        second_unit = unit_residue(second, p, digits)
        unit_sum = (first_unit + second_unit) % modulus
        comparison.update({
            "equal_order": True,
            "common_valuation": first_v,
            "unit_modulus": str(modulus),
            "first_unit_residue": str(first_unit),
            "second_unit_residue": str(second_unit),
            "unit_sum_residue": str(unit_sum),
        })
        if unit_sum == 0:
            comparison.update({
                "finite_digit_decision": "unresolved-at-requested-digits",
                "certified_sum_valuation": None,
                "sum_valuation_lower_bound": first_v + digits,
                "reason": "Every requested unit digit cancels; request more digits before claiming the next valuation.",
            })
        else:
            cancellation = v_p(unit_sum, p)
            assert cancellation is not None and cancellation < digits
            comparison.update({
                "finite_digit_decision": "certified-cancellation-order",
                "cancellation_order": cancellation,
                "certified_sum_valuation": first_v + cancellation,
                "sum_valuation_lower_bound": first_v + cancellation,
            })
    return {
        "certificate": "finite-rational-padic-cancellation-v1",
        "input_context": context,
        "first_term": rational_text(first),
        "second_term": rational_text(second),
        "p_adic_comparison": comparison,
        "exact_gcd_audit": exact_gcd_audit(first, second, p),
        "scope": (
            "Finite exact arithmetic only. The bounded unit-residue decision and the exact gcd audit are reported separately. "
            "Neither establishes irrationality of Euler's constant or any asymptotic noncancellation statement."
        ),
    }


def self_test() -> None:
    two_digit = diagnose(Fraction(1, 25), Fraction(-26, 25), 5, 4, {"mode": "self-test"})
    assert two_digit["p_adic_comparison"]["finite_digit_decision"] == "certified-cancellation-order"
    assert two_digit["p_adic_comparison"]["certified_sum_valuation"] == 0
    exhausted = diagnose(Fraction(1, 25), Fraction(624, 25), 5, 4, {"mode": "self-test"})
    assert exhausted["p_adic_comparison"]["finite_digit_decision"] == "unresolved-at-requested-digits"
    fixture = Path(__file__).parent.parent / "examples" / "aptekarev-padic-equal-order.json"
    aptekarev = diagnose(*parse_input(fixture))
    assert aptekarev["p_adic_comparison"]["equal_order"]
    assert aptekarev["exact_gcd_audit"]["exact_sum_valuation"] == 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input_json is not None:
                raise ValueError("--self-test takes no input")
            self_test()
            print(json.dumps({"self_test": "passed"}, sort_keys=True))
            return 0
        if arguments.input_json is None:
            raise ValueError("input_json is required unless --self-test is selected")
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        first, second, p, digits, context = parse_input(arguments.input_json)
        print(json.dumps(diagnose(first, second, p, digits, context), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
