#!/usr/bin/env python3
"""Certify the finite centered-telescope construction from Euler-gamma R74.

The input names a degree ``L``.  This program constructs the prescribed
integer weight vector, replays the two signed Newton grids exactly, and emits
the reduced rational approximant and strict positive rational bounds for its
raw gamma remainder.  It is a finite certificate.  In particular, removing
the displayed power of two leaves the odd denominator unresolved.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import factorial, isqrt, prod
from pathlib import Path
from typing import Any

from check_sondow_cell_interpolation import factors, grid_start, interpolant, primes_through, text


Q = Fraction


def v_p(value: int, prime: int) -> int:
    """Return the valuation of a positive integer at a prime."""
    if value < 1 or prime < 2:
        raise ValueError("valuation requires a positive integer and a prime")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def anchor_root(center: int) -> int:
    """The integer nearest to the positive square root, with upward ties."""
    if center < 1:
        raise ValueError("center must be positive")
    return (1 + isqrt(4 * center)) // 2


def centered_weights(degree: int) -> dict[int, int]:
    """Construct and combine the R74 short-product weight vector exactly."""
    center = degree // 2
    m = anchor_root(center)
    if m < 2:
        raise ValueError("degree is too small for the centered telescope")
    h = (m - 1).bit_length()
    weights: Counter[int] = Counter({m * m: 1})
    for k in range(m, 2 * m):
        # This integer is nearest to center/(k+1/2), with the specified tie.
        multiplier = (4 * center + 2 * k + 1) // (4 * k + 2)
        coefficient = -2 * h + 2 * (k < 2**h)
        weights[(k + 1) * multiplier] += coefficient
        weights[k * multiplier] -= coefficient
    return {index: weight for index, weight in sorted(weights.items()) if weight}


def logarithmic_rows(weights: dict[int, int]) -> dict[str, str]:
    rows: Counter[int] = Counter()
    for index, weight in weights.items():
        for prime, exponent in factors(index).items():
            rows[prime] += weight * exponent
    if sum(weights.values()) != 1:
        raise ArithmeticError("the endpoint coefficient is not one")
    if any(rows.values()):
        raise ArithmeticError("the centered product did not cancel every prime-log row")
    return {str(prime): str(rows[prime]) for prime in sorted(rows)}


def positive_remainder_bounds(degree: int, weights: dict[int, int]) -> tuple[Q, Q]:
    """Sum the R74 signed-cell factorial bounds after their signs align."""
    lower = Q()
    upper = Q()
    for index, weight in weights.items():
        start = grid_start(index, weight)
        left = index - start
        right = start + degree - index - 1
        if min(left, right) < 0:
            raise ArithmeticError("a selected cell is outside its signed interpolation grid")
        scale = Q(abs(weight) * factorial(left) * factorial(right),
                  6 * prod(range(start, start + degree + 1)))
        lower += scale * min(left + 1, right + 1) / (index + 1)
        upper += scale * 3 * max(left + 1, right + 1) / index * Q(start + degree, degree)
    if not Q() < lower < upper:
        raise ArithmeticError("the positive factorial bounds are not strictly ordered")
    return lower, upper


def denominator_powers(denominator: int, degree: int) -> dict[str, str]:
    """Factor the entire reduced denominator using the proven grid prime range."""
    remaining = denominator
    powers: dict[str, str] = {}
    for prime in primes_through(degree + 1):
        exponent = v_p(remaining, prime)
        if exponent:
            powers[str(prime)] = str(exponent)
            remaining //= prime**exponent
    if remaining != 1:
        raise ArithmeticError("a reduced-denominator prime exceeds the grid range")
    two_exponent = int(powers.get("2", "0"))
    two_part = 2**two_exponent
    return {
        "reduced_denominator": str(denominator),
        "prime_exponents": powers,
        "two_primary_exponent": str(two_exponent),
        "two_primary_part": str(two_part),
        "odd_part": str(denominator // two_part),
        "factorization_complete": True,
    }


def require_expected(raw: Any, result: dict[str, Any]) -> None:
    if raw is None:
        return
    if not isinstance(raw, dict):
        raise ValueError("expected must be an object")
    observed = {
        "weight_norm": result["weight_norm"],
        "approximant": result["approximant"],
        "two_primary_exponent": result["reduced_denominator"]["two_primary_exponent"],
        "odd_part": result["reduced_denominator"]["odd_part"],
        "raw_remainder_lower": result["raw_remainder"]["strict_lower"],
        "raw_remainder_upper": result["raw_remainder"]["strict_upper"],
    }
    if set(raw) - set(observed):
        raise ValueError("expected contains an unsupported assertion")
    for key, expected in raw.items():
        if not isinstance(expected, str) or observed[key] != expected:
            raise AssertionError(f"expected {key}={expected!r}, observed {observed[key]!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict) or set(raw) - {"mode", "degree", "expected"}:
        raise ValueError("input may contain only mode, degree, and expected")
    if raw.get("mode") != "centered_telescope":
        raise ValueError("mode must be centered_telescope")
    degree = raw.get("degree")
    if type(degree) is not int or not 14 <= degree <= 512:
        raise ValueError("degree must be an integer in 14..512")
    weights = centered_weights(degree)
    rows = logarithmic_rows(weights)
    approximant = sum((weight * interpolant(degree, index, grid_start(index, weight))
                       for index, weight in weights.items()), Q())
    lower, upper = positive_remainder_bounds(degree, weights)
    powers = denominator_powers(approximant.denominator, degree)
    result = {
        "status": "centered_telescope_remainder_certified",
        "claim_scope": (
            "Exact finite R74 centered construction.  The displayed strict bounds certify "
            "0 < gamma-A by the signed-cell interpolation identity.  They neither control "
            "the odd reduced denominator nor prove an infinite-family irrationality criterion."
        ),
        "degree_L": degree,
        "center": degree // 2,
        "anchor": anchor_root(degree // 2) ** 2,
        "weights": [{"n": index, "weight": str(weight), "grid_start": grid_start(index, weight)}
                    for index, weight in weights.items()],
        "weight_norm": str(sum(abs(weight) for weight in weights.values())),
        "endpoint_coefficient_B": "1",
        "prime_log_exponents": rows,
        "prime_log_cancellation": True,
        "approximant": text(approximant),
        "reduced_denominator": powers,
        "raw_remainder": {
            "object": "gamma-A",
            "strict_lower": text(lower),
            "strict_upper": text(upper),
            "meaning": "positive signed-cell remainder before clearing any reduced-denominator factor",
        },
        "asymptotic_scope": {
            "source_result": "For this prescribed family, 0 < gamma-A_L = O(2^{-L} log(L)/L).",
            "dyadic_subsequence": "For L=2^r-2, v_2(den(A_L))=L+1 and 2^(L+1)(gamma-A_L)=O(log(L)/L).",
            "open_arithmetic_gate": "The odd part of den(A_L) is reported exactly at this L and is not bounded here across a family.",
        },
    }
    require_expected(raw.get("expected"), result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="centered-telescope JSON certificate")
    args = parser.parse_args()
    print(json.dumps(certificate(json.loads(args.input.read_text(encoding="utf-8"))), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError, ValueError) as error:
        print(f"certificate rejected: {error}", file=__import__("sys").stderr)
        raise SystemExit(2)
