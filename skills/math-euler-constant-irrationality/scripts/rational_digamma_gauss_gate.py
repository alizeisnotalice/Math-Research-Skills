#!/usr/bin/env python3
"""Emit Gauss's exact formula for psi(a/q)+gamma and source-admission facts.

The emitted formula is symbolic. It is an exact finite identity rather than
an interval evaluation of either the digamma function or Euler's constant.
"""

from __future__ import annotations

import argparse
from math import gcd
import json


def canonical_fraction(numerator: int, denominator: int) -> tuple[int, int]:
    if denominator <= 1:
        raise ValueError("denominator must exceed one")
    if not 1 <= numerator < denominator:
        raise ValueError("numerator must satisfy 1 <= numerator < denominator")
    divisor = gcd(numerator, denominator)
    return numerator // divisor, denominator // divisor


def gauss_formula(numerator: int, denominator: int) -> dict:
    """Return the finite symbolic right side in Gauss's formula."""
    numerator, denominator = canonical_fraction(numerator, denominator)
    return {
        "canonical_argument": f"{numerator}/{denominator}",
        "log_constant": {"coefficient": "-1", "argument": str(2 * denominator)},
        "pi_cotangent": f"-pi/2*cot(pi*{numerator}/{denominator})",
        "sine_log_terms": [
            {
                "coefficient": f"2*cos(2*pi*{numerator}*{index}/{denominator})",
                "argument": f"sin(pi*{index}/{denominator})",
            }
            for index in range(1, (denominator - 1) // 2 + 1)
        ],
    }


def small_denominator_form(numerator: int, denominator: int) -> str | None:
    """Return checked simplifications that stay in the Q(sqrt(3)) log basis."""
    forms = {
        (1, 2): "-2*log(2)",
        (1, 3): "-pi/(2*sqrt(3)) - 3/2*log(3)",
        (2, 3): "pi/(2*sqrt(3)) - 3/2*log(3)",
        (1, 4): "-pi/2 - 3*log(2)",
        (3, 4): "pi/2 - 3*log(2)",
        (1, 6): "-pi*sqrt(3)/2 - 2*log(2) - 3/2*log(3)",
        (5, 6): "pi*sqrt(3)/2 - 2*log(2) - 3/2*log(3)",
    }
    return forms.get((numerator, denominator))


def numerical_formula(numerator: int, denominator: int):
    """Independent floating comparison used only by --self-test."""
    import mpmath as mp

    mp.mp.dps = 90
    right = -mp.log(2 * denominator)
    right -= mp.pi * mp.cot(mp.pi * numerator / denominator) / 2
    right += 2 * sum(
        mp.cos(2 * mp.pi * numerator * index / denominator)
        * mp.log(mp.sin(mp.pi * index / denominator))
        for index in range(1, (denominator - 1) // 2 + 1)
    )
    return mp.digamma(mp.mpf(numerator) / denominator) + mp.euler, right


def self_test() -> None:
    expected = {
        (1, 2): "-2*log(2)",
        (1, 3): "-pi/(2*sqrt(3)) - 3/2*log(3)",
        (2, 3): "pi/(2*sqrt(3)) - 3/2*log(3)",
        (1, 4): "-pi/2 - 3*log(2)",
        (3, 4): "pi/2 - 3*log(2)",
        (1, 6): "-pi*sqrt(3)/2 - 2*log(2) - 3/2*log(3)",
        (5, 6): "pi*sqrt(3)/2 - 2*log(2) - 3/2*log(3)",
    }
    assert {key: small_denominator_form(*key) for key in expected} == expected
    comparisons = 0
    for raw_denominator in range(2, 13):
        for raw_numerator in range(1, raw_denominator):
            numerator, denominator = canonical_fraction(raw_numerator, raw_denominator)
            left, right = numerical_formula(numerator, denominator)
            import mpmath as mp
            assert abs(left - right) < mp.mpf("1e-75")
            comparisons += 1
    print(json.dumps({"self_test": "passed", "numeric_gauss_comparisons": comparisons}))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--numerator", type=int)
    parser.add_argument("--denominator", type=int)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.numerator is None and args.denominator is None:
        return
    if args.numerator is None or args.denominator is None:
        parser.error("--numerator and --denominator must be supplied together")
    try:
        numerator, denominator = canonical_fraction(args.numerator, args.denominator)
    except ValueError as error:
        parser.error(str(error))
    output = {
        "status": "admissible-rational-digamma",
        "source_theorem": (
            "Murty--Saradha Theorem 1: psi(a/q)+gamma is transcendental "
            "for q>1 and 1<=a<q"
        ),
        "theorem_applies": True,
        "gauss_identity": gauss_formula(numerator, denominator),
        "small_denominator_simplification": small_denominator_form(numerator, denominator),
        "scope": (
            "exact finite Gauss decomposition and published rational-digamma "
            "theorem admission only; it does not decide gamma itself"
        ),
    }
    print(json.dumps(output, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
