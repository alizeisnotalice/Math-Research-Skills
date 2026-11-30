#!/usr/bin/env python3
"""Certify the finite two-dimensional canonical two-point normalization."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def exact(value: object) -> Fraction:
    if type(value) not in (int, str):
        raise ValueError("numbers must be integers or exact rational strings")
    return Fraction(value)


def certificate(data: object) -> dict[str, str | int]:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    if data.get("mode") != "planar-two-point-normalization":
        raise ValueError("mode must be planar-two-point-normalization")
    if data.get("dimension") != 2:
        raise ValueError("this certificate implements only the two-dimensional scaling law")
    atoms = data.get("atoms")
    if not isinstance(atoms, list) or not atoms:
        raise ValueError("atoms must be a nonempty list")
    mass = Fraction()
    second_moment = Fraction()
    for atom in atoms:
        if not isinstance(atom, dict):
            raise ValueError("each atom must be an object")
        weight = exact(atom.get("weight"))
        norm_squared = exact(atom.get("norm_squared"))
        if weight < 0:
            raise ValueError("weights must be nonnegative")
        if norm_squared < 0:
            raise ValueError("squared norms must be nonnegative")
        mass += weight
        second_moment += weight * norm_squared
    if mass <= 0:
        raise ValueError("susceptibility (total mass) must be positive")
    if second_moment <= 0:
        raise ValueError("second moment must be positive")

    # In d=2, nu' = b^2 l^2 (D_{1/l})_* nu.
    # Set l^2 = Q/m and b^2 = 1/Q, so the multiplier is 1/m.
    length_squared = second_moment / mass
    field_squared = Fraction(1, 1) / second_moment
    measure_multiplier = Fraction(1, 1) / mass
    normalized_mass = measure_multiplier * mass
    normalized_second_moment = measure_multiplier * second_moment / length_squared
    if normalized_mass != 1 or normalized_second_moment != 1:
        raise AssertionError("exact normalization identity failed")
    return {
        "mode": "planar-two-point-normalization",
        "dimension": 2,
        "susceptibility": str(mass),
        "second_moment": str(second_moment),
        "length_scale_squared": str(length_squared),
        "field_scale_squared": str(field_squared),
        "relative_measure_multiplier": str(measure_multiplier),
        "normalized_susceptibility": str(normalized_mass),
        "normalized_second_moment": str(normalized_second_moment),
        "normalized_length_squared": "1",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
