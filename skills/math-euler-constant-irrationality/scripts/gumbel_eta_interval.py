#!/usr/bin/env python3
"""Give an exact alternating-series enclosure for a generalized Eta constant.

For a nonnegative integer r, Powers' generalized Eta constant is

    eta(r) = r! sum_{k >= 1} (-1)^(k+1) / (k^r k!).

The program applies the elementary alternating-series estimate to this
specific positive decreasing sequence.  It encloses eta(r), which is related
to Euler's constant by eta(1) = gamma + delta/e.  It does not enclose gamma
alone or establish an irrationality statement.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial
import json


def pair(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def term(order: int, index: int) -> Fraction:
    if order < 0:
        raise ValueError("--order must be a nonnegative integer")
    if index < 1:
        raise ValueError("series index must be positive")
    return Fraction(factorial(order), index**order * factorial(index))


def enclosure(order: int, terms: int) -> tuple[Fraction, Fraction, Fraction]:
    if terms < 1:
        raise ValueError("--terms must be at least 1")
    partial = sum(
        ((1 if index % 2 else -1) * term(order, index) for index in range(1, terms + 1)),
        Fraction(),
    )
    next_term = term(order, terms + 1)
    if terms % 2:
        return partial - next_term, partial, next_term
    return partial, partial + next_term, next_term


def parse_candidate(text: str) -> Fraction:
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("--candidate must be an integer or fraction p/q") from exc


def self_test() -> None:
    assert term(0, 3) == Fraction(1, 6)
    assert term(1, 3) == Fraction(1, 18)
    assert enclosure(0, 3) == (Fraction(5, 8), Fraction(2, 3), Fraction(1, 24))
    assert enclosure(1, 4) == (Fraction(229, 288), Fraction(5737, 7200), Fraction(1, 600))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, required=True, help="nonnegative generalized-Eta index r")
    parser.add_argument("--terms", type=int, required=True, help="positive number of alternating terms")
    parser.add_argument("--candidate", help="optional rational p/q to exclude for eta(r)")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        lower, upper, next_term = enclosure(args.order, args.terms)
        result: dict[str, object] = {
            "status": "CERTIFIED_INTERVAL",
            "order": args.order,
            "terms": args.terms,
            "strict_lower": pair(lower),
            "strict_upper": pair(upper),
            "next_term_bound": pair(next_term),
            "identity_scope": "eta(r)=gamma(r)+delta(r)/e; for r=1 this is gamma+delta/e",
            "scope": "finite rational enclosure and candidate exclusion for eta(r) only; no gamma-only enclosure or irrationality conclusion",
        }
        if args.candidate is not None:
            candidate = parse_candidate(args.candidate)
            residual_lower = candidate.denominator * lower - candidate.numerator
            residual_upper = candidate.denominator * upper - candidate.numerator
            result["candidate"] = pair(candidate)
            result["q_eta_minus_p_interval"] = [pair(residual_lower), pair(residual_upper)]
            result["candidate_excluded"] = residual_lower >= 0 or residual_upper <= 0
        print(json.dumps(result, sort_keys=True))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
