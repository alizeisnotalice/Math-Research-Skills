#!/usr/bin/env python3
"""Certify the R79 beta-product and its R78 one-prime rounding consequence.

The optional compression record is conditional on a separately certified strict
interval for ``target - A``.  It deliberately does not approximate gamma.
"""
import argparse
import json
from fractions import Fraction
from math import comb, isqrt, lcm, prod
import sys
from pathlib import Path


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an exact integer or rational string")
    try:
        result = Fraction(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be an exact integer or a/b rational") from error
    return result


def primes_through(limit):
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for candidate in range(2, isqrt(limit) + 1):
        if sieve[candidate]:
            sieve[candidate * candidate : limit + 1 : candidate] = b"\x00" * (
                ((limit - candidate * candidate) // candidate) + 1
            )
    return [candidate for candidate in range(2, limit + 1) if sieve[candidate]]


def lcm_through(limit):
    result = 1
    for value in range(1, limit + 1):
        result = lcm(result, value)
    return result


def as_text(value):
    return str(value.numerator) if value.denominator == 1 else str(value)


def beta_product(m):
    if type(m) is not int or m < 1:
        raise ValueError("each tensor_m entry must be an integer at least 1")
    levels = []
    current = m
    while current > 1:
        a = (current - 1) // 2
        b = current - 1 - a
        q = current * comb(current - 1, a)
        levels.append({"k": current, "a": a, "b": b, "beta_denominator": q})
        current //= 2
    denominator = prod(level["beta_denominator"] for level in levels)
    d_m = lcm_through(m)
    coefficient, remainder = divmod(denominator, d_m)
    if remainder or coefficient <= 0:
        raise AssertionError("halving beta product failed to contain 1/lcm(1,...,m)")
    integral = Fraction(coefficient, denominator)
    if integral != Fraction(1, d_m):
        raise AssertionError("factored beta integral did not equal 1/d_m")
    return {
        "m": m,
        "variables": len(levels),
        "levels": levels,
        "total_degree": sum(level["k"] - 1 for level in levels),
        "lcm_1_to_m": d_m,
        "integer_prefactor": coefficient,
        "integral": as_text(integral),
    }


def one_prime_compression(record):
    if not isinstance(record, dict):
        raise ValueError("compression must be an object")
    raw_t = rational(record.get("T"), "compression.T")
    raw_h = rational(record.get("H"), "compression.H")
    if raw_t.denominator != 1 or raw_h.denominator != 1 or raw_t <= 0 or raw_h < 2:
        raise ValueError("compression requires positive integer T and integer H >= 2")
    t, h = raw_t.numerator, raw_h.numerator
    a = rational(record.get("A"), "compression.A")
    lower = rational(record.get("target_minus_A_lower"), "compression.target_minus_A_lower")
    upper = rational(record.get("target_minus_A_upper"), "compression.target_minus_A_upper")
    if not (Fraction(0) < lower < upper):
        raise ValueError("the certified target-minus-A interval must be strictly positive")

    d_h = lcm_through(h)
    p = primes_through(h)[-1]
    scale = t * d_h
    if scale % p:
        raise AssertionError("the largest prime at most H must divide T*d_H")
    rounded_integer = (scale * a).numerator // (scale * a).denominator
    fractional_remainder = scale * a - rounded_integer
    q = scale // p
    b = Fraction(rounded_integer, p)
    error_lower = q * lower + fractional_remainder / p
    error_upper = q * upper + fractional_remainder / p
    if not (Fraction(0) < error_lower <= error_upper):
        raise AssertionError("positive target error was not preserved")
    return {
        "H": h,
        "d_H": d_h,
        "largest_prime_at_most_H": p,
        "q": q,
        "B": as_text(b),
        "B_denominator": b.denominator,
        "B_denominator_divides_p": p % b.denominator == 0,
        "rounded_integer_floor_dH_T_A": rounded_integer,
        "rounded_integer_mod_p": rounded_integer % p,
        "fractional_remainder_dH_T_A": as_text(fractional_remainder),
        "strict_error_lower": as_text(error_lower),
        "strict_error_upper": as_text(error_upper),
        "strict_error_upper_lt_one": error_upper < 1,
        "identity": "q*(target)-B = q*(target-A) + {d_H*T*A}/p",
    }


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="exact JSON certificate")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        if not isinstance(data, dict):
            raise ValueError("input must be a JSON object")
        values = data.get("tensor_m")
        if not isinstance(values, list) or not values:
            raise ValueError("tensor_m must be a nonempty list")
        tensor = [beta_product(value) for value in values]
        output = {"tensor_certificates": tensor}
        if "compression" in data:
            output["one_prime_compression"] = one_prime_compression(data["compression"])
        print(json.dumps(output, indent=2, sort_keys=True))
    except (ValueError, TypeError, KeyError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
