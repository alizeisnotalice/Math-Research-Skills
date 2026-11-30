#!/usr/bin/env python3
"""Certify the finite occupancy side of the hard-core cube-energy bound.

For the assumptions of Lemma 3.1 of the cited source, the required lower
bound is ``sqrt(3) * r/(192*l**3) * E sum_v n_v(n_v-1)``.  This program
checks the finite rational occupancy ledger only.  It does not prove that an
input law comes from a hard-core Sobolev form function.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import sys
from pathlib import Path
from typing import Any


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not rational") from error


def as_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def check(payload: dict[str, Any]) -> dict[str, Any]:
    expected = {"cube_side_length", "exclusion_radius", "label_count", "occupancy_law", "claimed_sqrt3_coefficient"}
    if set(payload) != expected:
        raise ValueError(f"expected exactly {sorted(expected)}")
    length = rational(payload["cube_side_length"], "cube_side_length")
    radius = rational(payload["exclusion_radius"], "exclusion_radius")
    claimed = rational(payload["claimed_sqrt3_coefficient"], "claimed_sqrt3_coefficient")
    labels = payload["label_count"]
    law = payload["occupancy_law"]
    if length <= 0 or radius <= 0:
        raise ValueError("cube_side_length and exclusion_radius must be positive")
    if not isinstance(labels, int) or isinstance(labels, bool) or labels < 2:
        raise ValueError("label_count must be an integer at least 2")
    if not isinstance(law, list) or not law:
        raise ValueError("occupancy_law must be nonempty")
    total_weight = Fraction()
    pair_expectation = Fraction()
    records = []
    for index, record in enumerate(law):
        if not isinstance(record, dict) or set(record) != {"weight", "occupancies"}:
            raise ValueError(f"occupancy_law[{index}] needs exactly weight and occupancies")
        weight = rational(record["weight"], f"occupancy_law[{index}].weight")
        occupancies = record["occupancies"]
        if weight < 0 or not isinstance(occupancies, list) or not occupancies:
            raise ValueError(f"occupancy_law[{index}] has invalid weight or occupancies")
        if any(not isinstance(value, int) or isinstance(value, bool) or value < 0 for value in occupancies):
            raise ValueError(f"occupancy_law[{index}].occupancies must be nonnegative integers")
        if sum(occupancies) != labels:
            raise ValueError(f"occupancy_law[{index}] must contain exactly label_count labels")
        pairs = sum(value * (value - 1) for value in occupancies)
        total_weight += weight
        pair_expectation += weight * pairs
        records.append({"weight": as_text(weight), "occupancy_pair_count": pairs})
    if total_weight != 1:
        raise ValueError("occupancy_law weights must sum exactly to 1")
    derived = radius * pair_expectation / (192 * length ** 3)
    result = {
        "status": "accepted" if claimed <= derived else "rejected",
        "label_count": labels,
        "weighted_occupancy_pair_expectation": as_text(pair_expectation),
        "required_lower_bound_sqrt3_coefficient": as_text(derived),
        "claimed_lower_bound_sqrt3_coefficient": as_text(claimed),
        "patterns": records,
        "scope": "finite occupancy ledger under externally certified hard-core cube-energy hypotheses",
    }
    if claimed > derived:
        result["reason"] = "claimed coefficient exceeds the Lemma 3.1 occupancy bound"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.certificate.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        result = check(payload)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["status"] == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
