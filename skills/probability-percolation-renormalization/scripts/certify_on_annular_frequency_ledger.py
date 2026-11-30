#!/usr/bin/env python3
"""Certify the rational frequency lower bound in the O(n) annular test family.

For the complete source family on shells 1 through N, this checks the
lower bound obtained by replacing each sine factor in (3.8) with its
elementary lower bound. It does not construct the smooth profiles, spin
law, or annular partition function.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def rational(value: object, label: str) -> Fraction:
    if not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    return Fraction(value)


def certificate(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    scale = data.get("N")
    if type(scale) is not int or scale < 2:
        raise ValueError("N must be an integer at least 2")
    claim = rational(data.get("claimed_lambda_lower_bound"), "claimed_lambda_lower_bound")
    if claim < 0:
        raise ValueError("claimed_lambda_lower_bound must be nonnegative")

    shell_terms: list[dict[str, str | int]] = []
    analytic_lower = Fraction()
    harmonic_witness = Fraction()
    for radius in range(1, scale + 1):
        shell_lower = Fraction()
        for p1 in range(1, radius + 1):
            for p2 in range(-radius, radius + 1):
                if max(p1, abs(p2)) == radius:
                    shell_lower += Fraction(p1 * p1, 4 * radius**3)
        witness = Fraction(2 * radius + 1, 4 * radius)
        if shell_lower < witness:
            raise AssertionError("complete shell enumeration lost the source witness")
        analytic_lower += shell_lower
        harmonic_witness += Fraction(1, 2 * radius)
        shell_terms.append(
            {
                "radius": radius,
                "complete_shell_lower": str(shell_lower),
                "source_subset_witness": str(witness),
            }
        )
    if analytic_lower < harmonic_witness:
        raise AssertionError("frequency lower bound is below the harmonic witness")

    accepted = claim <= analytic_lower
    return {
        "status": "accepted" if accepted else "rejected",
        "N": scale,
        "frequency_family": "all (p1,p2) with 1 <= max(|p1|,|p2|) <= N and p1 > 0",
        "exact_sine_replacement_lower_bound": str(analytic_lower),
        "harmonic_subfamily_lower_bound": str(harmonic_witness),
        "claimed_lambda_lower_bound": str(claim),
        "shells": shell_terms,
        "source_step": (
            "For lambda_N = N sum r_p^-3 p1 sin(pi p1/(8N)), "
            "sin(pi p1/(8N)) >= p1/(4N) gives the exact rational lower ledger."
        ),
        "boundary": (
            "This certifies only the complete discrete frequency ledger in Lemma 3.2. "
            "It does not construct the profiles, verify the fourth-variation inequality, "
            "or yield a twist, crossing, or exponential-decay bound."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            got = certificate({"N": 2, "claimed_lambda_lower_bound": "11/8"})
            if got["exact_sine_replacement_lower_bound"] != "23/16":
                raise AssertionError(got)
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ZeroDivisionError, json.JSONDecodeError, AssertionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
