#!/usr/bin/env python3
"""Certify the finite terminal-mismatch weights used by Tang--Wu.

The certificate concerns the exact finite binomial normalization in their
definition of Q_{n,r}. It does not evaluate a Dirichlet kernel or establish
any maximal inequality.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def fraction(value: object, field: str) -> Fraction:
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{field} must be an integer or p/q string") from error
    raise ValueError(f"{field} must be an integer or p/q string")


def check(payload: object) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    n = payload.get("n")
    r = payload.get("r")
    if type(n) is not int or type(r) is not int or not 1 <= r <= n:
        raise ValueError("n and r must be integers with 1 <= r <= n")
    b = fraction(payload.get("b"), "b")
    if b <= 0:
        raise ValueError("b must be positive")
    word = payload.get("base_digits")
    if not isinstance(word, str) or len(word) != n or any(char not in "+-" for char in word):
        raise ValueError("base_digits must be an n-character string over + and -")

    start = n - r
    tail = list(range(start, n))
    subsets: list[tuple[int, ...]] = []
    for size in range(1, r + 1):
        for rest in combinations(tail[1:], size - 1):
            subsets.append((start, *rest))
    denominator = b * (1 + b) ** (r - 1)
    rows = []
    for subset in subsets:
        transformed = list(word)
        for index in subset:
            transformed[index] = "+" if transformed[index] == "-" else "-"
        raw = b ** len(subset)
        rows.append({
            "mismatch_positions_zero_based": list(subset),
            "mismatch_count": len(subset),
            "flipped_digits": "".join(transformed),
            "raw_weight": str(raw),
            "normalized_weight": str(raw / denominator),
        })
    normalized_sum = sum((fraction(row["normalized_weight"], "normalized_weight") for row in rows), Fraction())
    p = (1 + b) / 4
    source_factor = Fraction(1, 4**r) * denominator
    equivalent_factor = b / (1 + b) * p**r
    if normalized_sum != 1 or source_factor != equivalent_factor:
        raise AssertionError("terminal-mismatch identities failed")
    return {
        "n": n,
        "r": r,
        "b": str(b),
        "p": str(p),
        "base_digits": word,
        "weights": rows,
        "normalized_weight_sum": str(normalized_sum),
        "terminal_weight_identity": {
            "four_to_minus_r_times_b_times_one_plus_b_to_r_minus_one": str(source_factor),
            "b_over_one_plus_b_times_p_to_r": str(equivalent_factor),
            "verified": True,
        },
        "scope": "Exact finite subset normalization for supplied rational b. It does not prove the source Dirichlet-kernel estimate, the terminal-shift maximal lemma, weak type (1,1), or almost-everywhere convergence.",
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_terminal_mismatch_weights.py INPUT.json", file=sys.stderr)
        return 2
    try:
        result = check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
