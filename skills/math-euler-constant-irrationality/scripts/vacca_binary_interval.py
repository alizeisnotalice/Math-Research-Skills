#!/usr/bin/env python3
"""Exact finite Vacca enclosures for Euler's constant.

Sondow's Theorem 1 (arXiv:math/0508042v1, pp. 1--2) gives
gamma = sum_{n>=1} l_2(n)/(2*n*(2*n+1)), where l_2(n) is the binary
digit length.  The program uses Fraction throughout.  Its tail bound is
proved blockwise in the accompanying reference; it is a finite enclosure,
not an irrationality criterion.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json


def binary_length(n: int) -> int:
    """Return the ordinary binary digit length of a positive integer."""
    if n < 1:
        raise ValueError("n must be positive")
    return n.bit_length()


def digit_length_by_recurrence(limit: int) -> list[int]:
    """Independently generate l_2(n) from l_2(2n)=l_2(2n+1)=l_2(n)+1."""
    if limit < 1:
        return [0]
    lengths = [0] * (limit + 1)
    lengths[1] = 1
    for n in range(2, limit + 1):
        lengths[n] = lengths[n // 2] + 1
    return lengths


def partial_sum(blocks: int) -> tuple[Fraction, int]:
    """Return S_K through 2**K-1 and its final summation index."""
    if blocks < 1:
        raise ValueError("--blocks must be at least 1")
    through = 2**blocks - 1
    lengths = digit_length_by_recurrence(through)
    value = sum(
        (Fraction(lengths[n], 2 * n * (2 * n + 1)) for n in range(1, through + 1)),
        Fraction(),
    )
    return value, through


def tail_bound(blocks: int) -> Fraction:
    """Strict rational majorant (K+2)/2**(K+1) for gamma-S_K."""
    if blocks < 1:
        raise ValueError("--blocks must be at least 1")
    return Fraction(blocks + 2, 2 ** (blocks + 1))


def parse_candidate(text: str) -> Fraction:
    try:
        candidate = Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("--candidate must be an integer or reduced-form fraction p/q") from exc
    if candidate.denominator <= 0:
        raise ValueError("--candidate denominator must be positive")
    return candidate


def pair(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def self_test() -> None:
    # Exact independent comparisons: recurrence-generated digit lengths equal bit lengths.
    values = digit_length_by_recurrence(255)
    assert all(values[n] == binary_length(n) for n in range(1, 256))
    assert partial_sum(3)[0] == Fraction(50059, 120120)
    assert tail_bound(3) == Fraction(5, 16)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blocks", type=int, required=True, help="K >= 1; sum through 2**K - 1")
    parser.add_argument("--candidate", help="optional rational p/q to exclude with this finite interval")
    parser.add_argument("--self-test", action="store_true", help="check exact digit and partial-sum identities")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        lower, through = partial_sum(args.blocks)
        upper = lower + tail_bound(args.blocks)
        output: dict[str, object] = {
            "status": "CERTIFIED_INTERVAL",
            "method": "binary Vacca rational partial sum with blockwise positive-tail majorant",
            "source": "Sondow, arXiv:math/0508042v1, Theorem 1; published Additive Number Theory (2010), pp. 331--340",
            "blocks": args.blocks,
            "through": through,
            "strict_lower": pair(lower),
            "strict_upper": pair(upper),
            "tail_bound": pair(upper - lower),
            "scope": "finite rational enclosure and finite candidate exclusion only; no denominator-scaled irrationality conclusion",
        }
        if args.candidate is not None:
            candidate = parse_candidate(args.candidate)
            residual_lower = candidate.denominator * lower - candidate.numerator
            residual_upper = candidate.denominator * upper - candidate.numerator
            output["candidate"] = pair(candidate)
            output["q_gamma_minus_p_interval"] = [pair(residual_lower), pair(residual_upper)]
            output["candidate_excluded"] = residual_lower >= 0 or residual_upper <= 0
        print(json.dumps(output, sort_keys=True))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
