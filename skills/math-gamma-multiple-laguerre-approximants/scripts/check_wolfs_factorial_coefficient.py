#!/usr/bin/env python3
"""Verify a rational factorial truncation and a p-adic factorial coefficient."""

import argparse
from fractions import Fraction
import json
from math import prod
from pathlib import Path
import sys

from check_wolfs_prime_digits import is_prime, valuation


def legendre_cutoff_lower(prime, exponent):
    return (prime**exponent - 1) // (prime - 1) - 3 * exponent


def check(data):
    fields = {"prime", "digits", "truncation", "summand_budget"}
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("supply prime, digits, truncation and summand_budget")
    if any(type(data[key]) is not int for key in fields):
        raise ValueError("input fields must be integers")
    p = data["prime"]
    digits = data["digits"]
    m = data["truncation"]
    budget = data["summand_budget"]
    if not 2 <= p <= budget or not is_prime(p):
        raise ValueError("prime must be prime and fit within the summand budget")
    if digits < 3 or not 9 <= m <= budget:
        raise ValueError("require at least three digits and 9 <= truncation <= summand_budget")

    s = 2
    while legendre_cutoff_lower(p, s) + 3 < digits:
        if p**s > budget:
            raise ValueError("tail cutoff exceeds the summand budget")
        s += 1
    cutoff = p**s
    if cutoff - 1 > budget:
        raise ValueError("tail cutoff exceeds the summand budget")

    modulus = p**digits
    unit = 1
    factorial_order = 0
    residue = 0
    for j in range(1, cutoff):
        order = valuation(j, p)
        unit_j = j // p**order
        scaled_order = 3 + factorial_order - 2 * order
        if scaled_order < 0:
            raise ArithmeticError("scaled factorial term still has a pole")
        if scaled_order < digits:
            term = p**scaled_order * unit * pow(unit_j, -2, modulus)
            residue = (residue + (term if j % 2 else -term)) % modulus
        unit = unit * unit_j % modulus
        factorial_order += order

    xi_order = valuation(residue, p) - 3
    if xi_order != {2: -3, 3: -1}.get(p, -2):
        raise ArithmeticError("residue did not certify the expected factorial-series valuation")
    if p >= 5 and (residue // p) % p != p - 1:
        raise ArithmeticError("leading unit disagrees with the p^2 residue")

    factorial_previous = 1
    partial = Fraction()
    for j in range(1, m + 1):
        partial += Fraction(factorial_previous if j % 2 else -factorial_previous, j*j)
        factorial_previous *= j
    expected_denominator = 24 * prod(q*q for q in range(5, m + 1) if is_prime(q))
    if partial.denominator != expected_denominator:
        raise ArithmeticError("the exact reduced denominator disagrees with the factorial formula")

    return {
        "status": "certified-factorial-coefficient",
        "prime": p,
        "digits": digits,
        "tail_starts": cutoff,
        "scaled_tail_order_lower": legendre_cutoff_lower(p, s) + 3,
        "p_cubed_xi_residue": residue,
        "xi_valuation": xi_order,
        "quadratic_coefficient_valuation": xi_order + valuation(7, p) - valuation(4, p),
        "truncation": m,
        "truncation_reduced_denominator": str(partial.denominator),
        "scope": "The modular result uses the explicit factorial tail bound. The application of this coefficient to Laguerre errors retains the limit and endpoint hypotheses in the source.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, sort_keys=True))
    except (OSError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
