#!/usr/bin/env python3
"""Check the finite factor ledger in a supplied low-Selmer BSD formula."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path


def prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor <= isqrt(value):
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def valuation(value: int, prime_value: int) -> int:
    result = 0
    while value % prime_value == 0:
        value //= prime_value
        result += 1
    return result


def parse_fraction(value: object, label: str) -> Fraction:
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError(f"{label} must be an integer or exact rational string")
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"invalid {label}: {error}") from error
    if result <= 0:
        raise ValueError(f"{label} must be positive")
    return result


def positive_integer(value: object, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise ValueError(f"{label} must be a positive integer")
    return value


def check(payload: object) -> dict[str, object]:
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON value must be an object")
    mode = payload.get("source_mode")
    if mode not in {"low-selmer-exact", "two-primary"}:
        raise ValueError("source_mode must be low-selmer-exact or two-primary")
    source_prime = positive_integer(payload.get("selmer_prime"), "selmer_prime")
    if not prime(source_prime):
        raise ValueError("selmer_prime must be prime")
    selmer_corank = payload.get("selmer_corank")
    rank = payload.get("mordell_weil_rank")
    analytic_order = payload.get("analytic_order")
    if any(not isinstance(value, int) or isinstance(value, bool) for value in
           (selmer_corank, rank, analytic_order)):
        raise ValueError("Selmer corank, Mordell--Weil rank, and analytic order must be integers")
    if selmer_corank not in {0, 1}:
        raise ValueError("the low-Selmer checker only accepts corank 0 or 1")
    if (rank, analytic_order) != (selmer_corank, selmer_corank):
        raise ValueError("rank and analytic order must both equal the certified Selmer corank")
    regulator = parse_fraction(payload.get("regulator"), "regulator")
    if rank == 0 and regulator != 1:
        raise ValueError("rank-zero convention requires regulator 1")
    torsion = positive_integer(payload.get("torsion_order"), "torsion_order")
    tamagawa = payload.get("finite_tamagawa_factors")
    if not isinstance(tamagawa, list) or not tamagawa:
        raise ValueError("finite_tamagawa_factors must be a nonempty list")
    factors = [positive_integer(value, "finite Tamagawa factor") for value in tamagawa]
    leading = parse_fraction(payload.get("leading_coefficient_over_period_regulator"),
                             "leading_coefficient_over_period_regulator")
    sha_order = positive_integer(payload.get("sha_order"), "sha_order")
    tamagawa_product = _product(factors)
    quotient = leading * torsion * torsion / tamagawa_product
    if quotient.denominator != 1:
        raise ValueError("the supplied BSD quotient is not an integer")
    if quotient.numerator != sha_order:
        raise ValueError("the supplied finite factors disagree with sha_order")
    audits = payload.get("audit_primes", [2])
    if not isinstance(audits, list) or not audits:
        raise ValueError("audit_primes must be a nonempty list")
    audit_primes = [positive_integer(value, "audit prime") for value in audits]
    if len(set(audit_primes)) != len(audit_primes) or any(not prime(value) for value in audit_primes):
        raise ValueError("audit_primes must be distinct primes")
    numerator = leading.numerator * torsion * torsion
    denominator = leading.denominator * tamagawa_product
    report = []
    for audit_prime in sorted(audit_primes):
        left = valuation(numerator, audit_prime) - valuation(denominator, audit_prime)
        right = valuation(sha_order, audit_prime)
        report.append({"prime": audit_prime, "bsd_quotient_valuation": left,
                       "sha_order_valuation": right, "match": left == right})
    if mode == "two-primary" and not any(item["prime"] == 2 for item in report):
        raise ValueError("two-primary mode requires 2 in audit_primes")
    return {
        "source_mode": mode,
        "selmer_prime": source_prime,
        "selmer_corank": selmer_corank,
        "mordell_weil_rank": rank,
        "analytic_order": analytic_order,
        "rank_zero_regulator_convention": rank != 0 or regulator == 1,
        "regulator": str(regulator),
        "torsion_order": torsion,
        "finite_tamagawa_product": str(tamagawa_product),
        "leading_coefficient_over_period_regulator": str(leading),
        "bsd_quotient": str(quotient),
        "sha_order": sha_order,
        "valuation_checks": report,
        "scope": (
            "Checks arithmetic consistency of supplied finite BSD factors under a certified full "
            "p-power Selmer-corank hypothesis. It does not compute Selmer groups, L-values, "
            "periods, regulators, Tamagawa factors, or Sha."
        ),
    }


def _product(values: list[int]) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(check(payload), ensure_ascii=False, indent=2, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
