#!/usr/bin/env python3
"""Certify the exact product-conditioning KL budget of a supplied zero rectangle.

The reported KL values are symbolic natural-log identities.  The only
inequality is checked exactly after expressing the requested budget in bits.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def fraction(value: object, field: str) -> Fraction:
    if not isinstance(value, str):
        raise ValueError(f"{field} entries must be fraction strings")
    try:
        answer = Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"invalid fraction in {field}: {value}") from error
    if answer <= 0:
        raise ValueError(f"{field} entries must be positive")
    return answer


def indices(value: object, size: int, field: str) -> list[int]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{field} must be a nonempty list")
    if any(type(index) is not int or not 0 <= index < size for index in value):
        raise ValueError(f"{field} contains an out-of-range index")
    if len(set(value)) != len(value):
        raise ValueError(f"{field} has repeated indices")
    return sorted(value)


def validate(payload: object) -> dict:
    if not isinstance(payload, dict) or set(payload) != {
        "rows", "row_weights", "col_weights", "a_rows", "b_cols", "max_kl_bits"
    }:
        raise ValueError(
            "input must contain exactly rows, row_weights, col_weights, a_rows, b_cols, max_kl_bits"
        )
    rows = payload["rows"]
    if not isinstance(rows, list) or not rows or not all(isinstance(row, list) and row for row in rows):
        raise ValueError("rows must be a nonempty rectangular Boolean matrix")
    width = len(rows[0])
    if any(len(row) != width or any(type(entry) is not int or entry not in (0, 1) for entry in row) for row in rows):
        raise ValueError("rows must be a rectangular Boolean matrix")
    row_weights = [fraction(value, "row_weights") for value in payload["row_weights"]]
    col_weights = [fraction(value, "col_weights") for value in payload["col_weights"]]
    if len(row_weights) != len(rows) or len(col_weights) != width:
        raise ValueError("weight lengths must match matrix dimensions")
    if sum(row_weights) != 1 or sum(col_weights) != 1:
        raise ValueError("row_weights and col_weights must each sum to 1")
    a_rows = indices(payload["a_rows"], len(rows), "a_rows")
    b_cols = indices(payload["b_cols"], width, "b_cols")
    budget_bits = payload["max_kl_bits"]
    if type(budget_bits) is not int or budget_bits < 0:
        raise ValueError("max_kl_bits must be a nonnegative integer")
    if any(rows[row][column] for row in a_rows for column in b_cols):
        raise ValueError("the supplied rectangle is not zero-monochromatic")
    row_mass = sum((row_weights[row] for row in a_rows), Fraction())
    col_mass = sum((col_weights[column] for column in b_cols), Fraction())
    rectangle_mass = row_mass * col_mass
    lower_mass = Fraction(1, 2**budget_bits)
    budget_verified = rectangle_mass >= lower_mass
    return {
        "shape": [len(rows), width],
        "zero_rectangle": {"rows": a_rows, "columns": b_cols},
        "row_conditioning_mass_exact": str(row_mass),
        "column_conditioning_mass_exact": str(col_mass),
        "rectangle_product_mass_exact": str(rectangle_mass),
        "minimum_mass_for_budget_exact": str(lower_mass),
        "max_kl_bits": budget_bits,
        "conditional_kl_nats": {
            "row": f"log(1/({row_mass}))",
            "column": f"log(1/({col_mass}))",
            "product": f"log(1/({rectangle_mass}))",
            "additivity_identity": "D_KL(mu_X[A] x mu_Y[B] || mu_X x mu_Y) = D_KL(mu_X[A] || mu_X) + D_KL(mu_Y[B] || mu_Y)",
        },
        "budget_identity": f"D_KL(conditioned product || original product) <= {budget_bits} * log(2)",
        "budget_verified_exactly": budget_verified,
        "scope": (
            "A supplied finite full-support product law and zero rectangle. The checker certifies the "
            "conditioning identity and a dyadic KL budget, not the source's existence theorem or KL stability."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        output = validate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0 if output["budget_verified_exactly"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
