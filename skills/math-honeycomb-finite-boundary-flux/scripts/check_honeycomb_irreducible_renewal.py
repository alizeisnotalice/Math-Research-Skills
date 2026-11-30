#!/usr/bin/env python3
"""Certify a finite strict-bridge renewal and one additive marked reward.

The input is a *complete finite* law of irreducible pieces, not a list of
sampled honeycomb walks.  All arithmetic is exact rational arithmetic.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value, name):
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be an exact rational") from error


def as_exact_list(values, name, cutoff):
    if not isinstance(values, list) or len(values) != cutoff + 1:
        raise ValueError(f"expected.{name} must have exactly cutoff + 1 entries")
    return [rational(value, f"expected.{name}[{index}]") for index, value in enumerate(values)]


def certificate(payload):
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    cutoff = payload.get("cutoff")
    if not isinstance(cutoff, int) or cutoff < 0:
        raise ValueError("cutoff must be a nonnegative integer")
    pieces = payload.get("pieces")
    if not isinstance(pieces, list) or not pieces:
        raise ValueError("pieces must be a nonempty list")

    mass_by_height = [Fraction(0) for _ in range(cutoff + 1)]
    reward_by_height = [Fraction(0) for _ in range(cutoff + 1)]
    total_mass = Fraction(0)
    for index, piece in enumerate(pieces):
        if not isinstance(piece, dict):
            raise ValueError(f"pieces[{index}] must be an object")
        height = piece.get("height")
        if not isinstance(height, int) or height <= 0:
            raise ValueError(f"pieces[{index}].height must be a positive integer")
        mass = rational(piece.get("mass"), f"pieces[{index}].mass")
        reward = rational(piece.get("reward"), f"pieces[{index}].reward")
        if mass <= 0:
            raise ValueError(f"pieces[{index}].mass must be positive")
        if reward < 0:
            raise ValueError(f"pieces[{index}].reward must be nonnegative")
        total_mass += mass
        if height <= cutoff:
            mass_by_height[height] += mass
            reward_by_height[height] += mass * reward

    if total_mass != 1:
        raise ValueError(f"the complete irreducible law must have mass 1, got {total_mass}")

    bridge = [Fraction(0) for _ in range(cutoff + 1)]
    bridge[0] = Fraction(1)
    for height in range(1, cutoff + 1):
        bridge[height] = sum(
            bridge[height - increment] * mass_by_height[increment]
            for increment in range(1, height + 1)
        )

    marked = [Fraction(0) for _ in range(cutoff + 1)]
    for height in range(1, cutoff + 1):
        marked[height] = sum(
            bridge[before] * reward_by_height[marked_height] * bridge[after]
            for marked_height in range(1, height + 1)
            for before in range(height - marked_height + 1)
            for after in (height - marked_height - before,)
        )

    recurrence_ok = all(
        bridge[height]
        == (Fraction(1) if height == 0 else Fraction(0))
        + sum(
            bridge[height - increment] * mass_by_height[increment]
            for increment in range(1, height + 1)
        )
        for height in range(cutoff + 1)
    )
    convolution_ok = all(
        marked[height]
        == sum(
            bridge[before] * reward_by_height[marked_height] * bridge[after]
            for marked_height in range(1, height + 1)
            for before in range(height - marked_height + 1)
            for after in (height - marked_height - before,)
        )
        for height in range(cutoff + 1)
    )

    expected = payload.get("expected")
    expected_ok = None
    if expected is not None:
        if not isinstance(expected, dict):
            raise ValueError("expected must be an object when supplied")
        expected_bridge = as_exact_list(expected.get("bridge_mass"), "bridge_mass", cutoff)
        expected_marked = as_exact_list(
            expected.get("additive_reward_mass"), "additive_reward_mass", cutoff
        )
        expected_ok = bridge == expected_bridge and marked == expected_marked

    return {
        "cutoff": cutoff,
        "irreducible_piece_count": len(pieces),
        "complete_irreducible_mass": str(total_mass),
        "bridge_mass": [str(value) for value in bridge],
        "additive_reward_mass": [str(value) for value in marked],
        "renewal_recurrence_B_equals_delta_plus_B_convolve_p": recurrence_ok,
        "marked_identity_Bf_equals_B_convolve_pf_convolve_B": convolution_ok,
        "expected_coefficients_match": expected_ok,
        "source_scope": (
            "finite exact coefficient consequences of a supplied normalized "
            "irreducible law; does not verify honeycomb irreducibility, "
            "the infinite law, bridge estimates, or asymptotic exponents"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="finite exact irreducible-law JSON")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        print(json.dumps(certificate(payload), indent=2))
    except (OSError, json.JSONDecodeError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
