#!/usr/bin/env python3
"""Exact finite certificate for the affine-action calculation in Section 6.4."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys


def is_prime(value: int) -> bool:
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def parse_fraction(value: object) -> Fraction:
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise ValueError("each G entry must be an integer or a rational string")


def zero_matrix(size: int) -> list[list[Fraction]]:
    return [[Fraction() for _ in range(size)] for _ in range(size)]


def multiply(left: list[list[Fraction]], right: list[list[Fraction]]) -> list[list[Fraction]]:
    size = len(left)
    result = zero_matrix(size)
    for row in range(size):
        for middle in range(size):
            if left[row][middle]:
                for column in range(size):
                    result[row][column] += left[row][middle] * right[middle][column]
    return result


def transpose(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    return [list(row) for row in zip(*matrix)]


def affine_matrix(q: int, slope: int, intercept: int) -> list[list[Fraction]]:
    result = zero_matrix(q)
    for output in range(q):
        result[output][(slope * output + intercept) % q] = Fraction(1)
    return result


def matrix_equal(left: list[list[Fraction]], right: list[list[Fraction]]) -> bool:
    return all(left[row][column] == right[row][column] for row in range(len(left)) for column in range(len(left)))


def certificate(payload: dict[str, object]) -> dict[str, object]:
    q = payload.get("q")
    if not isinstance(q, int) or not is_prime(q) or q == 2:
        raise ValueError("q must be an odd prime")
    raw_g = payload.get("G")
    if not isinstance(raw_g, list) or len(raw_g) != q:
        raise ValueError("G must have one entry for every element 0,...,q-1")
    g = [parse_fraction(value) for value in raw_g]
    if g[0] != 0:
        raise ValueError("the source calculation requires G(0)=0")
    squared_norm_sum = sum(value * value for value in g)
    if squared_norm_sum > q:
        raise ValueError("the probability-normalized squared norm of G must be at most one")

    units = range(1, q)
    representations: dict[tuple[int, int], list[tuple[int, int]]] = {}
    coefficients: dict[tuple[int, int], Fraction] = {}
    for r in units:
        for s in units:
            affine = ((s * pow(r, -1, q)) ** 2 % q, (s - s * s * pow(r, -1, q)) % q)
            representations.setdefault(affine, []).append((r, s))
            coefficients[affine] = coefficients.get(affine, Fraction()) + g[r] * g[s] / (q * q)

    identity = (1, 0)
    nonidentity_multiplicity = max((len(pairs) for affine, pairs in representations.items() if affine != identity), default=0)
    claimed = payload.get("claimed_max_nonidentity_multiplicity", 2)
    if not isinstance(claimed, int) or claimed < 0:
        raise ValueError("claimed_max_nonidentity_multiplicity must be a nonnegative integer")

    operator = zero_matrix(q)
    for r in units:
        action = affine_matrix(q, (-r * r) % q, r)
        for row in range(q):
            for column in range(q):
                operator[row][column] += g[r] * action[row][column] / q
    direct_square = multiply(transpose(operator), operator)
    expanded_square = zero_matrix(q)
    for (slope, intercept), coefficient in coefficients.items():
        action = affine_matrix(q, slope, intercept)
        for row in range(q):
            for column in range(q):
                expanded_square[row][column] += coefficient * action[row][column]

    projection = [[Fraction(int(row == column)) - Fraction(1, q) for column in range(q)] for row in range(q)]
    mean_zero_square = multiply(multiply(projection, direct_square), projection)
    hilbert_schmidt_squared = sum(value * value for row in mean_zero_square for value in row)
    coefficient_square_sum = sum(value * value for value in coefficients.values())
    coefficient_bound = Fraction(1, q * q) + Fraction(2 * squared_norm_sum * squared_norm_sum, q**4)
    action_bound = q * coefficient_square_sum
    valid = (
        nonidentity_multiplicity <= claimed
        and matrix_equal(direct_square, expanded_square)
        and coefficient_square_sum <= coefficient_bound
        and hilbert_schmidt_squared <= action_bound
    )
    return {
        "valid": valid,
        "q": q,
        "probability_normalized_G_norm_squared": str(Fraction(squared_norm_sum, q)),
        "identity_representations": len(representations[identity]),
        "max_nonidentity_representations": nonidentity_multiplicity,
        "claimed_max_nonidentity_multiplicity": claimed,
        "operator_expansion_matches": matrix_equal(direct_square, expanded_square),
        "coefficient_square_sum": str(coefficient_square_sum),
        "coefficient_bound": str(coefficient_bound),
        "mean_zero_hilbert_schmidt_squared": str(hilbert_schmidt_squared),
        "affine_action_bound": str(action_bound),
    }


def self_test() -> None:
    observed = []
    for q in (3, 5, 7, 11):
        data = {"q": q, "G": ["0"] + ["1/2"] * (q - 1)}
        result = certificate(data)
        assert result["valid"], result
        observed.append(result["max_nonidentity_representations"])
    assert max(observed) == 2
    print("passed: q=3,5,7,11 have at most two nonidentity affine representations")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if args.input is None:
        parser.error("supply an input JSON file or --self-test")
    try:
        result = certificate(json.loads(args.input.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
