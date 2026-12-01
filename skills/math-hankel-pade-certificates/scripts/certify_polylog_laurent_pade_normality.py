#!/usr/bin/env python3
"""Certify one Laurent--Pade instance for a single polylogarithm exactly.

For r >= 1, this program uses
    Li_r(1/z) = sum_{k>=0} 1/(k+1)^r z^(-k-1).
It builds the Laurent--Pade pair of weight n by exact rational arithmetic.
Kawashima's Proposition 6.7 supplies the source-derived non-vanishing
statement for this particular family.  This executable only constructs and
checks the requested finite instance.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from hankel_pade_certificate import determinant, show, solve_unique


Q = Fraction


def integer(value: Any, label: str) -> int:
    if isinstance(value, bool):
        raise ValueError(f"{label} must be an integer")
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        try:
            parsed = int(value)
        except ValueError as error:
            raise ValueError(f"{label} must be an integer") from error
        if str(parsed) == value:
            return parsed
    raise ValueError(f"{label} must be an integer")


def parse(raw: Any) -> tuple[int, int]:
    if not isinstance(raw, dict) or set(raw) != {"polylog_order", "pade_order"}:
        raise ValueError("input must contain exactly polylog_order and pade_order")
    polylog_order = integer(raw["polylog_order"], "polylog_order")
    pade_order = integer(raw["pade_order"], "pade_order")
    if polylog_order < 1:
        raise ValueError("polylog_order must be at least 1")
    if pade_order < 0:
        raise ValueError("pade_order must be nonnegative")
    return polylog_order, pade_order


def coefficients(polylog_order: int, through: int) -> list[Q]:
    return [Q(1, (index + 1) ** polylog_order) for index in range(through + 1)]


def hankel_matrix(values: list[Q], rows: int, columns: int) -> list[list[Q]]:
    return [[values[row + column] for column in range(columns)] for row in range(rows)]


def certificate(polylog_order: int, pade_order: int) -> dict[str, Any]:
    # H_(n+1,n) has n+1 rows and n+1 columns.  The source uses these
    # coefficients for Li_r(1/z), whose first term is z^(-1).
    values = coefficients(polylog_order, 2 * pade_order)
    normality_hankel = determinant(hankel_matrix(values, pade_order + 1, pade_order + 1))
    if not normality_hankel:
        raise ArithmeticError("source-specialized Hankel determinant vanished")

    if pade_order == 0:
        p = [Q(1)]
        q: list[Q] = []
        smaller_hankel = Q(1)
    else:
        smaller_matrix = hankel_matrix(values, pade_order, pade_order)
        smaller_hankel = determinant(smaller_matrix)
        if not smaller_hankel:
            raise ArithmeticError("principal source-specialized Hankel determinant vanished")
        # The kernel of H_(n,n) is one dimensional.  Fix p_n=1.
        p = solve_unique(smaller_matrix, [-values[row + pade_order] for row in range(pade_order)]) + [Q(1)]
        # Q=phi_f((P(z)-P(t))/(z-t)); its degree is at most n-1.
        q = [sum((p[index] * values[index - 1 - degree]
                  for index in range(degree + 1, pade_order + 1)), Q())
             for degree in range(pade_order)]

    # Coefficients of P(z) Li_r(1/z)-Q(z) at z^(-j), j >= 1.
    remainder = [sum((p[index] * values[j + index - 1]
                     for index in range(pade_order + 1)), Q())
                 for j in range(1, pade_order + 2)]
    if any(remainder[:pade_order]):
        raise ArithmeticError("Laurent--Pade cancellation failed before the required order")
    leading = remainder[pade_order]
    expected = normality_hankel / smaller_hankel
    if leading != expected:
        raise ArithmeticError("leading Laurent remainder does not equal the Hankel determinant ratio")

    return {
        "arithmetic": "exact fractions.Fraction arithmetic",
        "series": "Li_r(1/z)=sum_{k>=0} z^(-k-1)/(k+1)^r",
        "polylog_order_r": polylog_order,
        "pade_order_n": pade_order,
        "normality_hankel_H_n_plus_1_n": show(normality_hankel),
        "principal_hankel_H_n": show(smaller_hankel),
        "P_coefficients_low_to_high": [show(value) for value in p],
        "Q_coefficients_low_to_high": [show(value) for value in q],
        "remainder_zero_coefficients_at_z_to_minus_1_through_z_to_minus_n": all(value == 0 for value in remainder[:pade_order]),
        "first_remainder_power": -(pade_order + 1),
        "first_remainder_coefficient": show(leading),
        "hankel_ratio_H_n_plus_1_n_over_H_n": show(expected),
        "finite_instance_scope": "The displayed P, Q, determinant, and Laurent remainder are checked for this r,n only.",
        "source_family_scope": "Kawashima, arXiv:2511.10057v1, Lemma 6.6 and Proposition 6.7, proves normality for Li_r(1/z) for every integer r>=1 and n>=0. This does not give an irrationality result or an Euler--Mascheroni constant consequence.",
    }


def self_test() -> dict[str, Any]:
    zero = certificate(1, 0)
    positive = certificate(2, 3)
    assert zero["normality_hankel_H_n_plus_1_n"] == "1"
    assert positive["normality_hankel_H_n_plus_1_n"] == "10849/451584000000"
    assert positive["principal_hankel_H_n"] == "647/4665600"
    assert positive["first_remainder_coefficient"] == "878769/5072480000"
    return {"status": "self-test", "all_checks_passed": True}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    command = parser.add_mutually_exclusive_group(required=True)
    command.add_argument("--input", type=Path)
    command.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        result = self_test() if arguments.self_test else certificate(*parse(json.loads(arguments.input.read_text(encoding="utf-8"))))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
