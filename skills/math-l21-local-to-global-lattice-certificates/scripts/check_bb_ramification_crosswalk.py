#!/usr/bin/env python3
"""Check elementary ramification arithmetic in Bhargava--Burungale v2 §3."""

import argparse
from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import sys


def add(left, right):
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, Fraction(0)) + coefficient
        if result[exponent] == 0:
            del result[exponent]
    return result


def scale(poly, scalar):
    return {power: scalar * coefficient for power, coefficient in poly.items() if scalar * coefficient}


def multiply(left, right):
    result = {}
    for first_power, first_coefficient in left.items():
        for second_power, second_coefficient in right.items():
            power = first_power + second_power
            result[power] = result.get(power, Fraction(0)) + first_coefficient * second_coefficient
    return {power: coefficient for power, coefficient in result.items() if coefficient}


def power(poly, exponent):
    result = {0: Fraction(1)}
    for _ in range(exponent):
        result = multiply(result, poly)
    return result


def evaluate(poly, value):
    return sum((coefficient * value ** exponent for exponent, coefficient in poly.items()), Fraction(0))


def prime_support(integer):
    result, divisor = [], 2
    while divisor * divisor <= integer:
        if integer % divisor == 0:
            result.append(divisor)
            while integer % divisor == 0:
                integer //= divisor
        divisor += 1 if divisor == 2 else 2
    return result + ([integer] if integer > 1 else [])


def check(data):
    expected_keys = {"branch_y", "extra_branch_y", "extra_branch_t", "extra_branch_t_minus_one_prime_support", "orbifold_local_degrees", "candidate_exceptional_primes"}
    if not isinstance(data, dict) or set(data) != expected_keys:
        raise ValueError(f"input must contain exactly {sorted(expected_keys)}")
    branch_y = data["branch_y"]
    if branch_y != [-2, -1, 0, 1, 2, 3]:
        raise ValueError("branch_y must be [-2,-1,0,1,2,3]")
    if data["extra_branch_y"] != 3:
        raise ValueError("the non-orbifold branch witness must be Y=3")
    if data["extra_branch_t_minus_one_prime_support"] != [5, 19]:
        raise ValueError("the t(3)-1 specialization support must be [5,19]")
    degrees = {"0": 4, "1": 2, "infinity": 6}
    if data["orbifold_local_degrees"] != degrees:
        raise ValueError("local degrees must be 4,2,6 over t=0,1,infinity")
    if data["candidate_exceptional_primes"] != [2, 3, 5]:
        raise ValueError("candidate exceptional primes must be [2,3,5]")

    y_squared = {2: Fraction(1)}
    denominator = scale(power(add(y_squared, {0: Fraction(-1)}), 3), Fraction(4))
    numerator = scale(y_squared, Fraction(27))
    one_minus_numerator = multiply(add(y_squared, {0: Fraction(-4)}), power(add(scale(y_squared, Fraction(2)), {0: Fraction(1)}), 2))
    if add(denominator, scale(numerator, Fraction(-1))) != one_minus_numerator:
        raise ArithmeticError("the displayed identity for 1-t failed")
    t_at_three = evaluate(numerator, Fraction(3)) / evaluate(denominator, Fraction(3))
    if str(t_at_three) != data["extra_branch_t"] or t_at_three in (0, 1):
        raise ArithmeticError("Y=3 did not give the stated non-orbifold branch value")
    t_minus_one_support = prime_support(abs((t_at_three - 1).numerator))
    if t_minus_one_support != [5, 19]:
        raise ArithmeticError("the t(3)-1 specialization support failed")
    differences = 1
    for index, first in enumerate(branch_y):
        for second in branch_y[index + 1:]:
            differences *= abs(second - first)
    support = prime_support(differences)
    if support != [2, 3, 5] or lcm(*degrees.values()) != 12:
        raise ArithmeticError("branch collision support or orbifold lcm failed")
    return {"status": "verified-bb-split-sextic-ramification-arithmetic", "identity": "4(Y^2-1)^3-27Y^2=(Y^2-4)(2Y^2+1)^2", "C_branch_y": branch_y, "infinity_hyperelliptic_sheets": 2, "infinity_hyperelliptic_ramification": 1, "orbifold_local_degrees": degrees, "orbifold_lcm": 12, "extra_branch": {"Y": 3, "t": str(t_at_three), "t_minus_one_prime_support": t_minus_one_support, "is_orbifold_value": False}, "branch_parameter_collision_prime_support": support, "scope": "Elementary chart arithmetic only; [2,3,5] are possible chart/tameness primes and [5,19] is a separate specialization collision set, not an asserted exact S0."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text())), sort_keys=True))
    except (OSError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
