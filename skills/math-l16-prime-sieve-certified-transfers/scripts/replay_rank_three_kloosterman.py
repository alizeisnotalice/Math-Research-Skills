#!/usr/bin/env python3
"""Replay the finite formulas (1.1)--(1.4) of the cited Kloosterman manuscript.

The output is a small-prime formula check.  It is not a test of the manuscript's
Fourier-bound hypothesis.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from typing import Iterable


class Cyclotomic:
    """A rational element of Q[zeta_p], basis 1,z,...,z^(p-2)."""

    def __init__(self, prime: int, coefficients: Iterable[Fraction | int] = ()) -> None:
        self.prime = prime
        values = [Fraction(value) for value in coefficients]
        self.values = tuple((values + [Fraction()] * (prime - 1))[: prime - 1])

    @classmethod
    def root_power(cls, prime: int, exponent: int) -> "Cyclotomic":
        exponent %= prime
        if exponent == prime - 1:
            return cls(prime, [-1] * (prime - 1))
        values = [Fraction()] * (prime - 1)
        values[exponent] = 1
        return cls(prime, values)

    @classmethod
    def zero(cls, prime: int) -> "Cyclotomic":
        return cls(prime)

    def __add__(self, other: "Cyclotomic") -> "Cyclotomic":
        self._same_field(other)
        return Cyclotomic(self.prime, [left + right for left, right in zip(self.values, other.values)])

    def __sub__(self, other: "Cyclotomic") -> "Cyclotomic":
        self._same_field(other)
        return Cyclotomic(self.prime, [left - right for left, right in zip(self.values, other.values)])

    def __mul__(self, other: Cyclotomic | Fraction | int) -> "Cyclotomic":
        if isinstance(other, (Fraction, int)):
            return Cyclotomic(self.prime, [other * value for value in self.values])
        self._same_field(other)
        raw = [Fraction()] * (2 * self.prime - 3)
        for left_index, left in enumerate(self.values):
            for right_index, right in enumerate(other.values):
                raw[left_index + right_index] += left * right
        # z^(p-1) = -(1+z+...+z^(p-2)); reduce high powers downward.
        for degree in range(len(raw) - 1, self.prime - 2, -1):
            coefficient = raw[degree]
            if coefficient:
                for lower in range(degree - (self.prime - 1), degree):
                    raw[lower] -= coefficient
        return Cyclotomic(self.prime, raw[: self.prime - 1])

    def conjugate(self) -> "Cyclotomic":
        answer = Cyclotomic.zero(self.prime)
        for exponent, coefficient in enumerate(self.values):
            answer = answer + Cyclotomic.root_power(self.prime, -exponent) * coefficient
        return answer

    def as_complex(self, numeric, digits: int):
        with numeric.workdps(digits):
            root = numeric.exp(2j * numeric.pi / self.prime)
            return sum((numeric.mpf(value.numerator) / value.denominator) * root**exponent for exponent, value in enumerate(self.values))

    def as_json(self) -> list[str]:
        return [str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}" for value in self.values]

    def _same_field(self, other: "Cyclotomic") -> None:
        if self.prime != other.prime:
            raise ValueError("cyclotomic fields do not match")


def inverse(value: int, prime: int) -> int:
    if value % prime == 0:
        raise ValueError("zero has no inverse in a finite field")
    return pow(value, -1, prime)


def kl3(prime: int, t: int) -> Cyclotomic:
    total = Cyclotomic.zero(prime)
    for first in range(1, prime):
        for second in range(1, prime):
            exponent = first + second + t * inverse(first * second, prime)
            total = total + Cyclotomic.root_power(prime, exponent)
    return total * Fraction(1, prime)


def correlation(prime: int, first: int, second: int, phase: int) -> Cyclotomic:
    total = Cyclotomic.zero(prime)
    for h in range(1, prime):
        total = total + kl3(prime, first * h) * kl3(prime, second * h).conjugate() * Cyclotomic.root_power(prime, phase * h)
    return total


def kernel(prime: int, alpha: int, m: int, n: int, r1: int, r2: int) -> Cyclotomic:
    if r1 % prime == 0 or r2 % prime == 0:
        return Cyclotomic.zero(prime)
    first = alpha * r2 * inverse(m * r1 * r1, prime)
    second = alpha * r1 * inverse(n * r2 * r2, prime)
    return correlation(prime, first, second, 1)


def four_cycle(prime: int, alpha: int, m: int, mp: int, n: int, np: int, r1: int, r2: int) -> Cyclotomic:
    return (
        kernel(prime, alpha, m, n, r1, r2)
        * kernel(prime, alpha, mp, n, r1, r2).conjugate()
        * kernel(prime, alpha, mp, np, r1, r2)
        * kernel(prime, alpha, m, np, r1, r2).conjugate()
    )


def fourier2(prime: int, alpha: int, m: int, mp: int, n: int, np: int, h: int, k: int) -> Cyclotomic:
    total = Cyclotomic.zero(prime)
    for r1 in range(prime):
        for r2 in range(prime):
            total = total + four_cycle(prime, alpha, m, mp, n, np, r1, r2) * Cyclotomic.root_power(prime, h * r1 + k * r2)
    return total


def direct_kl3(prime: int, t: int, root):
    return sum(root ** ((first + second + t * inverse(first * second, prime)) % prime) for first in range(1, prime) for second in range(1, prime)) / prime


def direct_correlation(numeric, prime: int, first: int, second: int, phase: int, root):
    return sum(direct_kl3(prime, first * h, root) * numeric.conj(direct_kl3(prime, second * h, root)) * root ** ((phase * h) % prime) for h in range(1, prime))


def direct_kernel(numeric, prime: int, alpha: int, m: int, n: int, r1: int, r2: int, root):
    if r1 % prime == 0 or r2 % prime == 0:
        return numeric.mpc(0)
    first = alpha * r2 * inverse(m * r1 * r1, prime)
    second = alpha * r1 * inverse(n * r2 * r2, prime)
    return direct_correlation(numeric, prime, first, second, 1, root)


def direct_fourier2(numeric, prime: int, alpha: int, m: int, mp: int, n: int, np: int, h: int, k: int, digits: int):
    with numeric.workdps(digits):
        root = numeric.exp(2j * numeric.pi / prime)
        total = numeric.mpc(0)
        for r1 in range(prime):
            for r2 in range(prime):
                value = (
                    direct_kernel(numeric, prime, alpha, m, n, r1, r2, root)
                    * numeric.conj(direct_kernel(numeric, prime, alpha, mp, n, r1, r2, root))
                    * direct_kernel(numeric, prime, alpha, mp, np, r1, r2, root)
                    * numeric.conj(direct_kernel(numeric, prime, alpha, m, np, r1, r2, root))
                )
                total += value * root ** ((h * r1 + k * r2) % prime)
        return total


def parse_frequency(raw: str) -> tuple[int, int]:
    try:
        left, right = raw.split(",", 1)
        return int(left), int(right)
    except ValueError as error:
        raise argparse.ArgumentTypeError("frequency must be h,k") from error


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, required=True)
    parser.add_argument("--alpha", type=int, default=1)
    parser.add_argument("--m", type=int, default=1)
    parser.add_argument("--mp", type=int, default=2)
    parser.add_argument("--n", type=int, default=1)
    parser.add_argument("--np", type=int, default=2)
    parser.add_argument("--frequency", action="append", type=parse_frequency, default=[])
    parser.add_argument("--cross-check", action="store_true", help="compare exact values with an mpmath direct sum")
    parser.add_argument("--digits", type=int, default=80)
    args = parser.parse_args()
    if args.prime < 2 or any(args.prime % divisor == 0 for divisor in range(2, isqrt(args.prime) + 1)):
        parser.error("--prime must be prime")
    parameters = (args.alpha, args.m, args.mp, args.n, args.np)
    if any(value % args.prime == 0 for value in parameters):
        parser.error("alpha, m, mp, n, and np must be nonzero modulo prime")
    if args.digits < 30:
        parser.error("--digits must be at least 30")
    if args.cross_check:
        try:
            from mpmath import mp as numeric
        except ImportError as error:
            parser.error("--cross-check requires the already installed mpmath package")
    frequencies = args.frequency or [(0, 0), (1, 0), (0, 1)]
    checks = []
    for h, k in frequencies:
        exact = fourier2(args.prime, *parameters, h, k)
        item = {"frequency": [h % args.prime, k % args.prime], "exact_coefficients": exact.as_json()}
        if args.cross_check:
            direct = direct_fourier2(numeric, args.prime, *parameters, h, k, args.digits)
            error = abs(exact.as_complex(numeric, args.digits) - direct)
            item["complex_abs_error"] = numeric.nstr(error, 8)
            if error > numeric.mpf(10) ** (-(args.digits - 10)):
                raise AssertionError("exact cyclotomic and direct Fourier computations disagree")
        checks.append(item)
    zero_extension = all(kernel(args.prime, args.alpha, args.m, args.n, r1, r2).values == Cyclotomic.zero(args.prime).values for r1 in range(args.prime) for r2 in range(args.prime) if r1 == 0 or r2 == 0)
    correlation_conjugation = all(
        correlation(args.prime, first, second, phase).conjugate().values
        == correlation(args.prime, second, first, -phase).values
        for first in range(1, args.prime)
        for second in range(1, args.prime)
        for phase in range(args.prime)
    )
    result = {
        "status": "FINITE_FORMULA_REPLAY",
        "prime": args.prime,
        "frequencies": checks,
        "zero_extension_verified": zero_extension,
        "correlation_conjugation_verified": correlation_conjugation,
    }
    if args.cross_check:
        max_kernel = max(abs(kernel(args.prime, args.alpha, args.m, args.n, r1, r2).as_complex(numeric, args.digits)) for r1 in range(args.prime) for r2 in range(args.prime))
        kappa = 1 + numeric.mpf(1) / args.prime + numeric.mpf(1) / args.prime**2
        result["kernel_max_abs"] = numeric.nstr(max_kernel, 12)
        result["stated_kernel_bound"] = numeric.nstr(6 * numeric.sqrt(args.prime) + kappa, 12)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
