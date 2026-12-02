#!/usr/bin/env python3
"""Verify the arithmetic inputs to a supplied B–B sextic lifting record."""

import argparse
from fractions import Fraction
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys


def exact_rational(value):
    if type(value) not in (str, int):
        raise ValueError("x must be an exact rational string or integer")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("x is not an exact rational") from error


def is_prime(value):
    if type(value) is not int or value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    return all(value % divisor for divisor in range(3, isqrt(value) + 1, 2))


def prime_set(raw, name):
    if not isinstance(raw, list) or any(not is_prime(item) for item in raw):
        raise ValueError(f"{name} must list primes")
    if len(raw) != len(set(raw)):
        raise ValueError(f"{name} contains duplicate primes")
    return set(raw)


def remove_supported_factors(value, support_product):
    """Return the factor of a positive integer supported away from this set."""
    while (common := gcd(value, support_product)) > 1:
        value //= common
    return value


def check(data):
    fields = {"x", "squarefree_prime_support", "exceptional_primes", "cover_degree", "lift"}
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("supply x, squarefree_prime_support, exceptional_primes, cover_degree and lift")
    x = exact_rational(data["x"])
    a, b = x.numerator, x.denominator
    sextic_numerator = prod(a*a - (root*b)**2 for root in (1, 3, 5))
    if not sextic_numerator:
        raise ValueError("the sextic vanishes at x")

    squarefree_primes = prime_set(data["squarefree_prime_support"], "squarefree_prime_support")
    squarefree_abs = prod(squarefree_primes)
    quotient, remainder = divmod(abs(sextic_numerator), squarefree_abs)
    root = isqrt(quotient)
    if remainder or root*root != quotient:
        raise ValueError("supplied squarefree primes do not give the sextic squareclass")
    D = squarefree_abs if sextic_numerator > 0 else -squarefree_abs
    base_degree = 1 if D == 1 else 2
    base_discriminant = D if D % 4 == 1 else 4*D

    exceptional = prime_set(data["exceptional_primes"], "exceptional_primes")
    if 2 not in exceptional:
        raise ValueError("exceptional_primes must include 2")
    N0 = prod(exceptional)
    cover_degree = data["cover_degree"]
    if type(cover_degree) is not int or cover_degree < 1:
        raise ValueError("cover_degree must be a positive integer")

    lift = data["lift"]
    lift_fields = {"absolute_degree", "discriminant", "omitted_place_norm_product"}
    if not isinstance(lift, dict) or set(lift) != lift_fields:
        raise ValueError("lift must supply its degree, discriminant and omitted place norms")
    degree = lift["absolute_degree"]
    discriminant = lift["discriminant"]
    norms = lift["omitted_place_norm_product"]
    if any(type(value) is not int for value in (degree, discriminant, norms)):
        raise ValueError("lift fields must be integers")
    if degree < 1 or degree % base_degree or degree > base_degree * cover_degree:
        raise ValueError("lift degree is incompatible with the base field and cover degree")
    if discriminant == 0 or norms < 1:
        raise ValueError("discriminant must be nonzero and norms positive")
    if remove_supported_factors(norms, N0) != 1 or any(norms % p for p in exceptional):
        raise ValueError("the radical of the omitted place norms must equal N0")
    if remove_supported_factors(abs(discriminant), N0 * squarefree_abs) != 1:
        raise ValueError("lift discriminant has prime support outside N0 and D_x")

    relative_degree = degree // base_degree
    if abs(discriminant) % abs(base_discriminant)**relative_degree:
        raise ValueError("lift discriminant fails discriminant transitivity")
    if relative_degree == 1 and discriminant != base_discriminant:
        raise ValueError("a degree-one lift must have the base field discriminant")
    radical = prod(p for p in exceptional | squarefree_primes
                   if norms % p == 0 or discriminant % p == 0)
    N0D = N0 * squarefree_abs
    if N0D % radical:
        raise ArithmeticError("the required radical divisibility failed")
    return {
        "status": "verified-sextic-lift-arithmetic",
        "G_at_x": str(Fraction(sextic_numerator, b**6)),
        "D_x": D,
        "square_multiplier": str(Fraction(root, b**3)),
        "base_degree": base_degree,
        "base_discriminant": base_discriminant,
        "relative_lift_degree": relative_degree,
        "N0": N0,
        "radical_omitted_norms_times_abs_discriminant": radical,
        "N0_times_abs_D_x": N0D,
        "scope": "Exact arithmetic for a supplied lift record. Existence of the lift, the exceptional set from integral models, and the Faltings-height transfer have separate hypotheses.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, sort_keys=True))
    except (OSError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
