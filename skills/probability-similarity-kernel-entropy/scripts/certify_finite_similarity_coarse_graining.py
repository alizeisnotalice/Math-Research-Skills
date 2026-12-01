#!/usr/bin/env python3
"""Exact certificate for finite similarity-kernel deterministic coarse-graining."""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import reduce
from math import gcd
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: object, label: str) -> Q:
    if type(value) is int:
        return Q(value)
    if isinstance(value, str):
        try:
            return Q(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{label} must be an integer or rational string") from error
    raise ValueError(f"{label} must be an integer or rational string")


def lcm(first: int, second: int) -> int:
    return first // gcd(first, second) * second


def parse(payload: object) -> tuple[list[str], dict[str, Q], dict[str, str], dict[tuple[str, str], Q]]:
    if not isinstance(payload, dict) or set(payload) != {"states", "masses", "map", "similarity"}:
        raise ValueError("input requires exactly states, masses, map, and similarity")
    states = payload["states"]
    if not isinstance(states, list) or not states or not all(isinstance(state, str) and state for state in states):
        raise ValueError("states must be a nonempty list of nonempty strings")
    if len(set(states)) != len(states):
        raise ValueError("states must be distinct")
    raw_masses, raw_map, raw_similarity = payload["masses"], payload["map"], payload["similarity"]
    if not isinstance(raw_masses, dict) or set(raw_masses) != set(states):
        raise ValueError("masses must give every state exactly once")
    masses = {state: rational(raw_masses[state], f"masses[{state}]") for state in states}
    if any(value <= 0 for value in masses.values()) or sum(masses.values(), Q()) != 1:
        raise ValueError("masses must be strictly positive and sum to one")
    if not isinstance(raw_map, dict) or set(raw_map) != set(states):
        raise ValueError("map must give every state exactly once")
    image = {state: raw_map[state] for state in states}
    if not all(isinstance(value, str) and value for value in image.values()):
        raise ValueError("map labels must be nonempty strings")
    if not isinstance(raw_similarity, list) or len(raw_similarity) != len(states):
        raise ValueError("similarity must be a square row array indexed by states")
    kernel: dict[tuple[str, str], Q] = {}
    for i, row in enumerate(raw_similarity):
        if not isinstance(row, list) or len(row) != len(states):
            raise ValueError("similarity must be square")
        for j, value in enumerate(row):
            entry = rational(value, f"similarity[{i}][{j}]")
            if not Q() <= entry <= Q(1):
                raise ValueError("similarity entries must lie in [0,1]")
            kernel[states[i], states[j]] = entry
    for first in states:
        if kernel[first, first] != 1:
            raise ValueError("similarity diagonal must be one")
        for second in states:
            if kernel[first, second] != kernel[second, first]:
                raise ValueError("similarity must be symmetric")
    return states, masses, image, kernel


def certificate(payload: object) -> dict[str, object]:
    states, masses, image, kernel = parse(payload)
    outputs = sorted(set(image.values()))
    fibres = {label: [state for state in states if image[state] == label] for label in outputs}
    output_masses = {label: sum((masses[state] for state in fibres[label]), Q()) for label in outputs}
    induced: dict[tuple[str, str], Q] = {}
    for left in outputs:
        for right in outputs:
            induced[left, right] = Q(1) if left == right else max(
                kernel[first, second] for first in fibres[left] for second in fibres[right]
            )
    input_typicality = {
        state: sum((kernel[state, other] * masses[other] for other in states), Q()) for state in states
    }
    output_typicality = {
        label: sum((induced[label, other] * output_masses[other] for other in outputs), Q()) for label in outputs
    }
    pullback_typicality = {state: output_typicality[image[state]] for state in states}
    if any(input_typicality[state] <= 0 or pullback_typicality[state] < input_typicality[state] for state in states):
        raise AssertionError("finite induced kernel failed its typicality domination invariant")
    denominator = reduce(lcm, (mass.denominator for mass in masses.values()), 1)
    product = Q(1)
    factors = []
    for state in states:
        exponent = denominator * masses[state]
        assert exponent.denominator == 1
        ratio = pullback_typicality[state] / input_typicality[state]
        product *= ratio ** exponent.numerator
        factors.append({"state": state, "weight_numerator": exponent.numerator, "typicality_ratio": text(ratio)})
    assert product >= 1
    return {
        "status": "certified-finite-similarity-coarse-graining",
        "model": "finite positive probability law with deterministic representation map",
        "states": states,
        "output_labels": outputs,
        "output_masses": {label: text(output_masses[label]) for label in outputs},
        "induced_similarity": [[text(induced[left, right]) for right in outputs] for left in outputs],
        "input_typicality": {state: text(input_typicality[state]) for state in states},
        "pullback_output_typicality": {state: text(pullback_typicality[state]) for state in states},
        "pointwise_typicality_dominance": all(pullback_typicality[state] >= input_typicality[state] for state in states),
        "entropy_difference_log_certificate": {
            "identity": "D*(H_input-H_output)=log(R)",
            "D": denominator,
            "R": text(product),
            "nonnegative_entropy_loss_certified": product >= 1,
            "weighted_typicality_factors": factors,
        },
        "scope": "finite positive deterministic coarse-graining with max-over-fibres induced kernel; no Shannon, conditional, or channel claim",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError, ZeroDivisionError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
