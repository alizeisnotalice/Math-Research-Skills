#!/usr/bin/env python3
"""Enclose a fixed-radius inverse integral mean for a factored derivative."""

from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path


def rational(value):
    if type(value) not in (str, int):
        raise ValueError("rational values must be integers or exact strings")
    return Fraction(value)


def coefficients(factors, power, degree):
    h = [Fraction(1)]
    series = [Fraction(0)] + [
        sum((Fraction(power * multiplicity, 2) * slope**index
             for slope, multiplicity in factors.items()), Fraction())
        for index in range(1, degree + 1)
    ]
    for index in range(1, degree + 1):
        h.append(
            sum((series[j] * h[index-j] for j in range(1, index+1)), Fraction()) / index
        )
    return h


def enclose(data):
    if not isinstance(data, dict) or set(data) != {"factors", "radius", "outer_radius", "inverse_power", "degree"}:
        raise ValueError("input needs factors, radius, outer_radius, inverse_power, and degree")
    radius = rational(data["radius"])
    outer = rational(data["outer_radius"])
    power = data["inverse_power"]
    degree = data["degree"]
    if not 0 <= radius < outer:
        raise ValueError("require 0 <= radius < outer_radius")
    if type(power) is not int or power not in (1, 2):
        raise ValueError("inverse_power must be 1 or 2")
    if type(degree) is not int or degree < 0:
        raise ValueError("degree must be a nonnegative integer")
    if not isinstance(data["factors"], list):
        raise ValueError("factors must be a list of [slope, integer multiplicity] pairs")
    factors = {}
    for pair in data["factors"]:
        if not isinstance(pair, list) or len(pair) != 2 or type(pair[1]) is not int:
            raise ValueError("factors must be [slope, integer multiplicity] pairs")
        slope, multiplicity = rational(pair[0]), pair[1]
        factors[slope] = factors.get(slope, 0) + multiplicity
    factors = {slope: mul for slope, mul in factors.items() if slope and mul}
    if any(abs(slope) * outer >= 1 for slope in factors):
        raise ValueError("a noncancelled factor has a zero on or inside outer_radius")

    outer_bound = Fraction(1)
    for slope, multiplicity in factors.items():
        sign = 1 if multiplicity > 0 else -1
        outer_bound *= (1 - sign * abs(slope) * outer) ** (-power * multiplicity)

    h = coefficients(factors, power, degree)
    lower = sum((value**2 * radius**(2 * index) for index, value in enumerate(h)), Fraction())
    tail = (radius / outer) ** (2 * (degree + 1)) * outer_bound
    return {
        "inverse_power": power,
        "radius": str(radius),
        "outer_radius": str(outer),
        "coefficients": [str(value) for value in h],
        "lower": str(lower),
        "tail_upper": str(tail),
        "upper": str(lower + tail),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(enclose(data), indent=2, sort_keys=True))
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
