#!/usr/bin/env python3
"""Check a supplied divisor-chain construction for one geometric 0--1 mask.

This verifies a finite proposed construction. It does not classify arbitrary
nonnegative polynomial factors or prove the Krasner--Ranulac theorem.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


MAX_TARGET_DEGREE = 1_000_000


def fail(message: str) -> None:
    raise ValueError(message)


def positive_integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        fail(f"{name} must be a positive integer")
    return value


def integer_list(value: Any, name: str) -> list[int]:
    if not isinstance(value, list):
        fail(f"{name} must be a list")
    if any(isinstance(item, bool) or not isinstance(item, int) for item in value):
        fail(f"{name} must contain integers")
    return value


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for left_index, left_value in enumerate(left):
        if left_value:
            for right_index, right_value in enumerate(right):
                if right_value:
                    result[left_index + right_index] += left_value * right_value
    return result


def geometric_factor(step: int, count: int) -> list[int]:
    coefficients = [0] * (step * (count - 1) + 1)
    for index in range(count):
        coefficients[index * step] = 1
    return coefficients


def product(factors: list[list[int]], indices: list[int]) -> list[int]:
    result = [1]
    for index in indices:
        result = multiply(result, factors[index])
    return result


def verify(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        fail("input must be a JSON object")

    k = positive_integer(payload.get("k"), "k")
    lam = positive_integer(payload.get("lambda"), "lambda")
    if k < 2:
        fail("k must be at least 2")
    if (k - 1) * lam > MAX_TARGET_DEGREE:
        fail(f"target degree exceeds {MAX_TARGET_DEGREE}")

    chain = integer_list(payload.get("chain"), "chain")
    if len(chain) < 2 or chain[0] != k or chain[-1] != 1:
        fail("chain must start at k, end at 1, and contain a nontrivial step")
    for left, right in zip(chain, chain[1:]):
        if left <= right or left % right:
            fail("chain must be strictly decreasing with each next member dividing the preceding member")

    factor_count = len(chain) - 1
    left_indices = integer_list(payload.get("left_factor_indices"), "left_factor_indices")
    right_indices = integer_list(payload.get("right_factor_indices"), "right_factor_indices")
    indices = left_indices + right_indices
    if sorted(indices) != list(range(factor_count)):
        fail("factor groups must partition every chain-factor index exactly once")

    supplied_target = integer_list(payload.get("target_exponents"), "target_exponents")
    expected_target = [index * lam for index in range(k)]
    if supplied_target != expected_target:
        fail("target_exponents is not the exact arithmetic progression 0, lambda, ..., (k-1)lambda")

    factors = [
        geometric_factor(right * lam, left // right)
        for left, right in zip(chain, chain[1:])
    ]
    all_product = product(factors, list(range(factor_count)))
    expected_coefficients = [0] * ((k - 1) * lam + 1)
    for exponent in expected_target:
        expected_coefficients[exponent] = 1
    if all_product != expected_coefficients:
        fail("chain factors do not construct the expected geometric polynomial")

    grouped_product = multiply(product(factors, left_indices), product(factors, right_indices))
    if grouped_product != expected_coefficients:
        fail("the proposed two-factor grouping does not construct the expected geometric polynomial")

    return {
        "accepted": True,
        "scope": "supplied normalized geometric divisor-chain construction only",
        "k": k,
        "lambda": lam,
        "chain": chain,
        "left_factor_indices": left_indices,
        "right_factor_indices": right_indices,
        "target_exponents": expected_target,
        "target_degree": len(expected_coefficients) - 1,
    }


def fixture(k: int, lam: int, chain: list[int], left: list[int], right: list[int]) -> dict[str, Any]:
    return {
        "k": k,
        "lambda": lam,
        "chain": chain,
        "left_factor_indices": left,
        "right_factor_indices": right,
        "target_exponents": [index * lam for index in range(k)],
    }


def run_self_test() -> None:
    result = verify(fixture(12, 2, [12, 6, 2, 1], [0, 2], [1]))
    assert result["target_exponents"] == list(range(0, 23, 2))
    for rejected in (
        fixture(12, 2, [12, 5, 1], [0], [1]),
        {**fixture(12, 2, [12, 6, 2, 1], [0, 2], [1]), "target_exponents": [0, 2, 5]},
    ):
        try:
            verify(rejected)
        except ValueError:
            continue
        raise AssertionError("invalid fixture was accepted")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        run_self_test()
        print(json.dumps({"self_test": "passed"}, sort_keys=True))
        return 0
    if args.input is None:
        parser.error("input is required unless --self-test is supplied")
    try:
        print(json.dumps(verify(json.loads(args.input.read_text())), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"accepted": False, "reason": str(error)}, sort_keys=True))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
