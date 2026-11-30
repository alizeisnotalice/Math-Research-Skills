#!/usr/bin/env python3
"""Certify the finite coefficientwise weight inequalities in Lemma 6.2."""

import json
import sys
from fractions import Fraction
from pathlib import Path


def rational(value: object) -> Fraction:
    try:
        return Fraction(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"not an exact rational: {value!r}") from exc


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def verify(data: dict[str, object]) -> list[tuple[str, Fraction]]:
    p = data.get("p")
    if not isinstance(p, int) or not is_prime(p):
        raise ValueError("p must be a prime integer")
    outer = rational(data.get("outer_theta_exponent"))
    inner = rational(data.get("inner_theta_exponent"))
    if outer < 1 or inner < 1:
        raise ValueError("both theta shrink exponents must be at least one")
    terms = data.get("terms")
    if not isinstance(terms, list) or not terms:
        raise ValueError("terms must be a nonempty list")

    results: list[tuple[str, Fraction]] = []
    for term in terms:
        if not isinstance(term, dict):
            raise ValueError("each term must be an object")
        numerator, depth = term.get("numerator"), term.get("p_denominator_power")
        if not isinstance(numerator, int) or numerator == 0:
            raise ValueError("term numerator must be a nonzero integer")
        if not isinstance(depth, int) or depth < 0:
            raise ValueError("p_denominator_power must be a nonnegative integer")
        if depth and numerator % p == 0:
            raise ValueError("positive p_denominator_power requires p-coprime numerator")
        base = Fraction(1, p**depth)
        magnitude = abs(Fraction(numerator, p**depth))
        margin = (outer if numerator > 0 else inner) * magnitude - base
        if margin < 0:
            side = "outer" if numerator > 0 else "inner"
            raise ValueError(
                f"{side} weight gate fails for u={numerator}/{p}^{depth}: margin {margin}"
            )
        results.append((f"{numerator}/{p}^{depth}", margin))
    return results


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {Path(sys.argv[0]).name} INPUT.json", file=sys.stderr)
        return 64
    try:
        with Path(sys.argv[1]).open(encoding="utf-8") as handle:
            data = json.load(handle)
        results = verify(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"REJECTED: {exc}")
        return 2
    print("ACCEPTED finite Kummer weight gate")
    for monomial, margin in results:
        print(f"  u={monomial}: residual theta exponent {margin}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
