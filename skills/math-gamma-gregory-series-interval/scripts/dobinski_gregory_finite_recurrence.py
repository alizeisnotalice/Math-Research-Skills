#!/usr/bin/env python3
"""Replay P27 Theorem 1.2 exactly for the finite Dobiński coefficients.

This is an integer coefficient generator for the Dobiński/Bessel values in
the finite-analogue paper.  It neither evaluates the real Euler constant nor
proves a statement about its arithmetic nature.
"""

from __future__ import annotations

import argparse
import json
from math import comb


def coefficients(rank: int, through: int) -> list[list[int]]:
    """Return (b_{rank,j}(n))_{0 <= n <= through, 0 <= j < rank} exactly."""
    if rank < 1:
        raise ValueError("rank must be positive")
    if through < 0:
        raise ValueError("through must be nonnegative")
    rows = [[1 if n == column else 0 for column in range(rank)] for n in range(min(rank, through + 1))]
    for n in range(max(0, through + 1 - rank)):
        rows.append([sum(comb(n, k) * rows[k][column] for k in range(n + 1)) for column in range(rank)])
    return rows


def verify_recurrence(rank: int, rows: list[list[int]]) -> None:
    """Check the identity basis and P27's binomial recurrence on supplied rows."""
    for n, row in enumerate(rows[:rank]):
        expected = [1 if n == column else 0 for column in range(rank)]
        if row != expected:
            raise AssertionError("identity basis failed")
    for n in range(len(rows) - rank):
        expected = [sum(comb(n, k) * rows[k][column] for k in range(n + 1)) for column in range(rank)]
        if rows[n + rank] != expected:
            raise AssertionError(f"binomial recurrence failed at n={n}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", type=int, default=2, help="positive integer r in P27 Theorem 1.2")
    parser.add_argument("--through", type=int, default=9, help="largest coefficient index n")
    parser.add_argument("--self-test", action="store_true", help="also check P27's displayed r=2 prefix")
    args = parser.parse_args()
    if args.rank < 1:
        parser.error("--rank must be positive")
    if args.through < 0:
        parser.error("--through must be nonnegative")
    rows = coefficients(args.rank, args.through)
    verify_recurrence(args.rank, rows)
    if args.self_test:
        expected = [[1, 0], [0, 1], [1, 0], [1, 1], [2, 2], [5, 4], [13, 10], [36, 29], [109, 90], [359, 295]]
        if coefficients(2, 9) != expected:
            raise AssertionError("P27 r=2 prefix failed")
    print(json.dumps({"rank": args.rank, "through": args.through, "coefficients": rows, "recurrence_checked": True}, separators=(",", ":")))
    print("scope: finite Dobiński/Gregory-analogue coefficients only; no real-gamma approximation or irrationality conclusion")


if __name__ == "__main__":
    main()
