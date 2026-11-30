#!/usr/bin/env python3
"""Enclose sextic diagonal-fibre volumes and supplied finite ideal-count weights."""

import argparse
from fractions import Fraction
import json
from math import factorial
from pathlib import Path
import sys

skill_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(skill_root / "math-l03-rational-and-interval-certificates" / "scripts"))
from rational_log_bounds import log2_bounds, log_unit_bounds


def positive(value, name):
    if type(value) not in (int, str):
        raise ValueError(f"{name} must be an integer or rational string")
    converted = Fraction(value)
    if converted <= 0:
        raise ValueError(f"{name} must be positive")
    return converted


def logarithm(argument, terms, log_two):
    lower, upper = log2_bounds(argument, terms)
    return lower * log_two[0], upper * log_two[1]


def enclosure(lower, upper):
    # Round outward so large intermediate exact denominators stay portable.
    scale = 10**24
    low = Fraction(lower * scale // 1, scale)
    high = Fraction(-(-upper * scale // 1), scale)
    return [str(low), str(high)]


def compute(payload):
    radius = positive(payload["radius"], "radius")
    norm = positive(payload["absolute_product"], "absolute_product")
    terms = payload.get("log_terms", 24)
    if type(terms) is not int or terms <= 0:
        raise ValueError("log_terms must be a positive integer")
    log_two = log_unit_bounds(Fraction(2), terms)
    ratio = radius**6 / norm
    factor = Fraction(2**6, factorial(5))
    lower, upper = logarithm(ratio, terms, log_two) if ratio > 1 else (Fraction(0), Fraction(0))
    result = {"volume_bounds": enclosure(factor * lower**5, factor * upper**5)}
    data = payload.get("weighted_ideal_sum")
    if data is not None:
        scale = positive(data["scale"], "scale")
        normalization = positive(data.get("normalization", 1), "normalization")
        lower, upper = Fraction(0), Fraction(0)
        seen = set()
        for index, count in data["rows"]:
            if type(index) is not int or not 1 <= index <= scale or index in seen:
                raise ValueError("ideal indices must be distinct positive integers at most scale")
            if type(count) is not int or count < 0:
                raise ValueError("ideal counts must be nonnegative integers")
            seen.add(index)
            log_lower, log_upper = logarithm(scale / index, terms, log_two)
            lower += count * (1 + log_lower)**5
            upper += count * (1 + log_upper)**5
        result["normalized_weight_bounds"] = enclosure(lower / normalization, upper / normalization)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = compute(json.loads(args.input.read_text()))
    except (OSError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
