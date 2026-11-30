#!/usr/bin/env python3
"""Check the exact finite flat-extension gate used for a robust-PMI relaxation.

This is a checker for the finite data in Theorem 4.11 of Guo--Wang.  It does
not formulate or solve the SDP, construct a representing measure, or establish
the source assumptions from symbolic PMI data.  Those facts must be supplied as
explicit attestations; the two supplied moment matrices are checked exactly.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path
from typing import Any


PACKAGE = Path(__file__).resolve().parents[1]
REQUIRED_ATTESTATIONS = (
    "common_truncated_moment_sequence",
    "assumption_1_sos_convexity",
    "assumption_2_archimedean_matrix_module",
    "assumption_3_robust_slater",
)


def exact(value: Any) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float) or not isinstance(value, (int, str)):
        raise ValueError("all scalar entries must be integers or rational strings")
    return Fraction(value)


def matrix(value: Any, name: str) -> list[list[Fraction]]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{name} must be a nonempty square matrix")
    size = len(value)
    result: list[list[Fraction]] = []
    for row in value:
        if not isinstance(row, list) or len(row) != size:
            raise ValueError(f"{name} must be square")
        result.append([exact(entry) for entry in row])
    if any(result[i][j] != result[j][i] for i in range(size) for j in range(size)):
        raise ValueError(f"{name} must be symmetric")
    return result


def determinant(a: list[list[Fraction]]) -> Fraction:
    a = [row[:] for row in a]
    sign, result = 1, Fraction(1)
    for column in range(len(a)):
        pivot = next((row for row in range(column, len(a)) if a[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            sign *= -1
        pivot_value = a[column][column]
        result *= pivot_value
        for row in range(column + 1, len(a)):
            multiplier = a[row][column] / pivot_value
            for current in range(column + 1, len(a)):
                a[row][current] -= multiplier * a[column][current]
    return sign * result


def rank(a: list[list[Fraction]]) -> int:
    a = [row[:] for row in a]
    pivot_row = 0
    for column in range(len(a[0])):
        pivot = next((row for row in range(pivot_row, len(a)) if a[row][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        pivot_value = a[pivot_row][column]
        for row in range(pivot_row + 1, len(a)):
            if a[row][column]:
                multiplier = a[row][column] / pivot_value
                for current in range(column, len(a[0])):
                    a[row][current] -= multiplier * a[pivot_row][current]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def psd(a: list[list[Fraction]], name: str) -> None:
    # Principal-minor criterion for a real symmetric PSD matrix; exact but
    # deliberately finite, therefore suitable for a supplied certificate only.
    for size in range(1, len(a) + 1):
        for indices in itertools.combinations(range(len(a)), size):
            minor = [[a[i][j] for j in indices] for i in indices]
            if determinant(minor) < 0:
                raise ValueError(f"{name} has a negative principal minor at {list(indices)}")


def integer(value: Any, name: str, minimum: int = 0) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < minimum:
        raise ValueError(f"{name} must be an integer at least {minimum}")
    return value


def certificate(payload: dict[str, Any]) -> dict[str, Any]:
    k = integer(payload.get("relaxation_order"), "relaxation_order", 0)
    kx = integer(payload.get("kx"), "kx", 0)
    t = integer(payload.get("flat_order"), "flat_order", 0)
    d_g = integer(payload.get("d_g"), "d_g", 0)
    if k < (kx + 1) // 2:
        raise ValueError("relaxation_order must be at least ceil(kx/2)")
    if not d_g <= t <= k:
        raise ValueError("require d_g <= flat_order <= relaxation_order")

    left = matrix(payload.get("moment_matrix_t"), "moment_matrix_t")
    right = matrix(payload.get("moment_matrix_t_minus_d_g"), "moment_matrix_t_minus_d_g")
    psd(left, "moment_matrix_t")
    psd(right, "moment_matrix_t_minus_d_g")
    left_rank, right_rank = rank(left), rank(right)
    if left_rank != right_rank:
        raise ValueError(
            f"flat extension fails: rank(M_t)={left_rank}, rank(M_(t-d_g))={right_rank}"
        )

    attestations = payload.get("attestations")
    if not isinstance(attestations, dict):
        raise ValueError("attestations must be an object")
    missing = [key for key in REQUIRED_ATTESTATIONS if attestations.get(key) is not True]
    if missing:
        raise ValueError("unattested source condition(s): " + ", ".join(missing))

    primal, dual = exact(payload.get("primal_value")), exact(payload.get("dual_value"))
    exact_optimum = primal == dual
    return {
        "status": "verified-flatness-and-exact-relaxation" if exact_optimum else "verified-flatness-upper-bound-only",
        "relaxation_order": k,
        "flat_order": t,
        "d_g": d_g,
        "rank_M_t": left_rank,
        "rank_M_t_minus_d_g": right_rank,
        "exact_psd_checks": ["moment_matrix_t", "moment_matrix_t_minus_d_g"],
        "primal_value": str(primal),
        "dual_value": str(dual),
        "theorem_conclusion": (
            "The supplied relaxation has the source FEC; with the supplied source assumptions "
            "and equal primal/dual values, Theorem 4.11 certifies equality to the RPMIO optimum "
            "and optimality of the extracted first moments."
            if exact_optimum else
            "The supplied relaxation has the source FEC; without equal primal/dual values this checker "
            "does not certify equality to the RPMIO optimum."
        ),
        "not_certified": (
            "SDP feasibility, a common moment sequence, the stated SOS/Slater/Archimedean hypotheses, "
            "atom extraction, or any result for data not supplied to this finite exact checker"
        ),
    }


def replay() -> int:
    accepted = json.loads((PACKAGE / "examples" / "robust-pmi-flat-positive.json").read_text(encoding="utf-8"))
    rejected = json.loads((PACKAGE / "examples" / "robust-pmi-flat-rejected.json").read_text(encoding="utf-8"))
    if certificate(accepted)["status"] != "verified-flatness-and-exact-relaxation":
        raise AssertionError("positive fixture did not certify exact relaxation")
    try:
        certificate(rejected)
    except ValueError as error:
        if "flat extension fails" not in str(error):
            raise
    else:
        raise AssertionError("non-flat fixture unexpectedly verified")
    print(json.dumps({"status": "self-test-passed", "positive": "robust-pmi-flat-positive.json", "rejected": "robust-pmi-flat-rejected.json"}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, help="exact finite certificate JSON")
    parser.add_argument("--self-test", action="store_true", help="replay positive and rejection fixtures")
    args = parser.parse_args()
    if args.self_test:
        if args.input is not None:
            parser.error("--self-test takes no input file")
        return replay()
    if args.input is None:
        parser.error("an input JSON file is required unless --self-test is used")
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("top-level JSON must be an object")
        print(json.dumps(certificate(payload), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
