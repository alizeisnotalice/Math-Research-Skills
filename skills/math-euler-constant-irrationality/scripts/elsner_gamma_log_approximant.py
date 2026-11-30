#!/usr/bin/env python3
"""Exact Elsner (2009) rational approximants to gamma + log(a/b).

The printed bound is made fully explicit with the elementary lower bound pi > 3.
It is deliberately a rational approximation certificate, not an irrationality test.
"""

from __future__ import annotations

import argparse
import hashlib
import runpy
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


# Exact harmonic sums at the first admissible d,m legitimately exceed Python's
# defensive 4,300-digit display threshold; no untrusted decimal is parsed.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def bernoulli_numbers(limit: int) -> list[Fraction]:
    """Return B_0,...,B_limit in the B_1=-1/2 convention."""
    values = [Fraction(1)]
    for n in range(1, limit + 1):
        total = sum(Fraction(comb(n + 1, k)) * values[k] for k in range(n))
        values.append(-total / (n + 1))
    return values


def reciprocal_sum(start: int, stop: int) -> Fraction:
    """Sum 1/start + ... + 1/(stop-1) with balanced exact denominators."""
    if stop - start <= 8:
        return sum((Fraction(1, j) for j in range(start, stop)), Fraction())
    mid = (start + stop) // 2
    return reciprocal_sum(start, mid) + reciprocal_sum(mid, stop)


def requested_harmonics(a: int, b: int, d: int, m: int) -> dict[int, Fraction]:
    """Compute the requested harmonic prefixes without overlapping ranges."""
    r = d * m
    indices = set()
    for n in range(r, 2*r + 1):
        indices.update((a*n-1, b*n-1, n-1, n*n-1))
    answer = {0: Fraction()}
    last = 0
    for index in sorted(indices):
        answer[index] = answer[last] + reciprocal_sum(last+1, index+1)
        last = index
    return answer


def s_value(n: int, a: int, b: int, r: int, bernoulli: list[Fraction], harmonics: dict[int, Fraction]) -> Fraction:
    """Equation (2.7) of Elsner, with every displayed term rational."""
    value = (
        harmonics[a * n - 1]
        - harmonics[b * n - 1]
        + 2 * harmonics[n - 1]
        - harmonics[n * n - 1]
        - Fraction(1, 2 * n * n)
    )
    for j in range(1, r + 1):
        value += bernoulli[2 * j] / (2 * j) * (
            Fraction(1, n ** (2 * j))
            * (Fraction(1, a ** (2 * j)) - Fraction(1, b ** (2 * j)) + 1)
            - Fraction(1, n ** (4 * j))
        )
    return value


def approximant_and_bound(a: int, b: int, d: int, m: int) -> tuple[Fraction, Fraction, int]:
    """Return (T, E, G), where |T-gamma-log(a/b)| < E exactly.

    E combines Corollary 1.7 (C_d <= 1/(16 pi^2)) with (3.10)--(3.15),
    replacing every pi in a denominator by 3.  This is coarser than (2.8),
    but unlike its unspecified c_4 it is an executable rational certificate.
    """
    if min(a, b) < 1 or d < 42 or m < 2:
        raise ValueError("require a,b >= 1, d >= 42, and m >= 2")
    r = d * m
    if max(a, b) > r:
        raise ValueError("require max(a,b) <= d*m for the stated integral bound")
    bernoulli = bernoulli_numbers(2 * r)
    harmonics = requested_harmonics(a, b, d, m)
    module = runpy.run_path(str(Path(__file__).with_name("elsner_transform_interval.py")))
    weights = module["integer_transform_weights"](d, m)
    transform = sum((weight * s_value(n, a, b, r, bernoulli, harmonics)
                     for n, weight in weights.items()), Fraction())
    weight_sum = sum(map(abs, weights.values()))

    theta = Fraction(1, d**d * (d - 1) ** (3 * d))
    base_error = theta ** (m - 2) / 144
    integral_error = Fraction(6 * weight_sum, factorial(2 * r) * 6 ** (2 * r + 1) * r ** (2 * r + 1))
    return transform, base_error + integral_error, weight_sum


def decimal_fraction(value: Fraction, digits: int) -> str:
    with localcontext() as context:
        context.prec = digits + 12
        return format(Decimal(value.numerator) / Decimal(value.denominator), f".{digits}g")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", type=int, default=1)
    parser.add_argument("--b", type=int, default=1)
    parser.add_argument("--d", type=int, default=42)
    parser.add_argument("--m", type=int, default=2)
    parser.add_argument("--digits", type=int, default=30)
    parser.add_argument("--emit-fraction", action="store_true")
    parser.add_argument("--cross-check-brent", action="store_true")
    args = parser.parse_args()
    if args.digits < 1:
        parser.error("--digits must be positive")
    try:
        approximation, error, weight_sum = approximant_and_bound(args.a, args.b, args.d, args.m)
    except ValueError as error_message:
        parser.error(str(error_message))

    exact = f"{approximation.numerator}/{approximation.denominator}".encode()
    print(f"target=gamma+log({args.a}/{args.b})")
    print(f"parameters: a={args.a}, b={args.b}, d={args.d}, m={args.m}")
    print("algorithm=Elsner-2009-Theorem-2.4")
    print(f"approximant_decimal={decimal_fraction(approximation, args.digits)}")
    print(f"strict_error_upper_decimal={decimal_fraction(error, args.digits)}")
    print(f"weight_sum_digits={len(str(weight_sum))}")
    print(f"exact_fraction_sha256={hashlib.sha256(exact).hexdigest()}")
    print(f"exact_fraction_digits={len(str(approximation.numerator))}/{len(str(approximation.denominator))}")
    print("certificate=pi>3; Corollary-1.7 plus equations-(3.10)-(3.15)")
    print("scope=finite rational approximation only; no irrationality conclusion")
    if args.cross_check_brent:
        if args.a != args.b:
            parser.error("--cross-check-brent applies only when a=b, so the target is gamma")
        helpers = runpy.run_path(str(Path(__file__).with_name("brent_mcmillan_interval.py")))
        lower, upper = helpers["gamma_interval"](138)
        contains = approximation - error < lower and upper < approximation + error
        print(f"brent_crosscheck_n=138; asserted_interval_contains_independent_enclosure={contains}")
    if args.emit_fraction:
        print(f"exact_fraction={exact.decode()}")


if __name__ == "__main__":
    main()
