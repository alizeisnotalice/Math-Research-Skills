#!/usr/bin/env python3
"""Check finite Monsky 2-descent data for a supplied congruent-number curve.

This is an exact F_2 calculation distilled from Bhargava--Burungale,
Lemma 2.4 (equation (2.2)).  It verifies only finite local descent data and,
when supplied, an exact rational point and its squareclass.  It deliberately
does not turn a kernel vector into a rational point or infer existence, rank,
Selmer rank, or a genus-point criterion.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


PRIME_LIMIT = 10**12


def parse_integer(value: object, name: str) -> int:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an integer, not a Boolean")
    try:
        answer = int(str(value))
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be a base-10 integer") from exc
    if str(answer) != str(value):
        raise ValueError(f"{name} must be a canonical base-10 integer")
    return answer


def parse_fraction(value: object, name: str) -> Fraction:
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError(f"{name} must be an integer or a numerator/denominator string")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not a rational number") from exc


def is_prime(n: int) -> bool:
    """Deterministic trial division for intentionally bounded supplied primes."""
    if not 1 < n <= PRIME_LIMIT:
        raise ValueError(f"supplied prime {n} is outside 2..{PRIME_LIMIT}")
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def symbol_bit(a: int, p: int) -> int:
    """Return [a/p] in F_2: 0 for a square and 1 for a nonsquare."""
    residue = a % p
    if residue == 0:
        raise ValueError(f"Legendre symbol denominator {p} divides {a}")
    return 0 if pow(residue, (p - 1) // 2, p) == 1 else 1


def rref_f2(matrix: list[list[int]]) -> tuple[list[list[int]], list[int]]:
    reduced = [row[:] for row in matrix]
    if not reduced:
        return reduced, []
    columns = len(reduced[0])
    pivots: list[int] = []
    pivot_row = 0
    for column in range(columns):
        selected = next(
            (row for row in range(pivot_row, len(reduced)) if reduced[row][column]),
            None,
        )
        if selected is None:
            continue
        reduced[pivot_row], reduced[selected] = reduced[selected], reduced[pivot_row]
        for row in range(len(reduced)):
            if row != pivot_row and reduced[row][column]:
                reduced[row] = [left ^ right for left, right in zip(reduced[row], reduced[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(reduced):
            break
    return reduced, pivots


def nullspace_basis_f2(matrix: list[list[int]]) -> tuple[int, list[list[int]]]:
    reduced, pivots = rref_f2(matrix)
    column_count = len(matrix[0]) if matrix else 0
    free_columns = [column for column in range(column_count) if column not in pivots]
    basis: list[list[int]] = []
    for free in free_columns:
        vector = [0] * column_count
        vector[free] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = reduced[row][free]
        basis.append(vector)
    return len(pivots), basis


def vector_from_json(value: object, name: str, length: int) -> list[int]:
    if not isinstance(value, list) or len(value) != length:
        raise ValueError(f"{name} must be a length-{length} list of bits")
    if any(entry not in (0, 1) or isinstance(entry, bool) for entry in value):
        raise ValueError(f"{name} must contain only integer bits 0 and 1")
    return list(value)


def is_rational_square(value: Fraction) -> bool:
    if value <= 0:
        return False
    return math.isqrt(value.numerator) ** 2 == value.numerator and math.isqrt(value.denominator) ** 2 == value.denominator


def parse_input(raw: object) -> tuple[int, list[int], dict[str, Any]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    if "D" not in raw or "primes" not in raw:
        raise ValueError("input must contain D and primes")
    D = parse_integer(raw["D"], "D")
    if D <= 0 or D % 8 != 5:
        raise ValueError("D must be positive and congruent to 5 modulo 8")
    supplied = raw["primes"]
    if not isinstance(supplied, list) or not supplied:
        raise ValueError("primes must be a nonempty increasing list")
    primes = [parse_integer(value, "primes entry") for value in supplied]
    if primes != sorted(primes) or len(primes) != len(set(primes)):
        raise ValueError("primes must be strictly increasing and distinct")
    if any(prime == 2 or not is_prime(prime) for prime in primes):
        raise ValueError("primes must be distinct odd primes")
    product = math.prod(primes)
    if product != D:
        raise ValueError("D must equal the product of the supplied distinct primes")
    return D, primes, raw


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input; see the Monsky examples directory")
    args = parser.parse_args()
    try:
        D, primes, raw = parse_input(json.loads(args.input.read_text(encoding="utf-8")))
        order = len(primes)
        # The source specifies off-diagonal A_{pq}=[q/p] and A*1=0.
        # Thus the diagonal is the F_2 row sum of the off-diagonal symbols;
        # it is not generally zero.
        matrix_A = []
        for row in range(order):
            symbols = [0 if row == column else symbol_bit(primes[column], primes[row]) for column in range(order)]
            symbols[row] = sum(symbols) % 2
            matrix_A.append(symbols)
        y = [symbol_bit(-1, prime) for prime in primes]
        z = [symbol_bit(2, prime) for prime in primes]
        # Variables are ordered (a_1,...,a_t,b_1,...,b_t).  These are exactly
        # Aa + D_y b = 0 and D_z a + (A + D_y)b = 0 over F_2.
        equation_matrix = [
            matrix_A[row] + [y[row] if row == column else 0 for column in range(order)]
            for row in range(order)
        ] + [
            [z[row] if row == column else 0 for column in range(order)]
            + [matrix_A[row][column] ^ (y[row] if row == column else 0) for column in range(order)]
            for row in range(order)
        ]
        rank, basis = nullspace_basis_f2(equation_matrix)
        claimed_pair = raw.get("claimed_pair")
        pair_result: dict[str, Any] | None = None
        squareclass: int | None = None
        if claimed_pair is not None:
            if not isinstance(claimed_pair, dict) or set(claimed_pair) != {"a", "b"}:
                raise ValueError("claimed_pair must contain exactly a and b")
            a = vector_from_json(claimed_pair["a"], "claimed_pair.a", order)
            b = vector_from_json(claimed_pair["b"], "claimed_pair.b", order)
            vector = a + b
            residual = [sum(entry * coordinate for entry, coordinate in zip(row, vector)) % 2 for row in equation_matrix]
            squareclass = math.prod(prime for prime, bit in zip(primes, a) if bit)
            pair_result = {
                "a": a,
                "b": b,
                "d_of_a": squareclass,
                "is_nonzero": any(vector),
                "residual": residual,
                "satisfies_monsky_system": not any(residual),
            }
        expected = raw.get("expected_squareclass")
        expected_result: bool | None = None
        if expected is not None:
            expected_value = parse_integer(expected, "expected_squareclass")
            if squareclass is None:
                raise ValueError("expected_squareclass requires claimed_pair")
            expected_result = squareclass == expected_value
        point_result: dict[str, Any] | None = None
        point = raw.get("point")
        if point is not None:
            if squareclass is None:
                raise ValueError("point comparison requires claimed_pair")
            if not isinstance(point, dict) or set(point) != {"x", "y"}:
                raise ValueError("point must contain exactly x and y")
            x = parse_fraction(point["x"], "point.x")
            y_point = parse_fraction(point["y"], "point.y")
            curve_residual = y_point * y_point - x * x * x + D * D * x
            ratio = x / squareclass if squareclass else Fraction(0)
            point_result = {
                "curve_residual": str(curve_residual),
                "has_nonzero_y": y_point != 0,
                "is_on_E_D": curve_residual == 0,
                "squareclass_ratio_x_over_d_of_a": str(ratio),
                "x_has_claimed_squareclass": is_rational_square(ratio),
            }
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True))
        return 2

    claim_checks = [
        pair_result is None or (pair_result["is_nonzero"] and pair_result["satisfies_monsky_system"]),
        expected_result is not False,
        point_result is None or (point_result["is_on_E_D"] and point_result["has_nonzero_y"] and point_result["x_has_claimed_squareclass"]),
    ]
    output = {
        "A_row_p_column_q": matrix_A,
        "D": D,
        "D_y_diagonal": y,
        "D_z_diagonal": z,
        "claimed_pair": pair_result,
        "expected_squareclass_matches": expected_result,
        "kernel_basis_variables_a_then_b": basis,
        "kernel_dimension": len(basis),
        "matrix_rank_over_F2": rank,
        "point_check": point_result,
        "primes": primes,
        "scope": "exact finite Monsky-system and optional supplied-point checks only; no proof that a kernel vector is represented by a rational point, and no existence, rank, Selmer-rank, or genus-point inference",
        "status": "finite-data-certified" if all(claim_checks) else "rejected",
        "system_matrix_variables_a_then_b": equation_matrix,
    }
    print(json.dumps(output, sort_keys=True))
    return 0 if output["status"] == "finite-data-certified" else 1


if __name__ == "__main__":
    sys.exit(main())
