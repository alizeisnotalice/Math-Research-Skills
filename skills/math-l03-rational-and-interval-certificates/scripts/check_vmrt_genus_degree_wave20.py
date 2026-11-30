#!/usr/bin/env python3
"""Exact filter for the pseudoindex-five VMRT ledger in Proposition 6.2."""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from typing import Any


def integer(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{label} must be a positive integer")
    return value


def check(payload: dict[str, Any]) -> dict[str, str]:
    required = {"top_degree", "tangent_map_degree", "image_degree", "image_degree_lower_bound"}
    if set(payload) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    top_degree = integer(payload["top_degree"], "top_degree")
    tangent_degree = integer(payload["tangent_map_degree"], "tangent_map_degree")
    image_degree = integer(payload["image_degree"], "image_degree")
    lower_bound = integer(payload["image_degree_lower_bound"], "image_degree_lower_bound")
    if lower_bound < 3:
        raise ValueError("source model requires a linearly nondegenerate threefold in P^5, hence lower bound >= 3")
    if image_degree < lower_bound:
        raise ArithmeticError("image degree does not meet the supplied nondegeneracy lower bound")
    if tangent_degree * image_degree != top_degree:
        raise ArithmeticError("finite tangent-map degree formula fails")
    candidates: list[tuple[Fraction, Fraction]] = []
    for u in (Fraction(4), Fraction(8, 3)):
        if 32 - 20 * u + 3 * u * u != 0:
            raise AssertionError("hard-coded roots must satisfy (6.1)")
        genus = 1 + (1 - u / 2) * top_degree
        if genus >= 0:
            candidates.append((u, genus))
    if candidates != [(Fraction(8, 3), Fraction(0))]:
        raise ArithmeticError("the source genus filter does not isolate the degree-three VMRT branch")
    if (top_degree, tangent_degree, image_degree) != (3, 1, 3):
        raise ArithmeticError("the source ledger forces (L^3, deg(tangent map), deg(image)) = (3, 1, 3)")
    return {"status": "accepted", "u": "8/3", "L3": "3", "genus": "0", "tangent_map_degree": "1", "image_degree": "3"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", help="JSON ledger of the source-specific geometric inputs")
    args = parser.parse_args()
    try:
        with open(args.ledger, encoding="utf-8") as handle:
            payload = json.load(handle)
        if not isinstance(payload, dict):
            raise ValueError("ledger must be a JSON object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, json.JSONDecodeError, ValueError, ArithmeticError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
