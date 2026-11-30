#!/usr/bin/env python3
"""Check the finite coercivity gate in the affine-Bernstein energy estimate.

This is only the exact quadratic-form calculation on physical p. 14 of the
source.  The affine-maximal tube and cutoff assumptions remain external.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


SOURCE_LAMBDA = Fraction(15, 16)


def rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be a rational number") from error


def integer(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    return value


def check(payload: object) -> dict[str, object]:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    required = {"ambient_dimension", "model_directions", "lambda", "claimed_coercivity"}
    if set(payload) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    n = integer(payload["ambient_dimension"], "ambient_dimension")
    k = integer(payload["model_directions"], "model_directions")
    lam = rational(payload["lambda"], "lambda")
    claimed = rational(payload["claimed_coercivity"], "claimed_coercivity")
    if not 3 <= n <= 9:
        raise ValueError("source energy gate requires 3 <= ambient_dimension <= 9")
    if not 2 <= k <= n:
        raise ValueError("source energy gate requires 2 <= model_directions <= ambient_dimension")
    if lam != SOURCE_LAMBDA:
        raise ValueError("source fixes lambda = 15/16 after the near-one choice")
    if claimed < 0:
        raise ValueError("claimed_coercivity must be nonnegative")

    # Equation (4.16), p. 14.  The coefficient of a paired p,d component is
    # [n+1-2lambda, (n+2)/4; (n+2)/4, lambda].  Positive definiteness follows
    # from its leading diagonal entry and determinant.  det/trace is a
    # rational lower bound for its least eigenvalue.
    a = Fraction(n + 1) - 2 * lam
    b = Fraction(n + 2, 4)
    determinant = a * lam - b * b
    trace = a + lam
    if a <= 0 or lam <= 0 or determinant <= 0:
        raise ValueError("the source paired quadratic form is not positive definite")
    paired_floor = determinant / trace
    mass_floor = Fraction(k) - 2 * lam
    if mass_floor <= 0:
        raise ValueError("the source scalar mass coefficient is not positive")
    coercivity = min(mass_floor, lam, paired_floor)
    accepted = claimed <= coercivity
    return {
        "status": "accepted" if accepted else "rejected",
        "ambient_dimension": n,
        "model_directions": k,
        "lambda": str(lam),
        "paired_matrix": [[str(a), str(b)], [str(b), str(lam)]],
        "paired_determinant": str(determinant),
        "paired_eigenvalue_lower_bound": str(paired_floor),
        "mass_floor": str(mass_floor),
        "d_e_floor": str(lam),
        "derived_coercivity": str(coercivity),
        "claimed_coercivity": str(claimed),
        "claim_verified": accepted,
        "scope": (
            "Exact p. 14 quadratic-form gate for Equation (4.16), with the paper's "
            "fixed lambda=15/16 and 3<=n<=9, 2<=k<=n. It does not certify the "
            "affine-maximal equation, smooth tube, cutoff integrations, or rigidity."
        ),
    }


def self_test() -> None:
    accepted = check({
        "ambient_dimension": 9,
        "model_directions": 2,
        "lambda": "15/16",
        "claimed_coercivity": "7/1160",
    })
    assert accepted["status"] == "accepted"
    assert accepted["paired_determinant"] == "7/128"
    assert accepted["derived_coercivity"] == "7/1160"
    rejected = check({
        "ambient_dimension": 9,
        "model_directions": 2,
        "lambda": "15/16",
        "claimed_coercivity": "1/100",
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
