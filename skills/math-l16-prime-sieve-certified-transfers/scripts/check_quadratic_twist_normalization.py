#!/usr/bin/env python3
"""Check a signed squarefree twist normalization and specified good-prime factors."""

from argparse import ArgumentParser
import json
from pathlib import Path


def factor(value):
    """Return the prime factorization of a positive integer by trial division."""
    powers = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            powers[divisor] = powers.get(divisor, 0) + 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        powers[value] = powers.get(value, 0) + 1
    return powers


def twist(a, b, multiplier):
    return a * multiplier**2, b * multiplier**3


def legendre(value, prime):
    symbol = pow(value, (prime - 1) // 2, prime)
    return -1 if symbol == prime - 1 else symbol


def trace(a, b, prime):
    return -sum(legendre(x**3 + a*x + b, prime) for x in range(prime))


def audit(data):
    if not isinstance(data, dict) or set(data) != {"curve", "family_conductor", "parameter", "primes"}:
        raise ValueError("input needs curve, family_conductor, parameter, and primes")
    curve = data["curve"]
    conductor = data["family_conductor"]
    parameter = data["parameter"]
    primes = data["primes"]
    if not isinstance(curve, list) or len(curve) != 2 or any(type(c) is not int for c in curve):
        raise ValueError("curve must be [A,B] for y^2=x^3+Ax+B with integer coefficients")
    if type(conductor) is not int or conductor <= 0:
        raise ValueError("family_conductor must be a positive integer")
    if type(parameter) is not int or not parameter:
        raise ValueError("parameter must be a nonzero signed squarefree integer")
    if not isinstance(primes, list) or any(type(p) is not int or p < 3 for p in primes):
        raise ValueError("primes must be a list of odd primes")
    a, b = curve
    discriminant = -16 * (4*a**3 + 27*b**2)
    if not discriminant:
        raise ValueError("displayed curve is singular")
    excluded = set(factor(2 * conductor))
    divisors = factor(abs(parameter))
    if any(exponent != 1 for exponent in divisors.values()):
        raise ValueError("parameter must be squarefree")
    s_part = 1
    for prime in excluded & divisors.keys():
        s_part *= prime
    outside = parameter // s_part
    sign = 1 if outside % 4 == 1 else -1
    d = sign * outside
    signed_s_part = sign * s_part
    inside_curve = twist(a, b, signed_s_part)
    composed_curve = twist(*inside_curve, d)
    if composed_curve != twist(a, b, parameter):
        raise RuntimeError("displayed twist multiplication failed")
    euler_factors = []
    for prime in sorted(set(primes)):
        if factor(prime) != {prime: 1} or prime in excluded:
            raise ValueError(f"{prime} is not an odd prime outside the excluded set")
        if discriminant % prime == 0:
            raise ValueError(f"displayed model has singular reduction at {prime}")
        base_trace = trace(a, b, prime)
        if prime in divisors:
            euler_factors.append({"prime": prime, "base_trace": base_trace, "inverse_factor": [1],
                                  "route": "squarefree-ramified"})
        else:
            twisted_trace = trace(*composed_curve, prime)
            character = legendre(parameter, prime)
            if twisted_trace != character * base_trace:
                raise RuntimeError(f"twisted point count failed at {prime}")
            euler_factors.append({"prime": prime, "base_trace": base_trace, "twisted_trace": twisted_trace,
                                  "character": character, "inverse_factor": [1, -twisted_trace, prime],
                                  "route": "point-count"})
    return {
        "excluded_primes": sorted(excluded),
        "signed_s_part": signed_s_part,
        "admissible_parameter": d,
        "inside_curve": inside_curve,
        "composed_curve": composed_curve,
        "euler_factors": euler_factors,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
