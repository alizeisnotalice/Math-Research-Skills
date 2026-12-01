"""Exact rational Euler--Maclaurin enclosure of the Euler--Mascheroni constant."""

from collections.abc import Iterator
from fractions import Fraction as Q
from functools import cache
from math import ceil, comb, floor


def outward(lower: Q, upper: Q, bits: int) -> tuple[Q, Q]:
    if bits < 1 or lower > upper:
        raise ValueError("invalid dyadic outward enclosure")
    scale = 1 << bits
    return Q(floor(lower * scale), scale), Q(ceil(upper * scale), scale)


@cache
def harmonic(n: int) -> Q:
    if n < 0:
        raise ValueError("harmonic index must be nonnegative")
    return sum((Q(1, k) for k in range(1, n + 1)), Q())


def log_series(x: Q, bits: int) -> tuple[Q, Q]:
    """Exact atanh-series enclosure of log(x), rounded out to dyadic endpoints."""
    if x <= 0 or bits < 1:
        raise ValueError("log enclosure requires a positive argument and precision")
    t = (x - 1) / (x + 1)
    total, power, degree = Q(), t, 1
    while True:
        total += 2 * power / degree
        power *= t * t
        degree += 2
        tail = 2 * power / (degree * (1 - t * t))
        if tail <= Q(1, 1 << bits):
            return outward(total, total + tail, bits)


@cache
def log_interval(integer: int, bits: int) -> tuple[Q, Q]:
    if integer < 1:
        raise ValueError("log argument must be positive")
    exponent = integer.bit_length() - 1
    log_two_lower, log_two_upper = log_series(Q(2), bits)
    scaled_lower, scaled_upper = log_series(Q(integer, 1 << exponent), bits)
    return exponent * log_two_lower + scaled_lower, exponent * log_two_upper + scaled_upper


def bernoulli_evens(count: int) -> Iterator[Q]:
    """Yield B_2 through B_(2*count) on demand by the triangular recurrence.

    Odd Bernoulli numbers beyond B_1 vanish. The enclosure only needs terms
    through the first omitted term smaller than its precision target.
    """
    if count < 0:
        raise ValueError("Bernoulli count must be nonnegative")
    values = [Q(1)]
    for r in range(1, count + 1):
        degree = 2 * r
        numerator = Q(1) - Q(degree + 1, 2)
        numerator += sum((comb(degree + 1, 2 * j) * values[j] for j in range(1, r)), Q())
        values.append(-numerator / (degree + 1))
        yield values[-1]


def gamma_euler_maclaurin_interval(bits: int) -> tuple[Q, Q]:
    """Directed exact Euler--Maclaurin enclosure, independent of the Bessel bracket."""
    if bits < 1:
        raise ValueError("gamma enclosure precision must be positive")
    n = 1 << bits.bit_length()
    log_lower, log_upper = log_interval(n, bits + 8)
    center = harmonic(n) - Q(1, 2 * n)
    for k, bernoulli_value in enumerate(bernoulli_evens(n), start=1):
        term = bernoulli_value / (2 * k * n ** (2 * k))
        if abs(term) < Q(1, 1 << bits):
            return outward(center - log_upper + min(term, 0), center - log_lower + max(term, 0), bits)
        center += term
    raise ArithmeticError("Euler--Maclaurin remainder target was not reached")
