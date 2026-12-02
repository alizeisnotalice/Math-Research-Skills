#!/usr/bin/env python3
"""Audit an exact two-index primitive-HNF sum and its CF candidate."""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd, isqrt
import json
from pathlib import Path
import sys
from typing import Any


def integer(value: Any, name: str, *, positive: bool = False) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    if value < 0 or (positive and value == 0):
        raise ValueError(f"{name} must be positive" if positive else f"{name} must be nonnegative")
    return value


def rational(value: Any, name: str) -> Fraction:
    if not isinstance(value, str):
        raise ValueError(f"{name} must be an exact rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    return all(value % divisor for divisor in range(3, isqrt(value) + 1, 2))


def bezout(left: int, right: int) -> tuple[int, int, int]:
    old_r, r = left, right
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def hnf(value: Any, name: str) -> tuple[int, int, int]:
    if not isinstance(value, dict) or set(value) != {"G", "H", "S"}:
        raise ValueError(f"{name} must contain exactly G, H, and S")
    G = integer(value["G"], f"{name}.G", positive=True)
    H = integer(value["H"], f"{name}.H", positive=True)
    S = integer(value["S"], f"{name}.S")
    if S >= H:
        raise ValueError(f"{name}.S must satisfy 0 <= S < H")
    if gcd(gcd(G, H), S) != 1:
        raise ValueError(f"{name} must be primitive")
    return G, H, S


def last_convergent(value: Fraction, limit: int) -> tuple[int, int]:
    """Return (k, ell), the final regular convergent ell/k with k <= limit."""
    numerator, denominator = value.numerator, value.denominator
    old_ell, old_k, ell, k = 0, 1, 1, 0
    while denominator:
        quotient, remainder = divmod(numerator, denominator)
        next_ell, next_k = quotient * ell + old_ell, quotient * k + old_k
        if next_k > limit:
            break
        old_ell, old_k, ell, k = ell, k, next_ell, next_k
        numerator, denominator = denominator, remainder
    if not 1 <= k <= limit:
        raise ValueError("no admissible continued-fraction denominator")
    if abs(k * value - ell) > Fraction(1, limit + 1):
        raise ArithmeticError("continued-fraction approximation bound failed")
    return k, ell


def parse(raw: Any):
    allowed = {"first_HNF", "second_HNF", "reference", "budget", "candidate", "survivor_primes", "expected"}
    required = {"first_HNF", "second_HNF", "reference", "budget", "candidate"}
    if not isinstance(raw, dict) or not required <= raw.keys() <= allowed:
        raise ValueError("input fields are first_HNF, second_HNF, reference, budget, candidate, optional survivor_primes and expected")
    candidate = raw["candidate"]
    if not isinstance(candidate, dict) or set(candidate) != {"k", "ell"}:
        raise ValueError("candidate must contain exactly k and ell")
    k = integer(candidate["k"], "candidate.k", positive=True)
    ell = candidate["ell"]
    if isinstance(ell, bool) or not isinstance(ell, int):
        raise ValueError("candidate.ell must be an integer")
    survivor_primes = raw.get("survivor_primes", [])
    if not isinstance(survivor_primes, list) or any(isinstance(p, bool) or not isinstance(p, int) for p in survivor_primes):
        raise ValueError("survivor_primes must be a list of integer primes")
    if len(set(survivor_primes)) != len(survivor_primes) or any(not prime(p) for p in survivor_primes):
        raise ValueError("survivor_primes must be distinct primes")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return (hnf(raw["first_HNF"], "first_HNF"), hnf(raw["second_HNF"], "second_HNF"),
            rational(raw["reference"], "reference"), integer(raw["budget"], "budget", positive=True),
            k, ell, survivor_primes, expected)


def sum_hnf(first: tuple[int, int, int], second: tuple[int, int, int]):
    A, B, U = first
    D, E, V = second
    G, u, v = bezout(A, D)
    H = gcd(B, E, (D // G) * U - (A // G) * V)
    S = (u * U + v * V) % H
    return G, H, S, u, v


def triple_bezout(left: int, middle: int, right: int) -> tuple[int, int, int, int]:
    first_gcd, first_u, first_v = bezout(left, middle)
    total_gcd, x, z = bezout(first_gcd, right)
    return total_gcd, x * first_u, x * first_v, z


def certificate(raw: Any) -> dict[str, Any]:
    first, second, reference, budget, k, ell, survivors, expected = parse(raw)
    A, B, U = first
    D, E, V = second
    G, H, S, u, v = sum_hnf(first, second)
    relation = (D // G) * U - (A // G) * V
    checked_H, cB, cE, cR = triple_bezout(B, E, relation)
    if checked_H != H:
        raise ArithmeticError("sum HNF horizontal step disagrees with its Bezout certificate")
    expected_k, expected_ell = last_convergent((G * reference - S) / H, budget)
    if (k, ell) != (expected_k, expected_ell):
        raise ValueError("candidate is not the last regular convergent within budget")
    Q, P = G * k, S * k + H * ell
    horizontal_multiplier = ell - k * ((u * U + v * V - S) // H)
    witness = {
        "first_G_column": k * u + horizontal_multiplier * cR * (D // G),
        "first_H_column": horizontal_multiplier * cB,
        "second_G_column": k * v - horizontal_multiplier * cR * (A // G),
        "second_H_column": horizontal_multiplier * cE,
    }
    witness_Q = A * witness["first_G_column"] + D * witness["second_G_column"]
    witness_P = (U * witness["first_G_column"] + B * witness["first_H_column"]
                 + V * witness["second_G_column"] + E * witness["second_H_column"])
    if (witness_Q, witness_P) != (Q, P):
        raise ArithmeticError("candidate membership witness failed")
    common = gcd(Q, P)
    reduced_q, reduced_p = Q // common, P // common
    survivor_data = []
    for p in survivors:
        if G % p or P % p == 0 or reduced_q % p:
            raise ValueError(f"{p} is not a surviving vertical prime in the reduced denominator")
        survivor_data.append({"p": p, "divides_sum_vertical_G": True, "does_not_divide_P": True, "divides_reduced_q": True})
    residual = abs(Q * reference - P)
    result = {
        "status": "accepted-finite-two-index-lattice",
        "sum_HNF": {"G": str(G), "H": str(H), "S": str(S), "primitive": gcd(gcd(G, H), S) == 1},
        "continued_fraction": {"budget": str(budget), "k": str(k), "ell": str(ell), "is_last_regular_convergent_within_budget": True, "reference_residual_abs": str(residual), "reference_residual_cap": str(Fraction(H, budget + 1))},
        "candidate": {"Q": str(Q), "P": str(P), "membership_in_first_plus_second_lattice": True, "membership_witness": {name: str(value) for name, value in witness.items()}},
        "reduced_pair": {"q": str(reduced_q), "p": str(reduced_p), "coprime": gcd(reduced_q, reduced_p) == 1},
        "surviving_vertical_primes": survivor_data,
        "scope": "Exact finite audit conditional on two supplied primitive HNFs and an exact rational reference. It verifies their sum HNF, a continued-fraction candidate, actual lattice membership, and listed reduced-denominator survivors. It does not derive the input HNFs, bound gamma by the reference, prove an infinite survivor sequence, or prove irrationality.",
        "irrationality_claim": False,
    }
    for name, value in expected.items():
        if result.get(name) != value:
            raise ValueError(f"pinned field {name} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        result = certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ArithmeticError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
