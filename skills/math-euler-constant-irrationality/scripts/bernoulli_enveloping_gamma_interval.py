#!/usr/bin/env python3
"""Exact finite Euler--Bernoulli envelopes for Euler's constant.

This implements only the finite statement in Blagouchine (2016), (46)--(47):
for N >= 0, gamma lies strictly between the two rational numbers

  1/2 + sum_{k=1}^N B_(2k)/(2k)
and that number plus B_(2N+2)/(2(N+1)).

The associated formal series is divergent; this program never sums it to
infinity and makes no arithmetic conclusion about gamma.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction


def bernoulli_up_to(order: int) -> list[Fraction]:
    """Return B_0,...,B_order in the B_1=+1/2 convention.

    Only even indices are consumed, so the two standard B_1 conventions agree
    for every value used in the enclosure.
    """

    values: list[Fraction] = []
    work = [Fraction(0) for _ in range(order + 1)]
    for m in range(order + 1):
        work[m] = Fraction(1, m + 1)
        for j in range(m, 0, -1):
            work[j - 1] = j * (work[j - 1] - work[j])
        values.append(work[0])
    return values


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def envelope(terms: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    if terms < 0:
        raise ValueError("terms must be non-negative")
    bernoulli = bernoulli_up_to(2 * terms + 2)
    partial = Fraction(1, 2)
    for k in range(1, terms + 1):
        partial += bernoulli[2 * k] / (2 * k)
    next_term = bernoulli[2 * terms + 2] / (2 * (terms + 1))
    return partial, next_term, min(partial, partial + next_term), max(partial, partial + next_term)


def self_test() -> None:
    expected = {
        0: ("1/2", "1/12", "1/2", "7/12"),
        1: ("7/12", "-1/120", "23/40", "7/12"),
        2: ("23/40", "1/252", "23/40", "1459/2520"),
        3: ("1459/2520", "-1/240", "2897/5040", "1459/2520"),
    }
    for terms, want in expected.items():
        got = tuple(display(item) for item in envelope(terms))
        if got != want:
            raise AssertionError(f"N={terms}: got {got}, expected {want}")
    even = bernoulli_up_to(10)
    if [display(even[i]) for i in (2, 4, 6, 8, 10)] != ["1/6", "-1/30", "1/42", "-1/30", "5/66"]:
        raise AssertionError("Bernoulli-number recurrence disagrees with the exact reference values")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", type=int, default=2, help="finite N in the source formula (N >= 0)")
    parser.add_argument("--self-test", action="store_true", help="run exact recurrence and endpoint regressions")
    args = parser.parse_args()
    if args.terms < 0:
        parser.error("--terms must be non-negative")
    if args.self_test:
        self_test()
    partial, next_term, lower, upper = envelope(args.terms)
    print(json.dumps({
        "terms": args.terms,
        "partial_sum": display(partial),
        "next_term": display(next_term),
        "lower": display(lower),
        "upper": display(upper),
        "strict_enclosure": True,
        "scope": "finite Bernoulli enveloping interval only; the formal series is divergent and this does not prove gamma irrational",
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
