#!/usr/bin/env python3
"""Certify the finite Spin(8)-weight cutoff in the BFSS transverse oscillator."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def nonnegative_integer(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{name} must be a nonnegative integer")
    return value


def check(data):
    required = {"lambda_2", "fermion_weight_cap", "cutoff_level", "radial_frequency"}
    if set(data) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    lam = rational(data["lambda_2"], "lambda_2")
    cap = rational(data["fermion_weight_cap"], "fermion_weight_cap")
    level = nonnegative_integer(data["cutoff_level"], "cutoff_level")
    frequency = rational(data["radial_frequency"], "radial_frequency")
    if cap < 0:
        raise ValueError("fermion_weight_cap must be nonnegative")
    if frequency <= 0:
        raise ValueError("radial_frequency must be positive")
    if lam <= level + cap:
        raise ValueError(
            "strict branching cutoff fails: lambda_2 must exceed "
            "cutoff_level + fermion_weight_cap"
        )
    first_allowed = level + 1
    lowest_energy = frequency * (first_allowed + 8)
    return {
        "status": "accepted",
        "transverse_dimension": 16,
        "excluded_levels": [0, level],
        "first_allowed_level": first_allowed,
        "oscillator_energy_formula": "r*(n+8)",
        "certified_lower_energy": str(lowest_energy),
        "boundary": (
            "Checks only the supplied weight cutoff and the resulting 16-dimensional "
            "oscillator lower energy; it does not construct a BFSS state or prove compact resolvent."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.certificate.read_text())
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
