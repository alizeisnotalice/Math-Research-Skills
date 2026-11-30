#!/usr/bin/env python3
"""Reconstruct a finite rational truth table as a Walsh multilinear polynomial."""

from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("values must be integers or exact rational strings")
    return Fraction(value)


def hadamard(values):
    result = list(values)
    size = 1
    while size < len(result):
        for offset in range(0, len(result), 2 * size):
            for index in range(offset, offset+size):
                x, y = result[index], result[index+size]
                result[index], result[index+size] = x+y, x-y
        size *= 2
    return result


def check(data):
    if not isinstance(data, dict) or set(data) != {"dimension", "values", "degree_bound"}:
        raise ValueError("input needs dimension, values, and degree_bound")
    dimension, bound, values = data["dimension"], data["degree_bound"], data["values"]
    if type(dimension) is not int or dimension < 0 or type(bound) is not int or bound < 0:
        raise ValueError("dimension and degree_bound must be nonnegative integers")
    if not isinstance(values, list) or not values:
        raise ValueError("values must be a nonempty sign-cube truth table")
    size = len(values)
    if size & (size-1) or dimension != size.bit_length()-1:
        raise ValueError("values must contain exactly 2**dimension entries")

    field = list(map(rational, values))
    coefficients = [value/size for value in hadamard(field)]
    support = [index for index, value in enumerate(coefficients) if value]
    degree = max((index.bit_count() for index in support), default=0)
    mean = coefficients[0]
    variance = sum(((value-mean)**2 for value in field), Fraction()) / size
    spectral_variance = sum((value**2 for value in coefficients[1:]), Fraction())
    if variance != spectral_variance or hadamard(coefficients) != field:
        raise ArithmeticError("Walsh reconstruction or the variance identity failed")

    influences = []
    for coordinate in range(dimension):
        bit = 1 << coordinate
        analytical = sum((coefficients[index]**2 for index in support if index & bit), Fraction())
        direct = sum((((value-field[index ^ bit])/2)**2 for index,value in enumerate(field)), Fraction()) / size
        if direct != analytical:
            raise ArithmeticError("the forced-flip and Walsh influence computations disagree")
        influences.append(str(direct))

    return {
        "dimension": dimension,
        "sign_cube_range_within_unit_interval": all(-1 <= value <= 1 for value in field),
        "degree": degree,
        "degree_bound_satisfied": degree <= bound,
        "mean": str(mean),
        "variance": str(variance),
        "influences": influences,
        "multilinear_coefficients": {str(index):str(coefficients[index]) for index in support},
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["degree_bound_satisfied"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
