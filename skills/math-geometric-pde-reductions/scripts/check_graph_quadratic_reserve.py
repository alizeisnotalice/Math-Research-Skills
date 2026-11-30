#!/usr/bin/env python3
"""Audit the exact finite square-completion ledger in Proposition 3.2."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not rational") from error


def check(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    required = {"dimension", "l", "k", "p", "K", "principal_curvatures"}
    unexpected = set(data) - required - {"claimed_difference_lower_bound"}
    if set(data) & required != required or unexpected:
        raise ValueError(f"expected keys {sorted(required)} and optional claimed_difference_lower_bound")
    dimension = data["dimension"]
    if type(dimension) is not int or dimension < 4:
        raise ValueError("dimension must be an integer at least four")
    l = rational(data["l"], "l")
    k = rational(data["k"], "k")
    p = rational(data["p"], "p")
    K = rational(data["K"], "K")
    principal = [rational(value, "principal_curvatures") for value in data["principal_curvatures"]]
    if len(principal) != dimension - 1:
        raise ValueError("one principal curvature is required for each level direction")
    if not (0 < l <= 1 and 0 < k < 1 and l * l + k * k == 1):
        raise ValueError("l and k must be positive rational sine-cosine data with l^2+k^2=1")

    c = Fraction(10)
    theta = k * k
    slope = k / l
    mean_curvature = sum(principal)
    norm_sq = sum(value * value for value in principal)
    M = p / k
    # This is the displayed right side of (3.15), after M_1=p/k_1.
    raw_difference_lower_bound = (
        k * k * norm_sq
        + p * p
        + k * k * K * K / (l * l)
        + 2 * c * k * (slope - mean_curvature + M + K)
        - 2 * (l * p + k * theta * K / l)
        - k * k
    )
    # Equation (3.16), obtained from the three square completions.
    completed_lower_bound = p * p / 2 + 20 * k * slope - (100 * dimension + 201)
    if raw_difference_lower_bound < completed_lower_bound:
        raise AssertionError("the displayed square-completion lower bound fails")

    drift_square_envelope = p * p / 50 + 2 * slope
    reserve_constant = 100 * dimension + 203
    final_lower_bound = drift_square_envelope - reserve_constant
    if raw_difference_lower_bound < final_lower_bound:
        raise AssertionError("the graph reserve does not cover the drift-square envelope")

    result = {
        "status": "accepted",
        "dimension": dimension,
        "slope": str(slope),
        "mean_curvature": str(mean_curvature),
        "second_fundamental_form_norm_squared": str(norm_sq),
        "m_one": str(M),
        "equation_315_lower_bound": str(raw_difference_lower_bound),
        "equation_316_lower_bound": str(completed_lower_bound),
        "drift_square_envelope": str(drift_square_envelope),
        "reserve_constant": reserve_constant,
        "final_difference_lower_bound": str(final_lower_bound),
        "regime": "slope at least one" if slope >= 1 else "slope below one",
    }
    if "claimed_difference_lower_bound" in data:
        claimed = rational(data["claimed_difference_lower_bound"], "claimed_difference_lower_bound")
        result["claimed_difference_lower_bound"] = str(claimed)
        result["claimed_bound_verified"] = raw_difference_lower_bound >= claimed
        if not result["claimed_bound_verified"]:
            result["status"] = "rejected"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, AssertionError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
