#!/usr/bin/env python3
"""Certify the large-prime local image of two consecutive Sondow Padé logs.

This is an algebraic coefficient certificate.  It reports a forced factor in
the *common denominator of the Padé weights*, never in the reduced
denominator of a resulting rational approximation to Euler's constant.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb, factorial, lcm, prod
from pathlib import Path
import sys


MODE = "sondow_local_sylvester_image"
MAX_N = 80


def primes_through(limit: int) -> list[int]:
    """Return the primes through a small, input-guarded limit."""
    found: list[int] = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in found if prime * prime <= candidate):
            found.append(candidate)
    return found


def harmonic(index: int) -> Fraction:
    return sum((Fraction(1, value) for value in range(1, index + 1)), Fraction())


def log_polynomial(degree: int) -> list[Fraction]:
    """Return L_degree in the normalization used by the adjacent Padé identity."""
    prefix = Fraction()
    coefficients: list[Fraction] = []
    for index in range(degree):
        prefix += 2 * comb(degree, index) ** 2 * (harmonic(degree - index) - harmonic(index))
        coefficients.append(prefix)
    return coefficients


def sylvester_matrix(n: int) -> list[list[Fraction]]:
    """Coefficient matrix for H=L_n V+L_(n+1) W with degree-bounded V,W."""
    order = 2 * n - 1
    columns: list[list[Fraction]] = []
    for degree, shifts in ((n, n), (n + 1, n - 1)):
        polynomial = log_polynomial(degree)
        for shift in range(shifts):
            columns.append([Fraction()] * shift + polynomial + [Fraction()] * (order - shift - len(polynomial)))
    return [list(row) for row in zip(*columns)]


def solve_square(matrix: list[list[Fraction]], right: list[Fraction]) -> list[Fraction]:
    """Exact Gauss--Jordan solve, used only for the optional small-n lift."""
    order = len(matrix)
    augmented = [row[:] + [right[index]] for index, row in enumerate(matrix)]
    for column in range(order):
        pivot = next((row for row in range(column, order) if augmented[row][column]), None)
        if pivot is None:
            raise ArithmeticError("the consecutive Padé Sylvester matrix is singular")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        augmented[column] = [value / divisor for value in augmented[column]]
        for row in range(order):
            if row == column or not augmented[row][column]:
                continue
            multiple = augmented[row][column]
            augmented[row] = [value - multiple * pivot_value for value, pivot_value in zip(augmented[row], augmented[column])]
    return [row[-1] for row in augmented]


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Compute the determinant by exact rational elimination."""
    work = [row[:] for row in matrix]
    answer = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction()
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]
        answer *= pivot_value
        for row in range(column + 1, len(work)):
            if not work[row][column]:
                continue
            multiple = work[row][column] / pivot_value
            for offset in range(column + 1, len(work)):
                work[row][offset] -= multiple * work[column][offset]
    return answer


def resultant_formula(n: int) -> Fraction:
    return (
        2
        * (-1) ** (n * (n - 1) // 2)
        * Fraction(factorial(n), (n + 1) ** (n - 1))
        * prod(comb(2 * index, index) ** 2 for index in range(2, n + 1))
    )


def valuation(value: int, prime: int) -> int:
    order = 0
    while value and value % prime == 0:
        value //= prime
        order += 1
    return order


def taylor_coefficients_at_one(coefficients: list[int], count: int) -> list[int]:
    return [sum(value * comb(index, power) for index, value in enumerate(coefficients)) for power in range(count)]


def parse(raw: object) -> tuple[int, list[int], bool, dict[str, object]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required = {"mode", "n", "H"}
    allowed = required | {"exact_lift", "expected"}
    if not required <= raw.keys() <= allowed or raw.get("mode") != MODE:
        raise ValueError(f"input requires mode={MODE}, n, and H")
    n, coefficients = raw["n"], raw["H"]
    if type(n) is not int or not 1 <= n <= MAX_N:
        raise ValueError(f"n must be an integer in [1,{MAX_N}]")
    if not isinstance(coefficients, list) or not coefficients or any(type(value) is not int for value in coefficients):
        raise ValueError("H must be a nonempty list of integer coefficients in increasing degree order")
    if len(coefficients) > 2 * n - 1:
        raise ValueError("H must have degree strictly below 2*n-1")
    exact_lift = raw.get("exact_lift", False)
    if type(exact_lift) is not bool:
        raise ValueError("exact_lift must be a boolean")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return n, coefficients + [0] * (2 * n - 1 - len(coefficients)), exact_lift, expected


def certificate(raw: object) -> dict[str, object]:
    n, coefficients, exact_lift, expected = parse(raw)
    band: list[dict[str, object]] = []
    forced_factor = 1
    for prime in primes_through(2 * n):
        if prime <= n + 1:
            continue
        power = 2 * n - prime + 1
        taylor = taylor_coefficients_at_one(coefficients, power)
        passes = all(value % prime == 0 for value in taylor)
        forced_exponent = 0 if passes else 1
        forced_factor *= prime**forced_exponent
        band.append(
            {
                "prime": prime,
                "t_minus_1_power": power,
                "taylor_coefficients_at_1_mod_prime": [value % prime for value in taylor],
                "p_integral_lift_exists": passes,
                "forced_weight_common_denominator_p_exponent": forced_exponent,
            }
        )
    result: dict[str, object] = {
        "status": "finite_local_sylvester_image_certified",
        "n": n,
        "H_coefficients_in_increasing_degree_order": coefficients,
        "H_at_1": sum(coefficients),
        "large_prime_band": band,
        "forced_large_prime_part_of_weight_common_denominator": forced_factor,
        "scope": (
            "For each prime n+1<p<=2n, this applies the local image theorem for the unique "
            "degree-bounded lift H=L_n V+L_(n+1)W.  A failed Taylor-divisibility test forces "
            "exactly one p in the common denominator of V,W; a passed test permits a p-integral lift."
        ),
        "not_a_reduced_gamma_denominator_certificate": True,
        "irrationality_claim": False,
    }
    if exact_lift:
        matrix = sylvester_matrix(n)
        right = [Fraction(value) for value in coefficients]
        solution = solve_square(matrix, right)
        if any(sum(matrix[row][column] * solution[column] for column in range(len(solution))) != right[row] for row in range(len(right))):
            raise ArithmeticError("exact Sylvester lift did not reproduce H")
        common_denominator = lcm(*(value.denominator for value in solution))
        det = determinant(matrix)
        formula = resultant_formula(n)
        if abs(det) != abs(formula):
            raise ArithmeticError("the exact Sylvester determinant disagrees with the resultant formula")
        for local in band:
            prime = int(local["prime"])
            if valuation(common_denominator, prime) != local["forced_weight_common_denominator_p_exponent"]:
                raise ArithmeticError("exact lift disagrees with the local large-prime denominator exponent")
        result["exact_lift"] = {
            "performed": True,
            "weight_common_denominator": common_denominator,
            "weight_common_denominator_large_prime_part": prod(
                int(local["prime"]) ** valuation(common_denominator, int(local["prime"])) for local in band
            ),
            "sylvester_resultant": str(formula),
            "determinant_matches_resultant_formula": True,
        }
    else:
        result["exact_lift"] = {"performed": False}
    for key, value in expected.items():
        if key not in result or result[key] != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(certificate(raw), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
