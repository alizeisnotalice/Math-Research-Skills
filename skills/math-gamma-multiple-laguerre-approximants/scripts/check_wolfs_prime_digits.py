#!/usr/bin/env python3
"""Exact prime-digit audit for a reduced Wolfs--Van Assche denominator.

The program recomputes the finite type-I mixed Laguerre sums at x=1, then
checks the R97 base-p residue formula and its permitted valuation conclusion.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import cache
import json
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path
import sys


def display(value: Fraction | int) -> str:
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def valuation(value: int, prime: int) -> int:
    if value == 0:
        raise ValueError("zero has no finite valuation")
    exponent = 0
    value = abs(value)
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 1 if divisor == 2 else 2
    return True


@cache
def harmonic(index: int) -> Fraction:
    return sum((Fraction(1, term) for term in range(1, index + 1)), Fraction())


@cache
def mixed_pair(index: int) -> tuple[Fraction, int]:
    """Return V_n=n!F_1(1) and U_n=n!F_2(1), prior to reduction."""
    if index < 0:
        raise ValueError("n must be nonnegative")
    common = lcm(*range(1, 2 * index + 1)) if index else 1
    scaled_harmonics = [0]
    for term in range(1, 2 * index + 1):
        scaled_harmonics.append(scaled_harmonics[-1] + common // term)
    weight = factorial(index)
    denominator = numerator = 0
    for degree in range(index + 1):
        denominator += weight
        numerator += weight * (
            4 * scaled_harmonics[degree]
            - 2 * scaled_harmonics[index - degree]
            - scaled_harmonics[index + degree]
        )
        if degree < index:
            weight, remainder = divmod(
                weight * (index - degree) ** 2 * (index + degree + 1),
                (degree + 1) ** 4,
            )
            if remainder:
                raise ArithmeticError("mixed-Laguerre weight recurrence lost integrality")
    return Fraction(numerator, common), denominator


def base_digits(value: int, prime: int) -> list[int]:
    result = []
    while value:
        value, digit = divmod(value, prime)
        result.append(digit)
    return result or [0]


def residue(value: Fraction, prime: int) -> int:
    value = Fraction(value)
    if value.denominator % prime == 0:
        raise ArithmeticError("claimed p-integral expression has a p-divisible denominator")
    return value.numerator * pow(value.denominator, -1, prime) % prime


def parse(raw: object) -> tuple[int, int, dict[str, object]]:
    if not isinstance(raw, dict) or not {"n", "p"} <= raw.keys() <= {"n", "p", "expected"}:
        raise ValueError("input fields are n, p, and optional expected")
    n, prime = raw["n"], raw["p"]
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError("n must be an integer at least two")
    if isinstance(prime, bool) or not isinstance(prime, int) or not is_prime(prime):
        raise ValueError("p must be prime")
    if n < prime:
        raise ValueError("n must be at least p")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return n, prime, expected


def certificate(raw: object) -> dict[str, object]:
    n, prime, expected = parse(raw)
    digits = base_digits(n, prime)
    height = len(digits) - 1
    top, bottom = digits[-1], digits[0]
    v, u = mixed_pair(n)
    v_bottom, u_bottom = mixed_pair(bottom)
    multiplier = u_bottom * prod(comb(2 * digit, digit) for digit in digits[1:-1]) % prime
    central = comb(2 * top, top)
    top_product = central * (4 * harmonic(top) - harmonic(2 * top))
    predicted_u = multiplier * (central % prime) % prime
    predicted_scaled_v = multiplier * residue(top_product, prime) % prime
    actual_u = u % prime
    actual_scaled_v = residue(prime**height * v, prime)
    if (actual_u, actual_scaled_v) != (predicted_u, predicted_scaled_v):
        raise ArithmeticError("base-p residue identities failed")
    reduced_denominator_exponent = valuation((v / u).denominator, prime)
    top_carry = 2 * top >= prime
    if predicted_scaled_v:
        predicted_valuation = height + valuation(u, prime)
        if reduced_denominator_exponent != predicted_valuation:
            raise ArithmeticError("reduced-denominator valuation conclusion failed")
        classification = "exact_valuation" if predicted_u else "top_carry_lower_bound"
        if top_carry and reduced_denominator_exponent < height + 1:
            raise ArithmeticError("top-carry lower bound failed")
    else:
        predicted_valuation = None
        classification = "degenerate_no_valuation_claim"
    result: dict[str, object] = {
        "status": "accepted",
        "scope": (
            "Exact finite base-p residue check for the type-I Wolfs--Van Assche x=1 pair. "
            "The valuation conclusion is emitted only when the scaled numerator residue is nonzero."
        ),
        "n": n,
        "p": prime,
        "base_p_digits_least_to_most": digits,
        "h": height,
        "X_mod_p": multiplier,
        "A_mod_p": central % prime,
        "B_mod_p": residue(top_product, prime),
        "U_mod_p": actual_u,
        "p_to_h_V_mod_p": actual_scaled_v,
        "top_carry": top_carry,
        "classification": classification,
        "reduced_denominator_valuation": reduced_denominator_exponent,
        "theorem_valuation": predicted_valuation,
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, object]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    names = (
        "wolfs-prime-digits-exact.json",
        "wolfs-prime-digits-carry.json",
        "wolfs-prime-digits-degenerate.json",
    )
    cases = [certificate(json.loads((examples / name).read_text(encoding="utf-8"))) for name in names]
    rejected = 0
    for name in ("wolfs-prime-digits-rejected-composite.json", "wolfs-prime-digits-rejected-small.json"):
        try:
            certificate(json.loads((examples / name).read_text(encoding="utf-8")))
        except ValueError:
            rejected += 1
    return {
        "status": "self-test",
        "classifications": [case["classification"] for case in cases],
        "rejected_inputs": rejected,
        "all_checks_passed": rejected == 2 and [case["classification"] for case in cases] == [
            "exact_valuation", "top_carry_lower_bound", "degenerate_no_valuation_claim"
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        result = self_test() if arguments.self_test else certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0 if not arguments.self_test or result["all_checks_passed"] else 1
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
