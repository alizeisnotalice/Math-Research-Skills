#!/usr/bin/env python3
"""Check exact facial-reduction steps for a feasible nonnegative slack system.

The input represents M s = b, s >= 0.  A supplied multiplier lambda defines
y = M^T lambda.  When lambda^T b = 0 and y is nonnegative on the current
face, every feasible slack has y^T s = 0, hence its coordinates with y_j > 0
vanish.  This script checks only that finite implication and a supplied
feasible witness.  It does not establish an auxiliary optimization solve,
minimality for a general cone, strong duality, or a probability-model transfer.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value):
    if isinstance(value, bool):
        raise ValueError("booleans are not rational coefficients")
    return Fraction(str(value))


def vector(values, label):
    if not isinstance(values, list) or not values:
        raise ValueError(f"{label} must be a nonempty list")
    return [rational(value) for value in values]


def matrix(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("matrix must be a nonempty list")
    parsed = [vector(row, "matrix row") for row in rows]
    width = len(parsed[0])
    if any(len(row) != width for row in parsed):
        raise ValueError("matrix rows have inconsistent widths")
    return parsed


def matvec(rows, values):
    return [sum((entry * value for entry, value in zip(row, values)), Fraction()) for row in rows]


def format_fraction(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def reject(message):
    print(json.dumps({"status": "REJECT", "reason": message}, sort_keys=True))
    raise SystemExit(2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        rows = matrix(payload["matrix"])
        rhs = vector(payload["rhs"], "rhs")
        width = len(rows[0])
        if len(rhs) != len(rows):
            raise ValueError("rhs length does not match matrix rows")
        witness = vector(payload["feasible_witness"], "feasible_witness")
        if len(witness) != width:
            raise ValueError("feasible_witness length does not match matrix columns")
        if any(value < 0 for value in witness) or matvec(rows, witness) != rhs:
            raise ValueError("feasible_witness does not satisfy M s = b, s >= 0")
        directions = payload["directions"]
        if not isinstance(directions, list) or not directions:
            raise ValueError("directions must be a nonempty list")
        active = set(range(width))
        chain = []
        for index, item in enumerate(directions, 1):
            multiplier = vector(item["multiplier"], f"directions[{index}].multiplier")
            if len(multiplier) != len(rows):
                raise ValueError(f"directions[{index}].multiplier length does not match matrix rows")
            if sum((left * right for left, right in zip(multiplier, rhs)), Fraction()) != 0:
                raise ValueError(f"directions[{index}] does not annihilate b")
            direction = [sum((rows[i][j] * multiplier[i] for i in range(len(rows))), Fraction())
                         for j in range(width)]
            if any(direction[j] < 0 for j in active):
                raise ValueError(f"directions[{index}] is not dual-feasible on the current face")
            removed = sorted(j for j in active if direction[j] > 0)
            if not removed:
                raise ValueError(f"directions[{index}] is not reducing on the current face")
            if any(witness[j] != 0 for j in removed):
                raise ValueError(f"directions[{index}] conflicts with the supplied feasible witness")
            active.difference_update(removed)
            chain.append({
                "step": index,
                "direction": [format_fraction(value) for value in direction],
                "removed_zero_coordinates": removed,
                "remaining_coordinates": sorted(active),
            })
        expected = payload.get("claimed_zero_coordinates")
        actual = sorted(set(range(width)) - active)
        if expected is not None and sorted(expected) != actual:
            raise ValueError("claimed_zero_coordinates does not match the certified face")
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        reject(str(error))
    print(json.dumps({
        "status": "PASS",
        "initial_dimension": width,
        "reducing_steps": len(chain),
        "certified_zero_coordinates": actual,
        "final_face_dimension": len(active),
        "chain": chain,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
