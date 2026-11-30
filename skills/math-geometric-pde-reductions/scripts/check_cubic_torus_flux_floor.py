#!/usr/bin/env python3
"""Certify the rational floor extracted from the cubic-torus flux ledger.

The geometric hypotheses are supplied certificates.  This script only
combines Lemma 6.1 with the source's constants at volume 1/pi.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


REQUIRED_ASSUMPTIONS = {
    "smooth_embedded_cmc_boundary",
    "cube_reflection_and_down_set",
    "strict_coordinate_monotonicity",
    "empty_top_slices",
    "slice_flux_coarea_identities",
    "regular_slice_gamma_floor",
}
LAMBDA = Fraction(49, 50)
ELL = Fraction(7, 25)
RECIPROCAL_PI_LOWER = Fraction(7, 22)  # pi < 22/7


def rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be a valid rational") from error


def check(payload: object) -> dict[str, object]:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    required = {"source_assumptions", "mean_curvature", "bottom_area", "claimed_area_lower_bound"}
    if set(payload) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    assumptions = payload["source_assumptions"]
    if not isinstance(assumptions, dict) or set(assumptions) != REQUIRED_ASSUMPTIONS:
        raise ValueError(f"source_assumptions must have exactly {sorted(REQUIRED_ASSUMPTIONS)}")
    if any(value is not True for value in assumptions.values()):
        raise ValueError("every source assumption must be explicitly certified true")
    h = rational(payload["mean_curvature"], "mean_curvature")
    s = rational(payload["bottom_area"], "bottom_area")
    claimed = rational(payload["claimed_area_lower_bound"], "claimed_area_lower_bound")
    if h <= 0:
        raise ValueError("mean_curvature must be positive in the source three-vertex regime")
    if not 0 <= s <= 1:
        raise ValueError("bottom_area must lie in [0, 1]")
    if claimed < 0:
        raise ValueError("claimed_area_lower_bound must be nonnegative")

    # Lemma 6.1 gives A >= lambda*h/pi + integral_0^s gamma.
    # Its fixed minorant satisfies gamma >= ell. Replacing 1/pi by
    # the rational lower bound 7/22 remains a valid conservative floor.
    source_floor = LAMBDA * h * RECIPROCAL_PI_LOWER + ELL * s
    accepted = claimed <= source_floor
    return {
        "status": "accepted" if accepted else "rejected",
        "lambda": str(LAMBDA),
        "gamma_floor": str(ELL),
        "reciprocal_pi_lower": str(RECIPROCAL_PI_LOWER),
        "mean_curvature": str(h),
        "bottom_area": str(s),
        "derived_rational_area_floor": str(source_floor),
        "claimed_area_lower_bound": str(claimed),
        "claim_verified": accepted,
        "scope": (
            "Lemma 6.1 finite scalar consequence at V=1/pi under the supplied "
            "smooth CMC cube-symmetry, down-set, slice, and flux/coarea certificates. "
            "It does not certify those hypotheses or the cubic-torus minimizer."
        ),
    }


def self_test() -> None:
    assumptions = {key: True for key in REQUIRED_ASSUMPTIONS}
    accepted = check({
        "source_assumptions": assumptions,
        "mean_curvature": "1",
        "bottom_area": "3/5",
        "claimed_area_lower_bound": "47/100",
    })
    assert accepted["status"] == "accepted"
    assert accepted["derived_rational_area_floor"] == "2639/5500"
    rejected = check({
        "source_assumptions": assumptions,
        "mean_curvature": "1",
        "bottom_area": "3/5",
        "claimed_area_lower_bound": "12/25",
    })
    assert rejected["status"] == "rejected"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.input is None:
        if args.self_test:
            print("self-test: passed")
            return
        parser.error("input is required unless --self-test is used")
    try:
        result = check(json.loads(args.input.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    raise SystemExit(0 if result["claim_verified"] else 1)


if __name__ == "__main__":
    main()
