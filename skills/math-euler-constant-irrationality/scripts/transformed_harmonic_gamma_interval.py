#!/usr/bin/env python3
"""Certify Corollary 3 of Hessami Pilehrood--Pilehrood by rational intervals.

The certified approximation is a finite linear combination of
S_j = H_j - log(j+1).  The published geometric remainder is combined with
elementary atanh-logarithm intervals.  This evaluates a finite approximation
only and has no irrationality consequence.
"""

import argparse
import json
from fractions import Fraction
from math import comb, factorial


def log_interval_two(terms: int) -> tuple[Fraction, Fraction]:
    z = Fraction(1, 3)
    partial = 2 * sum((z ** (2 * index + 1) / (2 * index + 1)
                       for index in range(terms)), Fraction())
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return partial, partial + tail


def log_interval(argument: int, terms: int) -> tuple[Fraction, Fraction]:
    """Return a rational enclosure for log(argument) from the atanh series."""
    if argument < 1 or terms < 1:
        raise ValueError("log argument and number of terms must be positive")
    if argument == 1:
        return Fraction(), Fraction()
    exponent = argument.bit_length() - 1
    normalized = Fraction(argument, 1 << exponent)
    z = (normalized - 1) / (normalized + 1)
    partial = 2 * sum((z ** (2 * index + 1) / (2 * index + 1)
                       for index in range(terms)), Fraction())
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    log_two_lower, log_two_upper = log_interval_two(terms)
    return exponent * log_two_lower + partial, exponent * log_two_upper + partial + tail


def transformed_linear_form(n: int) -> tuple[Fraction, dict[int, Fraction]]:
    """Return the harmonic rational part and log coefficients of Corollary 3."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    scale = Fraction(factorial(4 * n) ** 2, factorial(8 * n))
    harmonic_part = Fraction()
    log_coefficients: dict[int, Fraction] = {}
    harmonic = Fraction()
    for index in range(1, 12 * n + 1):
        harmonic += Fraction(1, index)
        if 4 * n <= index <= 12 * n:
            k = index - 4 * n
            coefficient = scale * (-1) ** k * comb(8 * n, k) * comb(k + 6 * n, 4 * n) ** 2
            harmonic_part += coefficient * harmonic
            log_coefficients[index + 1] = -coefficient
    return harmonic_part, log_coefficients


def gamma_interval(n: int, log_terms: int) -> tuple[Fraction, Fraction, dict]:
    harmonic_part, log_coefficients = transformed_linear_form(n)
    lower, upper = harmonic_part, harmonic_part
    for argument, coefficient in log_coefficients.items():
        log_lower, log_upper = log_interval(argument, log_terms)
        if coefficient >= 0:
            lower += coefficient * log_lower
            upper += coefficient * log_upper
        else:
            lower += coefficient * log_upper
            upper += coefficient * log_lower
    remainder = 4 * n * Fraction(2 ** 4, 3 ** 12) ** n
    return lower - remainder, upper + remainder, {
        "harmonic_part": str(harmonic_part),
        "log_terms": log_terms,
        "log_arguments": len(log_coefficients),
        "published_remainder_bound": str(remainder),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--log-terms", type=int, default=64)
    parser.add_argument("--candidate", type=Fraction)
    args = parser.parse_args()
    try:
        lower, upper, record = gamma_interval(args.n, args.log_terms)
    except ValueError as error:
        parser.error(str(error))
    result = {
        "status": "CERTIFIED_INTERVAL",
        "n": args.n,
        "gamma_interval": [str(lower), str(upper)],
        **record,
        "scope": "finite transformed harmonic/logarithmic approximation only",
    }
    if args.candidate is not None:
        numerator, denominator = args.candidate.numerator, args.candidate.denominator
        residual = [str(denominator * lower - numerator),
                    str(denominator * upper - numerator)]
        result.update(candidate=str(args.candidate), scaled_residual_interval=residual,
                      candidate_excluded=(denominator * lower > numerator
                                          or denominator * upper < numerator))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
