#!/usr/bin/env python3
"""Print Mortici's exact quadratic logarithmic seed for Euler's constant.

This is an asymptotic numerical accelerator, not a certified enclosure.
"""

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction


LIMIT = Fraction(3959, 806400)


def harmonic(n: int) -> Fraction:
    return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction())


def log_argument(n: int) -> Fraction:
    """Return R_n/n, where mu_n = H_n + log(R_n/n)."""
    numerator = Fraction(n * n) + Fraction(33 * n, 140) + Fraction(37, 1680)
    denominator = Fraction(n * n) + Fraction(103 * n, 140) + Fraction(61, 336)
    return numerator / (n * denominator)


def decimal_fraction(value: Fraction) -> Decimal:
    return Decimal(value.numerator) / Decimal(value.denominator)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--precision", type=int, default=60)
    args = parser.parse_args()
    if args.n < 1:
        parser.error("n must be a positive integer")
    if args.precision < 20:
        parser.error("precision must be at least 20")

    h_n = harmonic(args.n)
    ratio = log_argument(args.n)
    with localcontext() as context:
        context.prec = args.precision
        seed = decimal_fraction(h_n) + decimal_fraction(ratio).ln()

    print(f"n={args.n}")
    print(f"harmonic={h_n}")
    print(f"log_argument={ratio}")
    print(f"mu_decimal={seed}")
    print(f"asymptotic_limit_n5_mu_minus_gamma={LIMIT}")
    print("status=asymptotic-only; no finite remainder or rational-gamma enclosure")


if __name__ == "__main__":
    main()
