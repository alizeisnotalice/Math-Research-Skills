#!/usr/bin/env python3
"""Certify separation from cosine zeros uniformly over the phase offset."""

import argparse
from fractions import Fraction
from functools import lru_cache
import json


def arctan_bounds(denominator, bits):
    power = Fraction(1, denominator)
    total = Fraction(0)
    index = 0
    tolerance = Fraction(1, 1 << bits)
    while True:
        total += power / (2 * index + 1)
        power /= -(denominator ** 2)
        index += 1
        next_term = power / (2 * index + 1)
        if abs(next_term) <= tolerance:
            return tuple(sorted((total, total + next_term)))


@lru_cache(maxsize=128)
def pi_bounds(bits):
    lower_five, upper_five = arctan_bounds(5, bits + 5)
    lower_other, upper_other = arctan_bounds(239, bits + 5)
    return 16 * lower_five - 4 * upper_other, 16 * upper_five - 4 * lower_other


def distance_lower(value):
    value = abs(value)
    bits = value.numerator.bit_length() + 30
    lower_pi, upper_pi = pi_bounds(bits)
    lower = value / upper_pi
    upper = value / lower_pi
    index = lower.numerator // lower.denominator
    return max(Fraction(0), min(lower - index, index + 1 - upper))


def certify_triple(base, start):
    base_cubed = base ** 3
    power = base ** start
    phases = [
        4 * (power * base ** offset) ** 3 + Fraction(3 * power * base ** offset, 8)
        for offset in range(3)
    ]
    first, middle, last = phases
    return max(
        distance_lower(last - (base + 1) * middle + base * first) / (2 * (base + 1)),
        distance_lower(last - (base_cubed + 1) * middle + base_cubed * first)
        / (2 * (base_cubed + 1)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=int, metavar="M")
    parser.add_argument("start", type=int, metavar="K")
    parser.add_argument("--triple", action="store_true", help="check only K, K+1, K+2")
    args = parser.parse_args()
    if args.base < 2 or args.start < 1:
        parser.error("M must be at least 2 and K must be positive")

    last_start = args.start if args.triple else 3 * args.start
    bound, start = max(
        (certify_triple(args.base, index), index)
        for index in range(args.start, last_start + 1)
    )
    # Round towards zero so the published number remains a lower bound.
    units = (bound.numerator * 10**12) // bound.denominator
    result = {
        "M": args.base,
        "range": [args.start, last_start + 2],
        "witness": [start, start + 1, start + 2],
        "distance_lower_per_trillion": units,
        "certified": units > 0,
        "scope": "For every phase offset, at least one witness phase divided by pi has this distance to the nearest half-integer.",
    }
    print(json.dumps(result, sort_keys=True))
    return 0 if units > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
