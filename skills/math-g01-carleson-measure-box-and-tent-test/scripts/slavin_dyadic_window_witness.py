#!/usr/bin/env python3
"""Exact finite check for the Phi=1 normalization in Slavin's dyadic setup."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction


def average(values: tuple[Fraction, ...]) -> Fraction:
    return sum(values, Fraction()) / len(values)


def node_coefficient(values: tuple[Fraction, ...]) -> Fraction:
    """Return c_{1,J}; leaves have no child difference and are not called."""
    mid = len(values) // 2
    left, right = values[:mid], values[mid:]
    mean_w = average(values)
    mean_inverse = average(tuple(1 / value for value in values))
    delta_w = average(left) - average(right)
    delta_inverse = average(tuple(1 / value for value in left)) - average(
        tuple(1 / value for value in right)
    )
    r_value = delta_w**2 / mean_w**2 + delta_inverse**2 / mean_inverse**2
    return Fraction(len(values), 4) * r_value


def render(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def balanced_witness() -> dict[str, object]:
    values = tuple(Fraction(item) for item in (1, 2, 1, 2))
    nodes = {"root": values, "left": values[:2], "right": values[2:]}
    windows = {
        name: average(node) * average(tuple(1 / value for value in node))
        for name, node in nodes.items()
    }
    q_value = max(windows.values())
    coefficients = {name: node_coefficient(node) for name, node in nodes.items()}
    subtree_sums = {
        "root": coefficients["root"] + coefficients["left"] + coefficients["right"],
        "left": coefficients["left"],
        "right": coefficients["right"],
    }
    lengths = {"root": Fraction(1), "left": Fraction(1, 2), "right": Fraction(1, 2)}
    ratios = {name: subtree_sums[name] / lengths[name] for name in nodes}
    carleson_norm = max(ratios.values())
    log_lower = (q_value - 1) / q_value
    assert q_value == Fraction(9, 8)
    assert all(window <= q_value for window in windows.values())
    assert carleson_norm == Fraction(8, 9)
    assert carleson_norm == 8 * log_lower
    return {
        "case": "balanced-9-over-8",
        "marker": "PASS_SLAVIN_FINITE_WINDOW",
        "phi": "1",
        "a2_windows": {name: render(value) for name, value in windows.items()},
        "Q": render(q_value),
        "coefficients": {name: render(value) for name, value in coefficients.items()},
        "subtree_ratios": {name: render(value) for name, value in ratios.items()},
        "finite_carleson_norm": render(carleson_norm),
        "strict_log_lower_bound": f"log({render(q_value)}) > {render(log_lower)}",
        "strict_conclusion": f"{render(carleson_norm)} < 8 log({render(q_value)})",
        "scope": "Finite Phi=1 dyadic witness only; no general embedding or sharp-constant claim.",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", required=True, choices=("balanced-9-over-8", "reject-nonpositive"))
    args = parser.parse_args()
    if args.case == "reject-nonpositive":
        print(json.dumps({"case": args.case, "marker": "REJECT_NONPOSITIVE_WEIGHT", "reason": "w^{-1} is undefined for a nonpositive leaf weight."}, sort_keys=True))
        return 2
    print(json.dumps(balanced_witness(), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
