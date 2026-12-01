#!/usr/bin/env python3
"""Exact finite Euler--Maclaurin envelopes for ``gamma + log(n)``."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction

from bernoulli_enveloping_gamma_interval import bernoulli_up_to, display


def harmonic_number(n: int) -> Fraction:
    """Return the exact harmonic number H_n for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction())


def harmonic_log_gamma_enclosure(n: int, truncation_order: int) -> dict[str, Fraction | int | str]:
    """Return exact endpoints for gamma + log(n) from q_d and q_(d+1).

    ``truncation_order`` is d in
    q_d=H_n-1/(2n)+sum_{j=1}^d B_(2j)/(2j*n^(2j)).
    """
    if n < 1:
        raise ValueError("n must be at least 1")
    if truncation_order < 0:
        raise ValueError("truncation_order must be non-negative")
    bernoulli = bernoulli_up_to(2 * truncation_order + 2)
    truncation = harmonic_number(n) - Fraction(1, 2 * n)
    for j in range(1, truncation_order + 1):
        truncation += bernoulli[2 * j] / (2 * j * n ** (2 * j))
    next_increment = bernoulli[2 * truncation_order + 2] / (
        2 * (truncation_order + 1) * n ** (2 * truncation_order + 2)
    )
    adjacent = truncation + next_increment
    lower, upper = min(truncation, adjacent), max(truncation, adjacent)
    return {
        "n": n,
        "truncation_order": truncation_order,
        "truncation": truncation,
        "adjacent_truncation": adjacent,
        "next_increment": next_increment,
        "lower": lower,
        "upper": upper,
        "truncation_side": "lower" if truncation < adjacent else "upper",
    }


def gamma_plus_log_truncation(n: int, order: int) -> Fraction:
    """Return the exact rational q_order(n) approximating gamma + log(n)."""
    result = harmonic_log_gamma_enclosure(n, order)
    value = result["truncation"]
    assert isinstance(value, Fraction)
    return value


def receipt(result: dict[str, Fraction | int | str]) -> dict[str, int | str | bool]:
    """Render exact Fraction values as stable JSON strings."""
    return {
        key: display(value) if isinstance(value, Fraction) else value
        for key, value in result.items()
    } | {
        "strict_enclosure": True,
        "target": "gamma + log(n)",
        "scope": "finite DLMF digamma Euler--Maclaurin enclosure only; no irrationality conclusion",
    }


def self_test() -> None:
    cases = {
        (1, 0): ("1/2", "7/12", "1/2", "1/12", "lower"),
        (1, 1): ("23/40", "7/12", "7/12", "-1/120", "upper"),
        (4, 2): ("60319/30720", "10133597/5160960", "60319/30720", "1/1032192", "lower"),
    }
    for (n, order), want in cases.items():
        got = harmonic_log_gamma_enclosure(n, order)
        actual = (
            display(got["lower"]), display(got["upper"]), display(got["truncation"]),
            display(got["next_increment"]), got["truncation_side"],
        )
        if actual != want:
            raise AssertionError(f"n={n}, d={order}: got {actual}, expected {want}")
    for n in (1, 2, 7, 31):
        for order in range(8):
            got = harmonic_log_gamma_enclosure(n, order)
            if not got["lower"] < got["upper"]:
                raise AssertionError("adjacent finite truncations must differ")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=1, help="positive integer harmonic scale")
    parser.add_argument("--truncation-order", type=int, default=2, help="d >= 0 in q_d(n)")
    parser.add_argument("--self-test", action="store_true", help="run exact endpoint regressions")
    args = parser.parse_args()
    if args.n < 1:
        parser.error("--n must be at least 1")
    if args.truncation_order < 0:
        parser.error("--truncation-order must be non-negative")
    if args.self_test:
        self_test()
    print(json.dumps(receipt(harmonic_log_gamma_enclosure(args.n, args.truncation_order)), ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
