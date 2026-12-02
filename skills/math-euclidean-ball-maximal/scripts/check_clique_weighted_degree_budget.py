#!/usr/bin/env python3
"""Evaluate the R316 conditional clique-family bound using directed rationals."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

from enclose_near_far_atomic_count import kappa_interval, nth_root_upper, power_half_upper, rational, show


def enclose(data):
    fields = {"dimension", "near_parameter", "weighted_degree_upper", "precision_bits"}
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("supply dimension, near_parameter, weighted_degree_upper and precision_bits")
    n, bits = data["dimension"], data["precision_bits"]
    if type(n) is not int or n < 1 or type(bits) is not int or bits < 4:
        raise ValueError("dimension must be positive and precision_bits at least four")
    t = rational(data["near_parameter"], "near_parameter")
    D = rational(data["weighted_degree_upper"], "weighted_degree_upper")
    if not 0 < t < 1 or D < 0:
        raise ValueError("require 0 < near_parameter < 1 and nonnegative weighted_degree_upper")

    gamma_squared = 1 + t
    _, kappa_upper, _, _ = kappa_interval(n, gamma_squared, bits)
    near_charge = 3 * power_half_upper(t, n, bits) * nth_root_upper(1 + D, 2, bits)
    far_charge = 4 * kappa_upper * D / gamma_squared
    return {
        "status": "conditional-clique-volume-upper-bound",
        "dimension": n,
        "near_parameter": show(t),
        "weighted_degree_upper": show(D),
        "kappa_upper": show(kappa_upper),
        "near_charge_upper": show(near_charge),
        "far_charge_upper": show(far_charge),
        "ratio_upper": show(Fraction(1) + near_charge + far_charge),
        "scope": "Conditional on a finite family of clique windows for this weighted graph. A transfer from the full maximal level set requires the separate small-atom and bad-set estimates.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        print(json.dumps(enclose(json.loads(args.input.read_text(encoding="utf-8"))), sort_keys=True))
    except (OSError, ValueError, ArithmeticError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
