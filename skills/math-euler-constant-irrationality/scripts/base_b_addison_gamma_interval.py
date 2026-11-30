#!/usr/bin/env python3
"""Exact base-B Addison enclosures for Euler's constant.

The finite sum and tail certificate are derived from equation (10) of
Hessami Pilehrood--Hessami Pilehrood (JIS 13 (2010), Article 10.7.3).
This is an approximation tool only: it does not establish irrationality.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json


def base_length(n: int, base: int) -> int:
    """Number of base-``base`` digits of a positive integer, exactly."""
    if n < 1:
        raise ValueError("n must be positive")
    result = 0
    while n:
        n //= base
        result += 1
    return result


def addison_term(n: int, base: int) -> Fraction:
    """The n-th positive summand in the base-B Addison representation."""
    if n < 1:
        raise ValueError("n must be positive")
    length = base_length(n, base)
    rational_kernel = sum(
        (
            Fraction(m * (base - m), base * n * (base * n + m) * (base * n + base))
            for m in range(1, base)
        ),
        Fraction(),
    )
    return length * rational_kernel


def tail_bound(base: int, blocks: int) -> Fraction:
    """Strict rational upper bound after n = base**blocks - 1.

    On B**j <= n < B**(j+1), the base-B digit length is j+1 and
    the summand is less than (B**2-1)(j+1)/(6 B**2 n**3).  Summing the
    resulting geometric-arithmetic majorant yields the returned bound.
    """
    x = Fraction(1, base * base)
    factor = Fraction(base * base - 1, 6 * base * base) * (base - 1)
    return factor * x**blocks * (blocks + 1 - blocks * x) / (1 - x) ** 2


def enclosure(base: int, blocks: int) -> tuple[Fraction, Fraction, int]:
    if base < 2:
        raise ValueError("--base must be at least 2")
    if blocks < 1:
        raise ValueError("--blocks must be at least 1")
    through = base**blocks - 1
    lower = Fraction(1, 2) + sum(
        (addison_term(n, base) for n in range(1, through + 1)), Fraction()
    )
    return lower, lower + tail_bound(base, blocks), through


def pair(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=int, required=True, help="integer B >= 2")
    parser.add_argument(
        "--blocks", type=int, required=True,
        help="sum through B**blocks - 1, then use a block tail certificate",
    )
    args = parser.parse_args()
    try:
        lower, upper, through = enclosure(args.base, args.blocks)
    except ValueError as exc:
        parser.error(str(exc))
    print(
        json.dumps(
            {
                "status": "CERTIFIED_INTERVAL",
                "method": "base-B Addison positive rational series with block tail majorant",
                "source": "Hessami Pilehrood--Hessami Pilehrood, JIS 13 (2010), Article 10.7.3, equation (10)",
                "base": args.base,
                "blocks": args.blocks,
                "through": through,
                "strict_lower": pair(lower),
                "strict_upper": pair(upper),
                "strict_lower_endpoint": True,
                "strict_upper_endpoint": True,
                "tail_bound": pair(upper - lower),
                "scope": "finite rational enclosure for gamma only; no denominator-scaled irrationality conclusion",
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
