#!/usr/bin/env python3
"""Check a finite rational effective-divisor coefficient certificate exactly.

This verifies a supplied rational point in the finite coefficient system of
Lemma 3.1.  It deliberately does not infer real feasibility from a decimal
approximation or decide effectivity of a divisor outside the supplied support.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from typing import Any


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not a rational number") from error


def check(payload: dict[str, Any]) -> dict[str, Any]:
    required = {"base_coefficients", "principal_columns", "coefficients"}
    if set(payload) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    base_raw = payload["base_coefficients"]
    columns_raw = payload["principal_columns"]
    coefficients_raw = payload["coefficients"]
    if not isinstance(base_raw, list) or not base_raw:
        raise ValueError("base_coefficients must be a nonempty list")
    if not isinstance(columns_raw, list) or not isinstance(coefficients_raw, list):
        raise ValueError("principal_columns and coefficients must be lists")
    if len(columns_raw) != len(coefficients_raw):
        raise ValueError("one coefficient is required for every principal column")
    base = [rational(value, f"base_coefficients[{index}]") for index, value in enumerate(base_raw)]
    columns: list[list[Fraction]] = []
    for column_index, column_raw in enumerate(columns_raw):
        if not isinstance(column_raw, list) or len(column_raw) != len(base):
            raise ValueError(f"principal_columns[{column_index}] has wrong support length")
        column = [rational(value, f"principal_columns[{column_index}][{row_index}]")
                  for row_index, value in enumerate(column_raw)]
        if any(value.denominator != 1 for value in column):
            raise ValueError("principal divisor coefficients must be integers on the fixed support")
        columns.append(column)
    coefficients = [rational(value, f"coefficients[{index}]")
                    for index, value in enumerate(coefficients_raw)]
    effective = [
        coefficient + sum(column[row] * scalar for column, scalar in zip(columns, coefficients))
        for row, coefficient in enumerate(base)
    ]
    negative = [(index, value) for index, value in enumerate(effective) if value < 0]
    if negative:
        detail = ", ".join(f"support[{index}]={value}" for index, value in negative)
        raise ArithmeticError(f"not effective: {detail}")
    return {
        "status": "accepted",
        "coefficients": [str(value) for value in coefficients],
        "effective_coefficients": [str(value) for value in effective],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", help="JSON certificate with finite rational support data")
    args = parser.parse_args()
    try:
        with open(args.certificate, encoding="utf-8") as handle:
            payload = json.load(handle)
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, json.JSONDecodeError, ValueError, ArithmeticError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
