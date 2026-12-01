#!/usr/bin/env python3
"""Evaluate the R313 small-atom charge and R314 cross-group volume bound."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{field} must be a rational string or integer")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{field} is not a rational number") from error


def compute(data):
    fields = {
        "dimension", "separation", "small_radius_factor", "band_ratio",
        "cap_chord", "projected_cap_factor", "tiny_radius_factor",
        "medium_band_count", "distance_tail_factor", "fractional_colour_upper",
    }
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("input must contain the documented budget fields")
    n = data["dimension"]
    bands = data["medium_band_count"]
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("dimension must be a positive integer")
    if isinstance(bands, bool) or not isinstance(bands, int) or bands < 1:
        raise ValueError("medium_band_count must be a positive integer")

    s = rational(data["separation"], "separation")
    b = rational(data["small_radius_factor"], "small_radius_factor")
    eta = rational(data["band_ratio"], "band_ratio")
    q = rational(data["cap_chord"], "cap_chord")
    q0 = rational(data["projected_cap_factor"], "projected_cap_factor")
    B = rational(data["tiny_radius_factor"], "tiny_radius_factor")
    tail = rational(data["distance_tail_factor"], "distance_tail_factor")
    chi = rational(data["fractional_colour_upper"], "fractional_colour_upper")

    if not 1 < eta < q < b < s or B <= b or chi < 1:
        raise ValueError("require 1 < band_ratio < cap_chord < small_radius_factor < separation, tiny_radius_factor > small_radius_factor and colour upper >= 1")
    if q0 <= 1 or q0**2 > q**2 * (1 - q**2 / (4 * B**2)):
        raise ValueError("projected_cap_factor exceeds its certified lower-radius parameter or is at most 1")
    if eta**bands < B / b:
        raise ValueError("medium_band_count does not cover the entire intermediate range")
    ratio = s / b
    if not 1 < tail < ratio:
        raise ValueError("distance_tail_factor must lie strictly between 1 and separation/small_radius_factor")

    cap_multiplicity = s**2 / (s**2 - q**2)
    small_per_colour = 2 * (n + 1) * cap_multiplicity * (q0**(-n) + bands * (eta / q)**n)
    epsilon = chi * small_per_colour
    if epsilon >= Fraction(1, 2):
        raise ValueError("certified small-atom fraction is too large for the R314 transfer")

    large_atom_count = chi * s**2 / (s**2 - b**2)
    enlarged_radius_power = large_atom_count / (1 - epsilon)
    tail_count_prefactor = 2 * (n + 1) * ratio**2 / (ratio**2 - tail**2)
    spill = 2 * n * tail_count_prefactor * chi * enlarged_radius_power**2 * tail**(-n)
    return {
        "status": "conditional-cross-component-ball-budget",
        "dimension": n,
        "small_atom_fraction_upper_per_colour": str(small_per_colour),
        "small_atom_fraction_upper": str(epsilon),
        "local_threshold_multiplier": str(1 - epsilon),
        "large_atom_count_upper": str(large_atom_count),
        "normalized_spill_volume_upper": str(spill),
        "scope": "Ratios use one fixed global threshold and a partition keeping every near-neighbour edge inside a group. Geometry and the fractional colouring bound are supplied independently.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        print(json.dumps(compute(json.loads(args.input.read_text())), sort_keys=True))
    except (OSError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
