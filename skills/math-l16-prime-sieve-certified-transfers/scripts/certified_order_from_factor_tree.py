#!/usr/bin/env python3
"""Recover the exact order of a supplied unit from a certified factor tree."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from math import gcd


def is_prime_trial(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def factor_by_trial(value: int) -> Counter[int]:
    factors: Counter[int] = Counter()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] += 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        factors[value] += 1
    return factors


def parse_prime_power(token: str) -> tuple[int, int]:
    try:
        left, right = token.split("^", 1)
        prime, exponent = int(left), int(right)
    except ValueError as error:
        raise ValueError(f"invalid prime-power token {token!r}; use p^e") from error
    if not is_prime_trial(prime) or exponent < 1:
        raise ValueError(f"{token!r} must be a prime to a positive exponent")
    return prime, exponent


def recover_order(n: int, base: int, prime_powers: list[tuple[int, int]]) -> dict[str, object]:
    if n < 2:
        raise ValueError("n must be at least 2")
    given: Counter[int] = Counter()
    for prime, exponent in prime_powers:
        if prime in given:
            raise ValueError("each prime belongs in one combined p^e token")
        given[prime] = exponent
    reconstructed = 1
    phi = 1
    phi_factors: Counter[int] = Counter()
    for prime, exponent in sorted(given.items()):
        reconstructed *= prime**exponent
        phi *= (prime - 1) * prime ** (exponent - 1)
        phi_factors.update(factor_by_trial(prime - 1))
        if exponent > 1:
            phi_factors[prime] += exponent - 1
    if reconstructed != n:
        raise ValueError("the supplied prime powers do not multiply to n")
    base %= n
    if gcd(base, n) != 1:
        raise ValueError("base must be a unit modulo n")
    order = phi
    for prime in sorted(phi_factors):
        while order % prime == 0 and pow(base, order // prime, n) == 1:
            order //= prime
    assert pow(base, order, n) == 1
    assert all(order % q or pow(base, order // q, n) != 1 for q in factor_by_trial(order))
    return {
        "n": n,
        "base": base,
        "supplied_factor_tree": [{"prime": q, "exponent": e} for q, e in sorted(given.items())],
        "phi_n": phi,
        "phi_factorization": [{"prime": q, "exponent": e} for q, e in sorted(phi_factors.items())],
        "order": order,
        "order_factorization": [
            {"prime": q, "exponent": e} for q, e in sorted(factor_by_trial(order).items())
        ],
        "scope": (
            "Exact for this supplied complete prime-power factorization and this unit. "
            "It neither finds nor certifies a factorization that was not supplied."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("base", type=int)
    parser.add_argument("prime_powers", nargs="+", help="complete distinct factorization tokens p^e")
    args = parser.parse_args()
    try:
        result = recover_order(args.n, args.base, [parse_prime_power(x) for x in args.prime_powers])
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
