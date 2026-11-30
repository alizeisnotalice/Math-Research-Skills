#!/usr/bin/env python3
"""Exact finite audit for a critical even-offspring block-tree transfer."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path
from typing import Any


def rational(value: Any, label: str, *, positive: bool = False) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an integer or a rational string")
    if isinstance(value, int):
        answer = Fraction(value)
    elif isinstance(value, str):
        answer = Fraction(value)
    else:
        raise ValueError(f"{label} must be an integer or a rational string")
    if positive and answer <= 0:
        raise ValueError(f"{label} must be positive")
    return answer


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def audit(document: dict[str, Any]) -> dict[str, Any]:
    raw_weights = document.get("block_weights")
    if not isinstance(raw_weights, list) or len(raw_weights) < 2:
        raise ValueError("block_weights must list b_0 through at least b_1")
    weights = [rational(value, f"block_weights[{index}]") for index, value in enumerate(raw_weights)]
    if weights[0] != 1 or any(value < 0 for value in weights) or weights[1] <= 0:
        raise ValueError("require b_0=1, nonnegative weights, and b_1>0")
    v = rational(document.get("v"), "v", positive=True)
    internal_nodes = document.get("internal_nodes")
    if isinstance(internal_nodes, bool) or not isinstance(internal_nodes, int) or internal_nodes < 1:
        raise ValueError("internal_nodes must be a positive integer")

    phi = sum((weight * v ** index for index, weight in enumerate(weights)), Fraction(0))
    first = sum((index * weight * v ** (index - 1) for index, weight in enumerate(weights) if index), Fraction(0))
    second = sum((index * (index - 1) * weight * v ** (index - 2) for index, weight in enumerate(weights) if index >= 2), Fraction(0))
    probabilities = [weight * v ** index / phi for index, weight in enumerate(weights)]
    total_mass = sum(probabilities, Fraction(0))
    mean = sum((2 * index * probability for index, probability in enumerate(probabilities)), Fraction(0))
    second_moment = sum(((2 * index) ** 2 * probability for index, probability in enumerate(probabilities)), Fraction(0))
    variance = second_moment - mean * mean
    source_variance_formula = 1 + 4 * v * v * second / phi

    output: dict[str, Any] = {
        "scope": "finite polynomial diagnostic for the source-bound even-offspring transfer",
        "Phi(v)": display(phi),
        "2vPhi_prime(v)": display(2 * v * first),
        "offspring_masses_at_even_degrees": {str(2 * index): display(probability) for index, probability in enumerate(probabilities)},
        "normalization": display(total_mass),
        "critical_mean": display(mean),
        "variance": display(variance),
        "source_variance_formula": display(source_variance_formula),
        "criticality_gate_passes": mean == 1,
        "variance_formula_matches": variance == source_variance_formula,
    }
    if probabilities[0] == probabilities[1] and len(probabilities) == 2:
        leaves = internal_nodes + 1
        nodes = 2 * internal_nodes + 1
        shape_count = comb(2 * internal_nodes, internal_nodes) // (internal_nodes + 1)
        shape_probability = probabilities[0] ** leaves * probabilities[1] ** internal_nodes
        output.update({
            "conditioned_nodes": nodes,
            "full_binary_plane_shape_count": shape_count,
            "unconditioned_probability_per_shape": display(shape_probability),
            "unconditioned_probability_of_size": display(shape_count * shape_probability),
            "conditional_shape_weight_equal": True,
        })
    else:
        output["conditional_shape_weight_equal"] = False
        output["conditional_shape_weight_note"] = "The enumerated equal-shape check is restricted to the binary diagnostic."
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(document, dict):
            raise ValueError("top-level JSON must be an object")
        result = audit(document)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
