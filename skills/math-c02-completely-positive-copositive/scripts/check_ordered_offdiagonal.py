#!/usr/bin/env python3
"""Exact guard for the M_n ordering in Blekherman--Dey--Dunbar--Kocuk.

It verifies the finite entry-order premise of arXiv:2605.15970v1, Theorem
3.5.  It is deliberately not a copositivity recognizer or SPN decomposition
algorithm: use its positive result only alongside an independent COP proof.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a rational number")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} must be a rational number") from error


def parse_matrix(value: Any) -> list[list[Fraction]]:
    if not isinstance(value, list) or not value:
        raise ValueError("A must be a nonempty square matrix")
    rows = []
    for i, row in enumerate(value):
        if not isinstance(row, list):
            raise ValueError(f"A[{i}] must be a list")
        rows.append([rational(entry, f"A[{i}][{j}]") for j, entry in enumerate(row)])
    if any(len(row) != len(rows) for row in rows):
        raise ValueError("A must be square")
    if any(rows[i][j] != rows[j][i] for i in range(len(rows)) for j in range(len(rows))):
        raise ValueError("A must be symmetric")
    return rows


def witness(i: int, j: int, k: int, ell: int, left: Fraction, right: Fraction) -> dict[str, object]:
    return {
        "left_index_1based": [i + 1, j + 1],
        "right_index_1based": [k + 1, ell + 1],
        "left_value": str(left),
        "right_value": str(right),
        "failed_requirement": "a_ij <= a_kell for i <= k, j <= ell, and both positions off diagonal",
    }


def certify(payload: object) -> dict[str, object]:
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON value must be an object")
    a = parse_matrix(payload.get("A"))
    n = len(a)
    compared = 0
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            for k in range(i, n):
                for ell in range(j, n):
                    if k == ell:
                        continue
                    compared += 1
                    if a[i][j] > a[k][ell]:
                        return {
                            "status": "rejected-not-in-M_n",
                            "dimension": n,
                            "comparisons_completed_before_failure": compared,
                            "counterexample": witness(i, j, k, ell, a[i][j], a[k][ell]),
                            "scope": "Exact failure of the M_n ordering guard. This says nothing by itself about copositivity or SPN membership.",
                        }
    return {
        "status": "verified-M_n-ordering",
        "dimension": n,
        "exact_comparisons": compared,
        "theorem_handoff": "If an independent copositivity certificate is supplied, Theorem 3.5 of arXiv:2605.15970v1 yields A in SPN_n.",
        "scope": "Exact finite check of M_n only; it does not decide copositivity or construct an SPN decomposition.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON object containing rational symmetric matrix A")
    args = parser.parse_args()
    try:
        result = certify(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
