#!/usr/bin/env python3
"""Exact finite ledger for the protected two-branch sheet check.

The input is a single conditional exploration decision with two possible
continuations. Complex values are pairs of rational strings ``[real, imag]``.
This only audits the finite algebra used in the sign-sheet step of Proposition
3.10; it neither constructs an FK--Ising observable nor proves protection,
crossing estimates, or convergence.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

Complex = tuple[Fraction, Fraction]


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an integer or rational string, not a float/bool")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise ValueError(f"{label} must be an integer or rational string")


def complex_rational(value: Any, label: str) -> Complex:
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{label} must be [real, imag]")
    return rational(value[0], f"{label}[0]"), rational(value[1], f"{label}[1]")


def add(x: Complex, y: Complex) -> Complex:
    return x[0] + y[0], x[1] + y[1]


def scale(c: Fraction, z: Complex) -> Complex:
    return c * z[0], c * z[1]


def square(z: Complex) -> Complex:
    return z[0] * z[0] - z[1] * z[1], 2 * z[0] * z[1]


def sub(x: Complex, y: Complex) -> Complex:
    return x[0] - y[0], x[1] - y[1]


def norm_sq(z: Complex) -> Fraction:
    return z[0] * z[0] + z[1] * z[1]


def real_inner(x: Complex, y: Complex) -> Fraction:
    return x[0] * y[0] + x[1] * y[1]


def show(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def audit(document: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    minimum_probability = rational(document.get("min_branch_probability"), "min_branch_probability")
    minimum_base_norm_sq = rational(document.get("min_base_norm_sq"), "min_base_norm_sq")
    maximum_square_error_sq = rational(document.get("max_square_error_sq"), "max_square_error_sq")
    if not 0 < minimum_probability <= Fraction(1, 2):
        raise ValueError("min_branch_probability must lie in (0, 1/2]")
    if minimum_base_norm_sq <= 0 or maximum_square_error_sq < 0:
        raise ValueError("norm and square-error bounds must be respectively positive and nonnegative")
    base = complex_rational(document.get("base"), "base")
    raw_branches = document.get("branches")
    if not isinstance(raw_branches, list) or len(raw_branches) != 2:
        raise ValueError("branches must contain exactly two alternatives")
    probabilities: list[Fraction] = []
    values: list[Complex] = []
    for index, raw in enumerate(raw_branches):
        if not isinstance(raw, dict):
            raise ValueError(f"branches[{index}] must be an object")
        probabilities.append(rational(raw.get("probability"), f"branches[{index}].probability"))
        values.append(complex_rational(raw.get("value"), f"branches[{index}].value"))
    base_norm_sq = norm_sq(base)
    mean = add(scale(probabilities[0], values[0]), scale(probabilities[1], values[1]))
    mean_exact = mean == base
    probability_sum_exact = sum(probabilities) == 1
    branch_rows: list[dict[str, str | bool | list[str]]] = []
    all_square_close = True
    all_same_sheet = True
    for probability, value in zip(probabilities, values):
        square_error_sq = norm_sq(sub(square(value), square(base)))
        projection = real_inner(value, base)
        square_close = square_error_sq <= maximum_square_error_sq
        same_sheet = projection > 0
        all_square_close = all_square_close and square_close
        all_same_sheet = all_same_sheet and same_sheet
        branch_rows.append({
            "probability": show(probability),
            "value": [show(value[0]), show(value[1])],
            "square_error_sq": show(square_error_sq),
            "square_error_within_budget": square_close,
            "real_projection_onto_base": show(projection),
            "same_sheet_by_positive_projection": same_sheet,
        })
    each_probability_lower_bounded = all(p >= minimum_probability for p in probabilities)
    base_is_protected_from_zero = base_norm_sq >= minimum_base_norm_sq
    accepted = (probability_sum_exact and each_probability_lower_bounded and base_is_protected_from_zero and mean_exact and all_square_close and all_same_sheet)
    result: dict[str, Any] = {
        "scope": "one finite two-branch conditional martingale decision with rational complex values; no FK--Ising construction or scaling claim",
        "source_interface": "Thermal FK--Ising interfaces and massive SLE, Proposition 3.10, physical pp. 15--16",
        "base": [show(base[0]), show(base[1])],
        "base_norm_sq": show(base_norm_sq),
        "minimum_base_norm_sq": show(minimum_base_norm_sq),
        "base_is_protected_from_zero": base_is_protected_from_zero,
        "probability_sum_exact": probability_sum_exact,
        "minimum_branch_probability": show(minimum_probability),
        "each_probability_lower_bounded": each_probability_lower_bounded,
        "conditional_mean": [show(mean[0]), show(mean[1])],
        "conditional_martingale_identity_exact": mean_exact,
        "maximum_square_error_sq": show(maximum_square_error_sq),
        "all_squares_within_budget": all_square_close,
        "all_branches_on_base_sheet": all_same_sheet,
        "branches": branch_rows,
        "status": "PASS" if accepted else "REJECT",
    }
    return result, accepted


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    arguments = parser.parse_args()
    try:
        raw = json.loads(arguments.input.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("top-level JSON must be an object")
        result, accepted = audit(raw)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"REJECT: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if accepted else 2


if __name__ == "__main__":
    raise SystemExit(main())
