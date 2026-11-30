#!/usr/bin/env python3
"""Check the finite monomial echo list at a terminal one-label surface center."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


class InputError(ValueError):
    pass


def rational(value: object, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact rational")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise InputError(f"{label} is not an exact rational") from error


def positive_integer(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise InputError(f"{label} must be a positive integer")
    return value


def expected_echoes(coefficient: Fraction) -> list[dict[str, str | int]]:
    gap = Fraction(1) - coefficient
    maximum = (gap.denominator - 1) // gap.numerator
    return [
        {
            "order_label": order,
            "order_transverse": 1,
            "log_discrepancy": str(Fraction(1) + order * gap),
        }
        for order in range(1, maximum + 1)
    ]


def check(document: object) -> dict[str, object]:
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    required = (
        "projective_q_factorial_terminal_fourfold",
        "effective_q_cartier_boundary",
        "single_smooth_label_at_generic_surface_center",
        "label_support_is_complete",
    )
    attestations = document.get("attestations")
    if not isinstance(attestations, dict) or any(attestations.get(item) is not True for item in required):
        raise InputError("missing terminal one-label surface attestations")

    coefficient = rational(document.get("boundary_coefficient"), "boundary_coefficient")
    if not Fraction(0) <= coefficient < Fraction(1):
        raise InputError("boundary_coefficient must lie in [0, 1)")
    supplied = document.get("claimed_echoes")
    if not isinstance(supplied, list):
        raise InputError("claimed_echoes must be a list")

    normalized = []
    for index, item in enumerate(supplied):
        if not isinstance(item, dict):
            raise InputError(f"claimed_echoes[{index}] must be an object")
        order = positive_integer(item.get("order_label"), f"claimed_echoes[{index}].order_label")
        transverse = item.get("order_transverse")
        if transverse != 1:
            raise InputError(f"claimed_echoes[{index}].order_transverse must equal 1")
        discrepancy = rational(item.get("log_discrepancy"), f"claimed_echoes[{index}].log_discrepancy")
        normalized.append({"order_label": order, "order_transverse": 1,
                           "log_discrepancy": str(discrepancy)})
    if normalized != sorted(normalized, key=lambda item: item["order_label"]):
        raise InputError("claimed_echoes must be sorted by strictly increasing order_label")
    if len({item["order_label"] for item in normalized}) != len(normalized):
        raise InputError("claimed_echoes must not repeat an order_label")

    expected = expected_echoes(coefficient)
    if normalized != expected:
        raise InputError("claimed_echoes does not equal the complete strict-discrepancy-below-two list")
    return {
        "valid": True,
        "boundary_coefficient": str(coefficient),
        "echo_count": len(expected),
        "echoes": expected,
        "scope": (
            "Finite one-label surface-center enumeration only. Terminality, the SNC chart, and the "
            "claim that these monomial orders exhaust the relevant exceptional valuations are supplied attestations."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        answer = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(answer, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
