#!/usr/bin/env python3
"""Compute exact determinants of sparse Wolfs--Van Assche Möbius mixtures.

The program is a finite audit.  It computes the published x=1 finite sums
for both supplied heights, reduces their Möbius mixtures, and compares the
actual determinant at primes dividing M with the R114 eventual local formula.
The comparison at one pair never supplies the unspecified eventual threshold.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import cache
import json
from math import factorial, lcm, prod
from pathlib import Path
import sys


MAX_EXACT_DEGREE = 512


def valuation(value: int, prime: int) -> int:
    if value == 0:
        raise ValueError("zero has no finite valuation")
    value = abs(value)
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def factors(value: int) -> list[int]:
    answer: list[int] = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            answer.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        answer.append(value)
    return answer


def mobius_terms(primes: list[int]) -> list[tuple[int, int]]:
    terms = [(1, (-1) ** len(primes))]
    for prime in primes:
        terms += [(divisor * prime, -sign) for divisor, sign in terms]
    return terms


@cache
def harmonic_scaled(common: int, limit: int) -> tuple[int, ...]:
    sums = [0]
    for index in range(1, limit + 1):
        sums.append(sums[-1] + common // index)
    return tuple(sums)


@cache
def wolfs_ratio(index: int) -> Fraction:
    """Return F_{n;1}(1)/F_{n;2}(1) by the published finite sum."""
    if index < 1:
        raise ValueError("Laguerre degree must be positive")
    common = lcm(*range(1, 2 * index + 1))
    harmonics = harmonic_scaled(common, 2 * index)
    weight = factorial(index)
    numerator = denominator = 0
    for degree in range(index + 1):
        denominator += weight
        numerator += weight * (
            4 * harmonics[degree]
            - 2 * harmonics[index - degree]
            - harmonics[index + degree]
        )
        if degree < index:
            weight, remainder = divmod(
                weight * (index - degree) ** 2 * (index + degree + 1),
                (degree + 1) ** 4,
            )
            if remainder:
                raise ArithmeticError("published weight recurrence lost integrality")
    return Fraction(numerator, common * denominator)


def mixture(primes: list[int], index: int) -> Fraction:
    phi = prod(prime - 1 for prime in primes)
    return sum(
        (sign * divisor * wolfs_ratio(divisor * index) for divisor, sign in mobius_terms(primes)),
        Fraction(),
    ) / phi


def coefficient_valuation(prime: int) -> int:
    return {2: -5, 3: -1, 7: -1}.get(prime, -2)


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse(raw: object) -> tuple[int, int, int, dict[str, object]]:
    allowed = {"M", "h", "k", "expected"}
    if not isinstance(raw, dict) or not {"M", "h", "k"} <= raw.keys() <= allowed:
        raise ValueError("input fields are M, h, k, and optional expected")
    base, lower, upper = raw["M"], raw["h"], raw["k"]
    for name, value in (("M", base), ("h", lower), ("k", upper)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name} must be an integer")
    if base < 2:
        raise ValueError("M must be at least two")
    if lower < 1 or upper <= lower:
        raise ValueError("heights must satisfy 1 <= h < k")
    if base > MAX_EXACT_DEGREE or upper >= MAX_EXACT_DEGREE.bit_length():
        raise ValueError(f"undetermined: largest degree exceeds exact audit budget {MAX_EXACT_DEGREE}")
    primes = factors(base)
    if any(base % (prime * prime) == 0 for prime in primes):
        raise ValueError("M must be squarefree")
    maximum = base ** (upper + 1)
    if maximum > MAX_EXACT_DEGREE:
        raise ValueError(
            f"undetermined: largest finite Laguerre degree {maximum} exceeds exact audit budget {MAX_EXACT_DEGREE}"
        )
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return base, lower, upper, expected


def certificate(raw: object) -> dict[str, object]:
    base, lower, upper, expected = parse(raw)
    primes = factors(base)
    lower_index, upper_index = base**lower, base**upper
    lower_value, upper_value = mixture(primes, lower_index), mixture(primes, upper_index)
    determinant = lower_value.numerator * upper_value.denominator - upper_value.numerator * lower_value.denominator
    if determinant == 0:
        raise ArithmeticError("exact finite mixtures coincide, so no determinant valuation is available")
    scale_factor = prod(prime * prime + prime + 1 for prime in primes)
    local = []
    formula_match = True
    for prime in primes:
        predicted = 2 * lower + coefficient_valuation(prime) + valuation(scale_factor, prime)
        actual = valuation(determinant, prime)
        denominator_units = lower_value.denominator % prime != 0 and upper_value.denominator % prime != 0
        matches = predicted >= 0 and denominator_units and actual == predicted
        formula_match = formula_match and matches
        local.append(
            {
                "p": prime,
                "C_p_valuation": coefficient_valuation(prime),
                "S_M_valuation": valuation(scale_factor, prime),
                "predicted_determinant_valuation": predicted,
                "actual_determinant_valuation": actual,
                "both_reduced_denominators_are_p_units": denominator_units,
                "finite_formula_match": matches,
            }
        )
    status = "accepted-formula-match" if formula_match else "accepted-pre-asymptotic"
    result: dict[str, object] = {
        "status": status,
        "M": base,
        "h": lower,
        "k": upper,
        "n_h": lower_index,
        "n_k": upper_index,
        "primes": primes,
        "S_M": scale_factor,
        "X_M_M_to_h": display(lower_value),
        "X_M_M_to_k": display(upper_value),
        "determinant_absolute_bits": abs(determinant).bit_length(),
        "local_certificates": local,
        "finite_formula_match": formula_match,
        "scope": (
            "Exact finite determinant audit for two supplied sparse powers. A formula match records this pair only. "
            "The R114 theorem supplies an eventual threshold not computed here. This checker neither bounds one "
            "reduced denominator nor proves a small linear form or irrationality."
        ),
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, object]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certificate(json.loads((examples / "wolfs-power-determinant-m2-h3-k4.json").read_text(encoding="utf-8")))
    early = certificate(json.loads((examples / "wolfs-power-determinant-m3-h2-k3.json").read_text(encoding="utf-8")))
    rejected = 0
    try:
        certificate(json.loads((examples / "wolfs-power-determinant-rejected-nonsquarefree.json").read_text(encoding="utf-8")))
    except ValueError:
        rejected += 1
    return {
        "status": "self-test",
        "accepted_status": accepted["status"],
        "pre_asymptotic_status": early["status"],
        "rejected_inputs": rejected,
        "all_checks_passed": (
            accepted["status"] == "accepted-formula-match"
            and early["status"] == "accepted-pre-asymptotic"
            and rejected == 1
        ),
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
