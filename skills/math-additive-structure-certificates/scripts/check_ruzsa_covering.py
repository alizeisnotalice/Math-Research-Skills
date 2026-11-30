#!/usr/bin/env python3
"""Exact finite Ruzsa-covering and supplied-GAP certificate for integer sets."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


def integer_set(value: object, name: str, *, nonempty: bool) -> tuple[int, ...]:
    if not isinstance(value, list) or not all(type(item) is int for item in value):
        raise ValueError(f"{name} must be a list of integers")
    answer = tuple(sorted(value))
    if len(set(answer)) != len(answer):
        raise ValueError(f"{name} must not contain duplicates")
    if nonempty and not answer:
        raise ValueError(f"{name} must be nonempty")
    return answer


def sums(left: tuple[int, ...], right: tuple[int, ...]) -> set[int]:
    return {x + y for x in left for y in right}


def greedy_packing(A: tuple[int, ...], B: tuple[int, ...]) -> tuple[int, ...]:
    chosen: list[int] = []
    occupied: set[int] = set()
    for candidate in A:
        translate = {candidate + b for b in B}
        if occupied.isdisjoint(translate):
            chosen.append(candidate)
            occupied.update(translate)
    return tuple(chosen)


def witnesses(A: tuple[int, ...], B: tuple[int, ...], X: tuple[int, ...]) -> list[dict[str, int]]:
    owners = {x + b: (x, b) for x in X for b in B}
    if len(owners) != len(X) * len(B):
        raise ArithmeticError("selected translates are not pairwise disjoint")

    certificate = []
    for a in A:
        selected = None
        for b_left in B:
            owner = owners.get(a + b_left)
            if owner is None:
                continue
            x, b_right = owner
            choice = (x, b_left, b_right)
            if selected is None or choice < selected:
                selected = choice
        if selected is None:
            raise ArithmeticError(f"missing covering witness for {a}")
        x, b_left, b_right = selected
        certificate.append({"a": a, "x": x, "b_left": b_left, "b_right": b_right,
                            "difference": b_right - b_left})
    return certificate


def check_gap(raw: object, A: tuple[int, ...]) -> dict[str, object] | None:
    if raw is None:
        return None
    if not isinstance(raw, dict):
        raise ValueError("gap must be an object")
    base = raw.get("base")
    steps = raw.get("steps")
    lengths = raw.get("lengths")
    if type(base) is not int:
        raise ValueError("gap.base must be an integer")
    if not isinstance(steps, list) or not all(type(step) is int for step in steps):
        raise ValueError("gap.steps must be integer list")
    if not isinstance(lengths, list) or not all(type(length) is int and length > 0 for length in lengths):
        raise ValueError("gap.lengths must be positive integer list")
    if not steps or len(steps) != len(lengths):
        raise ValueError("gap steps and lengths must have equal nonzero length")
    cardinality = 1
    for length in lengths:
        cardinality *= length
    if cardinality > 200000:
        raise ValueError("supplied GAP has more than 200000 coordinate tuples")
    coordinates = itertools.product(*(range(length) for length in lengths))
    values: dict[int, tuple[int, ...]] = {}
    for coordinate in coordinates:
        value = base + sum(step * coefficient for step, coefficient in zip(steps, coordinate))
        if value in values:
            raise ValueError(f"supplied GAP is not proper: {values[value]} and {coordinate} both give {value}")
        values[value] = coordinate
    missing = [a for a in A if a not in values]
    if missing:
        raise ValueError(f"supplied GAP does not contain A: {missing}")
    return {"base": base, "steps": steps, "lengths": lengths, "proper": True,
            "cardinality": cardinality, "coordinates_for_A": {str(a): list(values[a]) for a in A}}


def exhaustive_maximal(A: tuple[int, ...], B: tuple[int, ...]) -> dict[str, object]:
    if len(A) > 18:
        raise ValueError("exhaustive maximal-packing check requires |A| <= 18")
    checked = 0
    maximal = 0
    for mask in range(1 << len(A)):
        X = tuple(a for index, a in enumerate(A) if mask & (1 << index))
        translates = [set(x + b for b in B) for x in X]
        if any(not first.isdisjoint(second) for index, first in enumerate(translates) for second in translates[index + 1:]):
            continue
        checked += 1
        occupied = set().union(*translates)
        if any(occupied.isdisjoint(x + b for b in B) for x in A if x not in X):
            continue
        maximal += 1
        witnesses(A, B, X)
    if maximal == 0:
        raise ArithmeticError("no maximal packing found")
    return {"admissible_packings_checked": checked, "maximal_packings_checked": maximal,
            "all_maximal_packings_cover_A": True}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("--exhaustive-maximal", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.fixture.read_text())
    if not isinstance(data, dict):
        raise ValueError("fixture must be an object")
    A = integer_set(data.get("A"), "A", nonempty=True)
    B = integer_set(data.get("B"), "B", nonempty=True)
    X = greedy_packing(A, B)
    sumset = sums(A, B)
    output = {
        "certificate": "ruzsa-covering-integers-v1",
        "A": list(A), "B": list(B), "A_plus_B_cardinality": len(sumset),
        "chosen_packing_X": list(X), "packing_cardinality": len(X),
        "packing_inequality": {"left": len(X) * len(B), "right": len(sumset),
                               "holds": len(X) * len(B) <= len(sumset)},
        "covering_ratio_numerator": len(sumset), "covering_ratio_denominator": len(B),
        "witnesses": witnesses(A, B, X),
        "scope": "Finite integer Ruzsa-covering certificate only; no Freiman container theorem is inferred.",
    }
    output["supplied_gap"] = check_gap(data.get("gap"), A)
    if args.exhaustive_maximal:
        output["exhaustive_maximal_check"] = exhaustive_maximal(A, B)
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, json.JSONDecodeError, ArithmeticError) as error:
        raise SystemExit(str(error)) from error
