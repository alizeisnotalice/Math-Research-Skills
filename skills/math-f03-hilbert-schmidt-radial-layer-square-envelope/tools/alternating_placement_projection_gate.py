#!/usr/bin/env python3
"""Certify the finite representation gate in an alternating placement kernel.

The program checks the *representation-theoretic* implication used for the
proper-subset terms of equation (8) in the scoped source. It does not build
the conditional shuffle, establish that a supplied kernel term factors through
the declared placement space, or prove a Schatten/mixing estimate.
"""

from __future__ import annotations

import argparse
import json


def parse_sizes(value: str) -> list[int]:
    try:
        sizes = [int(item.strip()) for item in value.split(",") if item.strip()]
    except ValueError as exc:
        raise argparse.ArgumentTypeError("subset sizes must be comma-separated integers") from exc
    if not sizes:
        raise argparse.ArgumentTypeError("subset sizes must not be empty")
    if len(set(sizes)) != len(sizes):
        raise argparse.ArgumentTypeError("subset sizes must be distinct")
    return sorted(sizes)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Exact finite gate for the proper-subset cancellation in an alternating placement kernel."
    )
    parser.add_argument("--free-slots", "-M", type=int, required=True)
    parser.add_argument("--tracked", "-k", type=int, required=True)
    parser.add_argument(
        "--channel",
        choices=("row", "column-sign-twist"),
        required=True,
        help="Use lambda_1 for row, or lambda'_1 after the sign twist for column.",
    )
    parser.add_argument(
        "--target-boundary",
        type=int,
        required=True,
        help="The relevant first row/column of the projected irreducible lambda.",
    )
    parser.add_argument(
        "--factor-through-subset-sizes",
        type=parse_sizes,
        required=True,
        help="Cardinalities whose proper-subset placement factorizations are being checked.",
    )
    parser.add_argument(
        "--all-proper-subset-factorizations-verified",
        action="store_true",
        help="Attest that every A subsetneq [k], not merely one A of each cardinality, has the stated factorization.",
    )
    args = parser.parse_args()

    M, k, target = args.free_slots, args.tracked, args.target_boundary
    if M < 1:
        parser.error("free slots M must be positive")
    if not 1 <= k <= M:
        parser.error("require 1 <= tracked k <= M")
    if not 1 <= target <= M:
        parser.error("target boundary must lie in [1, M]")

    declared = args.factor_through_subset_sizes
    invalid = [a for a in declared if not 0 <= a < k]
    if invalid:
        parser.error("factor-through subset sizes must be proper: 0 <= a < k")
    expected = list(range(k))
    missing = [a for a in expected if a not in declared]
    target_required = M - k
    rows = [
        {
            "subset_size_a": a,
            "placement_support_minimum": M - a,
            "target_strictly_below_support": target < M - a,
        }
        for a in declared
    ]
    accepted = (
        args.all_proper_subset_factorizations_verified
        and target == target_required
        and not missing
        and all(
        row["target_strictly_below_support"] for row in rows
        )
    )
    result = {
        "certificate": "alternating-placement-projection-gate-v1",
        "free_slots_M": M,
        "tracked_k": k,
        "channel": args.channel,
        "target_relevant_first_row_or_column": target,
        "required_boundary_M_minus_k": target_required,
        "all_proper_subset_sizes_declared": not missing,
        "missing_proper_subset_sizes": missing,
        "all_proper_subset_factorizations_attested": args.all_proper_subset_factorizations_verified,
        "proper_subset_checks": rows,
        "accepted": accepted,
        "conclusion": (
            "Every declared proper alternating term is representation-theoretically excluded "
            "by the target projection."
            if accepted
            else "Do not claim proper-term annihilation from this gate."
        ),
        "scope": (
            "Exact integer check of the placement-support thresholds only. It relies on a separately "
            "verified factorization of each proper term through its declared placement representation; "
            "it does not construct Q, validate path feasibility, or prove the conditional Schatten estimate."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
