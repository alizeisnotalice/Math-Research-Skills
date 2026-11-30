#!/usr/bin/env python3
"""Exact finite-law calculations for the fixed-binary Derrida–Retaux recursion."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def parse_law(raw: dict[str, str]) -> dict[int, Fraction]:
    if not isinstance(raw, dict) or not raw:
        raise ValueError("law must be a nonempty object from nonnegative integer labels to rationals")
    law: dict[int, Fraction] = {}
    for label, weight in raw.items():
        try:
            value = int(label)
        except (TypeError, ValueError) as error:
            raise ValueError("law labels must be nonnegative integers") from error
        if value < 0 or str(value) != label:
            raise ValueError("law labels must be canonical nonnegative integer strings")
        try:
            rational = Fraction(weight)
        except (TypeError, ValueError, ZeroDivisionError) as error:
            raise ValueError("law weights must be exact rational strings") from error
        if rational < 0:
            raise ValueError("law weights must be nonnegative")
        if rational:
            law[value] = rational
    if sum(law.values(), Fraction()) != 1:
        raise ValueError("law weights must sum to one")
    return law


def step(law: dict[int, Fraction]) -> dict[int, Fraction]:
    result: dict[int, Fraction] = {}
    for left, left_weight in law.items():
        for right, right_weight in law.items():
            output = max(left + right - 1, 0)
            result[output] = result.get(output, Fraction()) + left_weight * right_weight
    return {value: weight for value, weight in sorted(result.items()) if weight}


def pgf(law: dict[int, Fraction], point: Fraction) -> Fraction:
    return sum((weight * point**value for value, weight in law.items()), Fraction())


def delta(law: dict[int, Fraction]) -> Fraction:
    return sum(((value - 1) * 2**value * weight for value, weight in law.items()), Fraction())


def critical_mixture(positive_law: dict[int, Fraction]) -> tuple[Fraction, dict[int, Fraction]]:
    if 0 in positive_law:
        raise ValueError("positive_law must be supported on positive integers")
    if not positive_law or any(value < 1 or weight < 0 for value, weight in positive_law.items()):
        raise ValueError("positive_law must be a nonempty nonnegative law on positive integers")
    if sum(positive_law.values(), Fraction()) != 1:
        raise ValueError("positive_law weights must sum to one")
    statistic = delta(positive_law)
    if statistic < 0:
        raise ValueError("positive_law must have nonnegative criticality statistic")
    zero_mass = statistic / (1 + statistic)
    mixture = {0: zero_mass}
    for value, weight in positive_law.items():
        mixture[value] = (1 - zero_mass) * weight
    return zero_mass, mixture


def encode_law(law: dict[int, Fraction]) -> dict[str, str]:
    return {str(value): str(weight) for value, weight in sorted(law.items())}


def audit(law: dict[int, Fraction], steps: int, points: list[Fraction]) -> dict:
    if steps < 0:
        raise ValueError("steps must be nonnegative")
    rows = []
    current = law
    for generation in range(steps + 1):
        record = {
            "generation": generation,
            "law": encode_law(current),
            "zero_mass": str(current.get(0, Fraction())),
            "G_at_2": str(pgf(current, Fraction(2))),
            "delta": str(delta(current)),
            "G_at_requested_points": {str(point): str(pgf(current, point)) for point in points},
        }
        if generation < steps:
            next_law = step(current)
            for point in points:
                expected = current.get(0, Fraction())**2 + (
                    pgf(current, point)**2 - current.get(0, Fraction())**2
                ) / point
                assert pgf(next_law, point) == expected
            assert delta(next_law) == pgf(current, Fraction(2)) * delta(current)
            record["next_delta_identity"] = str(pgf(current, Fraction(2)) * delta(current))
            current = next_law
        rows.append(record)
    return {"recursion": "fixed-binary-derrida-retaux", "generations": rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON with law and optional steps, pgf_points, positive_law")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or set(raw) - {"law", "steps", "pgf_points", "positive_law"}:
            raise ValueError("input allows law, steps, pgf_points, and positive_law only")
        if "law" in raw and "positive_law" in raw:
            raise ValueError("provide law or positive_law, not both")
        if "positive_law" in raw:
            positive = parse_law(raw["positive_law"])
            zero_mass, law = critical_mixture(positive)
        else:
            law = parse_law(raw.get("law"))
            zero_mass = None
        steps = raw.get("steps", 1)
        if type(steps) is not int:
            raise ValueError("steps must be an integer")
        raw_points = raw.get("pgf_points", ["1", "2"])
        if not isinstance(raw_points, list) or not raw_points:
            raise ValueError("pgf_points must be a nonempty list of nonzero rational strings")
        points = [Fraction(point) for point in raw_points]
        if any(point == 0 for point in points):
            raise ValueError("pgf_points cannot include zero")
        result = audit(law, steps, points)
        if zero_mass is not None:
            result["critical_mixture_zero_mass"] = str(zero_mass)
            assert delta(law) == 0
    except (OSError, TypeError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
