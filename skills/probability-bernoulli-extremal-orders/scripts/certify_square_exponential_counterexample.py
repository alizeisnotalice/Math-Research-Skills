#!/usr/bin/env python3
"""Certify the Bin(n, 2/n) obstruction to a uniform E exp(W^2) bound."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, label: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not rational") from error


def text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def certificate(document: object) -> dict[str, object]:
    if not isinstance(document, dict) or set(document) != {"n", "claimed_uniform_bound"}:
        raise ValueError("input must contain exactly n and claimed_uniform_bound")
    n = document["n"]
    if type(n) is not int or n < 4 or n % 2:
        raise ValueError("n must be an even integer at least 4")
    claimed = rational(document["claimed_uniform_bound"], "claimed_uniform_bound")
    if claimed <= 0:
        raise ValueError("claimed_uniform_bound must be positive")

    probability = Fraction(2, n)
    variance = Fraction(2) * (1 - probability)
    squared_standardized_endpoint = Fraction(n * (n - 2), 2)
    # exp(x) > 2**x for positive integer x because e > 2.
    endpoint_lower = probability**n * 2**squared_standardized_endpoint
    refuted = claimed <= endpoint_lower
    return {
        "distribution": f"Bin({n},2/{n})",
        "mean": "2",
        "variance": text(variance),
        "endpoint_probability": text(probability**n),
        "endpoint_standardized_square": text(squared_standardized_endpoint),
        "strict_endpoint_lower_bound_for_E_exp_W_squared": text(endpoint_lower),
        "claimed_uniform_bound": text(claimed),
        "refuted_by_single_endpoint": refuted,
        "scope": "The output refutes only the supplied uniform square-exponential bound. It does not establish or refute a local-limit theorem.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.certificate.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))
    return 0 if result["refuted_by_single_endpoint"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
