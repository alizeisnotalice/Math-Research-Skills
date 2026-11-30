#!/usr/bin/env python3
"""Exact-rational directed Brent--McMillan enclosure from Demailly's remainder.

For an integer n whose Demailly sign condition is certified, this keeps the
minimal B3 product term k=2*n and rigorously bounds the separately truncated
positive I_0 and S_0 Taylor series.  It is deliberately distinct from the
Brent--Johansson symmetric B3 enclosure: the Demailly theorem supplies the
sign of the ideal-product remainder.
"""

import argparse
from fractions import Fraction
from math import floor, isqrt

from brent_mcmillan_interval import integer_log


def components_and_tails(n: int, last_index: int) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction]:
    """Return I_N, S_N, P_(2n), and upper bounds for I-I_N and S-S_N."""
    weight = Fraction(1)
    harmonic = Fraction()
    i_sum = Fraction(1)
    s_sum = Fraction()
    for k in range(1, last_index + 2):
        harmonic += Fraction(1, k)
        weight *= Fraction(n * n, k * k)
        if k <= last_index:
            i_sum += weight
            s_sum += harmonic * weight

    ratio = Fraction(n * n, (last_index + 2) ** 2)
    if ratio >= 1:
        raise ValueError("Taylor cutoff is too short for the positive-tail certificate")
    i_tail = weight / (1 - ratio)
    s_tail = weight * (harmonic / (1 - ratio) + ratio / ((last_index + 2) * (1 - ratio) ** 2))

    product_term = product_sum = Fraction(1)
    # Demailly (0.18) retains the minimum term k=2n, unlike the older B3 route.
    for k in range(1, 2 * n + 1):
        product_term *= Fraction((2 * k - 1) ** 3, 32 * k * n * n)
        product_sum += product_term
    product_sum /= 4 * n
    return i_sum, s_sum, product_sum, i_tail, s_tail


def directed_interval(n: int) -> dict[str, object]:
    if n < 1:
        raise ValueError("require a positive integer n")
    last_index = 5 * n - 1
    i_sum, s_sum, product, i_tail, s_tail = components_and_tails(n, last_index)

    root_floor = isqrt(n)
    if root_floor == 0:
        raise ValueError("require a positive integer n")

    # pi < 22/7 gives sqrt(2*pi) < 251/100.  With sqrt(n) < root_floor+1,
    # the following rational test proves Demailly's bracket is positive.
    sign_lower = Fraction(125, 1506 * n * (root_floor + 1)) - Fraction(863, 1000 * n * n)
    if sign_lower <= 0:
        raise ValueError(
            "Demailly sign is not certified by the rational relaxation; choose a larger n"
        )

    q_finite = s_sum / i_sum - product / (i_sum * i_sum)
    series_slack = s_tail / i_sum + product * (Fraction(1, i_sum * i_sum) - Fraction(1, (i_sum + i_tail) ** 2))

    # e > 8/3, sqrt(2*pi) > 1, and sqrt(n) >= floor(sqrt(n)).
    remainder_upper = (
        Fraction(3, 8) ** (4 * n)
        * (Fraction(5, 24 * n * root_floor) + Fraction(863, 1000 * n * n))
        / (i_sum * i_sum)
    )
    log_lower, log_upper = integer_log(n, remainder_upper / 4)
    lower = q_finite - log_upper
    upper = q_finite + series_slack - log_lower + remainder_upper
    return {
        "mode": "demailly_directed_b3_fraction_interval",
        "n": n,
        "taylor_last_included_index": last_index,
        "product_last_included_index": 2 * n,
        # Keep exact objects for library callers: their decimal strings can be
        # thousands of digits at useful n, and are not a sensible CLI payload.
        "lower": lower,
        "upper": upper,
        "positive_series_slack_upper": series_slack,
        "demailly_remainder_upper": remainder_upper,
        "log_bounds": [log_lower, log_upper],
        "proof_scope": (
            "Demailly's (0.18)-(0.20) makes the ideal B3 product error negative. "
            "The interval additionally bounds the separately truncated positive I_0/S_0 series. "
            "It certifies only this finite numerical enclosure, not irrationality."
        ),
    }


def decimal_floor(value: Fraction, places: int) -> str:
    scaled = floor(value * 10**places)
    sign = "-" if scaled < 0 else ""
    whole, fractional = divmod(abs(scaled), 10**places)
    return f"{sign}{whole}.{fractional:0{places}d}"


def binary_magnitude(value: Fraction) -> str:
    """Compact, exact-safe scale display without converting huge integers to text."""
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    return f"2**{exponent} <= value < 2**{exponent + 2}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=138)
    parser.add_argument("--places", type=int, default=50)
    args = parser.parse_args()
    if args.places < 1:
        parser.error("require at least one decimal place")
    try:
        result = directed_interval(args.n)
    except ValueError as error:
        parser.error(str(error))
    lower = result["lower"]
    upper = result["upper"]
    print(f"n={args.n}, Taylor indices=0..{result['taylor_last_included_index']}, product indices=0..{result['product_last_included_index']}")
    print("lower:", decimal_floor(lower, args.places))
    print("upper:", decimal_floor(upper, args.places))
    if floor(lower * 10**args.places) == floor(upper * 10**args.places):
        print(f"Common truncation certified to {args.places} decimal places.")
    print("Demailly remainder upper scale:", binary_magnitude(result["demailly_remainder_upper"]))
    print("positive-series slack upper scale:", binary_magnitude(result["positive_series_slack_upper"]))


if __name__ == "__main__":
    main()
