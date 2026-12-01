#!/usr/bin/env python3
"""Exact finite R93 least-term Bessel bracket and Farey certificate.

The construction is a finite calculation at one dyadic centre and cutoff.
It recomputes the two rational endpoints, independently encloses gamma by an
Euler--Maclaurin interval, and proves the least denominator in the outward
dyadic enclosure using determinant-one Farey parents.  It makes no claim
about an infinite family of centres or the irrationality of gamma.
"""

from __future__ import annotations

import argparse
from collections.abc import Iterator
from fractions import Fraction as Q
from functools import cache
import json
from math import ceil, comb, factorial, floor
from pathlib import Path
import sys
from typing import Any


def fraction_text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def floor_log2(value: Q) -> int:
    if value <= 0:
        raise ValueError("floor_log2 requires a positive rational")
    guess = value.numerator.bit_length() - value.denominator.bit_length()
    power = Q(1 << guess) if guess >= 0 else Q(1, 1 << -guess)
    return guess if power <= value else guess - 1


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


def moment(z: int, cutoff: int) -> tuple[Q, int]:
    """Return R_K(z) and the integer normalizer D_K by the Bessel recurrence."""
    if z < 1 or cutoff < 0:
        raise ValueError("z must be positive and cutoff nonnegative")
    denominator, numerator, power = 1, 0, 1
    for j in range(1, cutoff + 1):
        power *= z * z
        numerator = j * j * numerator + j * denominator
        denominator = j * j * denominator + power
    return harmonic(cutoff) - Q(numerator, denominator), denominator


def correction_shift(z: int) -> Q:
    """The R93 rational approximation to the least-term coefficient beta_z."""
    return Q(5, 12) + Q(373, 8640 * z) - Q(61681, 2903040 * z * z)


def normalized_bracket(z: int, cutoff: int) -> tuple[Q, Q]:
    """Return the rational midpoint and radius W_K^-/W_K^+ at one argument."""
    value, denominator = moment(z, cutoff)
    product_sum = product_term = Q(1, 4 * z)
    for j in range(1, 2 * z + 1):
        product_term *= Q((2 * j - 1) ** 3, 32 * z * z * j)
        product_sum += product_term
    normalizer = Q(denominator, factorial(cutoff) ** 2)
    midpoint = value - (product_sum - correction_shift(z) * product_term) / normalizer**2
    radius = product_term / (z * z * normalizer**2)
    if radius <= 0:
        raise ArithmeticError("least-term radius is not positive")
    return midpoint, radius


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


def farey_minimum(lower: Q, upper: Q) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
    """Farey parents around [lower, upper] and its least-denominator member.

    Vectors are (positive denominator, numerator).  The interval is closed;
    the returned parents are strictly outside it and their mediant is inside.
    """
    if not 0 < lower <= upper < 1:
        raise ValueError("Farey interval must lie strictly inside (0, 1)")
    left, right = (1, floor(lower)), (0, 1)

    def add(first: tuple[int, int], second: tuple[int, int], count: int = 1) -> tuple[int, int]:
        return first[0] + count * second[0], first[1] + count * second[1]

    def error(vector: tuple[int, int], point: Q) -> Q:
        return vector[0] * point - vector[1]

    while True:
        middle = add(left, right)
        if error(middle, lower) > 0:
            left = add(left, right, ceil(error(left, lower) / -error(right, lower)) - 1)
        elif error(middle, upper) < 0:
            right = add(right, left, ceil(-error(right, upper) / error(left, upper)) - 1)
        else:
            break
    if left[0] * right[1] - left[1] * right[0] != 1:
        raise ArithmeticError("Farey parents lost determinant one")
    if not (Q(left[1], left[0]) < lower <= Q(middle[1], middle[0]) <= upper < Q(right[1], right[0])):
        raise ArithmeticError("Farey minimum certificate is malformed")
    return left, right, middle


def positive_integer(raw: Any, name: str) -> int:
    if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
        raise ValueError(f"{name} must be a positive integer")
    return raw


def parse(raw: Any) -> tuple[int, int, int, dict[str, str], dict[str, Any]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required, optional = {"h", "K", "rounding_bits"}, {"source", "expected"}
    if not required <= raw.keys() <= required | optional:
        raise ValueError("input fields are h, K, rounding_bits, optional source, and optional expected")
    h, cutoff, rounding_bits = (positive_integer(raw[key], key) for key in ("h", "K", "rounding_bits"))
    m = 1 << h
    if cutoff < 8 * m:
        raise ValueError("R93 finite replay requires K >= 8m")
    source = raw.get("source", {})
    expected = raw.get("expected", {})
    if not isinstance(source, dict) or any(not isinstance(key, str) or not isinstance(value, str) for key, value in source.items()):
        raise ValueError("source must be a string map when supplied")
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object when supplied")
    return h, cutoff, rounding_bits, source, expected


def certificate(raw: Any) -> dict[str, Any]:
    h, cutoff, rounding_bits, source, expected = parse(raw)
    m = 1 << h
    midpoint_m, radius_m = normalized_bracket(m, cutoff)
    midpoint_2m, radius_2m = normalized_bracket(2 * m, cutoff)
    midpoint = (h + 1) * midpoint_m - h * midpoint_2m
    radius = (h + 1) * radius_m - h * radius_2m
    if radius <= 0:
        raise ArithmeticError("combined R93 radius is not positive")
    lower, upper = midpoint - radius, midpoint + radius
    required_bits = 36 - floor_log2(radius)
    if rounding_bits < required_bits:
        raise ValueError(f"rounding_bits insufficient: need at least {required_bits}")
    gamma_lower, gamma_upper = gamma_euler_maclaurin_interval(rounding_bits)
    if not (lower < gamma_lower <= gamma_upper < upper):
        raise ArithmeticError("independent Euler--Maclaurin interval does not lie strictly in the Bessel bracket")
    outer_lower, outer_upper = outward(lower, upper, rounding_bits)
    left, right, selected = farey_minimum(outer_lower, outer_upper)
    q, a = left
    form_lower, form_upper = q * gamma_lower - a, q * gamma_upper - a
    if not (0 < form_lower <= form_upper < q * outer_upper - a):
        raise ArithmeticError("strict positive integer form did not reproduce")
    result = {
        "status": "finite_r93_bessel_minimal_term_bracket",
        "scope": (
            "A finite exact certificate for this one dyadic center and cutoff: the displayed R93 rational "
            "bracket strictly contains gamma, and its Farey mediant has the least positive denominator in "
            "the outward dyadic enclosure. It does not prove an infinite family, unbounded denominators, "
            "or the irrationality of gamma."
        ),
        "h": h,
        "m": m,
        "K": cutoff,
        "source": source,
        "rounding_bits": rounding_bits,
        "required_rounding_bits": required_bits,
        "bracket_width_log2_floor": floor_log2(2 * radius),
        "distance_below_gamma_log2_floor": [floor_log2(gamma_lower - lower), floor_log2(gamma_upper - lower)],
        "distance_above_gamma_log2_floor": [floor_log2(upper - gamma_upper), floor_log2(upper - gamma_lower)],
        "outer_dyadic_interval": {"lower": fraction_text(outer_lower), "upper": fraction_text(outer_upper)},
        "farey_parents_q_a": {"left": list(left), "right": list(right), "determinant": 1},
        "interval_minimum_denominator": selected[0],
        "positive_integer_form_interval": {"lower": fraction_text(form_lower), "upper": fraction_text(form_upper)},
        "positive_integer_form_upper_log2_floor": floor_log2(form_upper),
        "independent_gamma_enclosure": "exact Euler--Maclaurin with rational atanh-series log bounds",
        "uses_gamma_digits": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    fixture = json.loads((examples / "bessel-minimal-term-brackets-r93-positive.json").read_text(encoding="utf-8"))
    accepted = certificate(fixture)
    rejected_input = dict(fixture)
    rejected_input["rounding_bits"] = accepted["required_rounding_bits"] - 1
    try:
        certificate(rejected_input)
    except ValueError as error:
        rejected = "insufficient" in str(error)
    else:
        rejected = False
    return {
        "status": "self-test",
        "fixture": "bessel-minimal-term-brackets-r93-positive.json",
        "h": accepted["h"],
        "K": accepted["K"],
        "insufficient_precision_rejected": rejected,
        "all_checks_passed": accepted["status"] == "finite_r93_bessel_minimal_term_bracket" and rejected,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = self_test() if args.self_test else certificate(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        if args.self_test and not result["all_checks_passed"]:
            raise SystemExit(1)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
