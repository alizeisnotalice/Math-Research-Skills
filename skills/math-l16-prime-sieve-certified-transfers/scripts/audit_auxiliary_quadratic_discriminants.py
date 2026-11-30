#!/usr/bin/env python3
"""Audit finite local conditions for a pair of auxiliary quadratic discriminants."""

from __future__ import annotations

import argparse
import json
from math import gcd, isqrt


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    return all(value % divisor for divisor in range(2, isqrt(value) + 1))


def prime_divisors(value: int) -> list[int]:
    value = abs(value)
    out: list[int] = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            out.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        out.append(value)
    return out


def is_squarefree(value: int) -> bool:
    return all(value % (prime * prime) for prime in prime_divisors(value))


def jacobi(numerator: int, odd_denominator: int) -> int:
    if odd_denominator <= 0 or odd_denominator % 2 == 0:
        raise ValueError("Jacobi denominator must be positive and odd")
    numerator %= odd_denominator
    answer = 1
    while numerator:
        while numerator % 2 == 0:
            numerator //= 2
            if odd_denominator % 8 in (3, 5):
                answer = -answer
        numerator, odd_denominator = odd_denominator, numerator
        if numerator % 4 == odd_denominator % 4 == 3:
            answer = -answer
        numerator %= odd_denominator
    return answer if odd_denominator == 1 else 0


def kronecker_at_prime(discriminant: int, prime: int) -> int:
    if prime == 2:
        residue = discriminant % 8
        return 1 if residue == 1 else -1 if residue == 5 else 0
    return jacobi(discriminant, prime)


def negative_odd_fundamental(discriminant: int) -> bool:
    return discriminant < 0 and discriminant % 2 and discriminant % 4 == 1 and is_squarefree(abs(discriminant))


def audit(conductor: int, selected_prime: int, d: int, d_prime: int) -> dict[str, object]:
    if conductor < 1 or not is_prime(selected_prime):
        raise ValueError("conductor must be positive and selected_prime must be prime")
    support = prime_divisors(2 * conductor * selected_prime)
    modulus = 8
    for q in prime_divisors(conductor * selected_prime):
        modulus *= q
    splitting = {
        str(q): {"D": kronecker_at_prime(d, q), "D_prime": kronecker_at_prime(d_prime, q)}
        for q in support
    }
    return {
        "conductor": conductor,
        "selected_prime": selected_prime,
        "D": d,
        "D_prime": d_prime,
        "support_primes": support,
        "negative_odd_fundamental": {"D": negative_odd_fundamental(d), "D_prime": negative_odd_fundamental(d_prime)},
        "coprime": gcd(d, d_prime) == 1,
        "splitting_symbols": splitting,
        "all_support_primes_split": all(x["D"] == x["D_prime"] == 1 for x in splitting.values()),
        "jacobi_D_over_abs_D_prime": jacobi(d, abs(d_prime)) if d_prime % 2 else 0,
        "construction_congruences": {
            "D_prime_mod_abs_D": d_prime % abs(d),
            "required_minus_one_mod_abs_D": (d_prime + 1) % abs(d) == 0,
            "support_modulus": modulus,
            "D_prime_mod_support_modulus": d_prime % modulus,
            "required_one_mod_support_modulus": d_prime % modulus == 1,
        },
        "scope": (
            "Finite integer audit only. Passing conditions neither constructs a density argument nor verifies "
            "analytic ranks, Selmer data, excluded CM fields, or the existence assertion of the source lemma."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("conductor", type=int)
    parser.add_argument("selected_prime", type=int)
    parser.add_argument("D", type=int)
    parser.add_argument("D_prime", type=int)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.conductor, args.selected_prime, args.D, args.D_prime), ensure_ascii=False, indent=2, sort_keys=True))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
