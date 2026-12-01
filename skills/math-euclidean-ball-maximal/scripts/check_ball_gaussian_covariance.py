#!/usr/bin/env python3
"""Exactly validate rational Gaussian covariance data and optional spectral brackets.

This finite-data helper accepts a symmetric rational covariance matrix, proves
positive semidefiniteness with the shared exact Schur routine, and can certify
the supplied Loewner brackets ``lower*I <= Sigma <= upper*I``.  It does not
compute a ball-maximal level set or a weak-type constant.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from certify_ball_affine_support import rank
from certify_ball_common_line_frame import psd_schur_certificate


Q = Fraction


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def render(value: Any) -> Any:
    if isinstance(value, Q):
        return qtext(value)
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [render(item) for item in value]
    return value


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from exc


def matrix(value: Any, dimension: int) -> list[list[Q]]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError("covariance must have exactly dimension rows")
    result: list[list[Q]] = []
    for row_index, row in enumerate(value):
        if not isinstance(row, list) or len(row) != dimension:
            raise ValueError(f"covariance[{row_index}] must have exactly dimension entries")
        result.append([rational(entry, f"covariance[{row_index}][{column_index}]") for column_index, entry in enumerate(row)])
    if any(result[row][column] != result[column][row] for row in range(dimension) for column in range(row)):
        raise ValueError("covariance must be symmetric exactly")
    return result


def shift_identity(value: list[list[Q]], scalar: Q, sign: int) -> list[list[Q]]:
    """Return value + sign * scalar * I."""
    return [[entry + (sign * scalar if row == column else 0) for column, entry in enumerate(line)] for row, line in enumerate(value)]


def upper_identity_residual(value: list[list[Q]], upper: Q) -> list[list[Q]]:
    """Return upper * I - value."""
    return [[(upper if row == column else Q(0)) - entry for column, entry in enumerate(line)] for row, line in enumerate(value)]


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    dimension = data.get("dimension")
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    covariance = matrix(data.get("covariance"), dimension)
    covariance_psd = psd_schur_certificate(covariance)

    rank_value = rank([tuple(row) for row in covariance])
    claimed_rank = data.get("claimed_rank")
    if claimed_rank is not None and (isinstance(claimed_rank, bool) or not isinstance(claimed_rank, int) or not 0 <= claimed_rank <= dimension):
        raise ValueError("claimed_rank must be an integer in [0, dimension]")
    rank_holds = claimed_rank is None or claimed_rank == rank_value

    lower_raw, upper_raw = data.get("lower_spectral_bound"), data.get("upper_spectral_bound")
    if (lower_raw is None) != (upper_raw is None):
        raise ValueError("supply lower_spectral_bound and upper_spectral_bound together")
    bracket_holds = True
    bracket: dict[str, Any] | None = None
    if lower_raw is not None:
        lower, upper = rational(lower_raw, "lower_spectral_bound"), rational(upper_raw, "upper_spectral_bound")
        if lower < 0 or upper <= 0 or lower > upper:
            raise ValueError("spectral bounds must satisfy 0 <= lower <= upper and upper > 0")
        lower_certificate = psd_schur_certificate(shift_identity(covariance, lower, -1))
        upper_certificate = psd_schur_certificate(upper_identity_residual(covariance, upper))
        bracket_holds = lower_certificate["is_psd"] and upper_certificate["is_psd"]
        bracket = {
            "lower_spectral_bound": lower,
            "upper_spectral_bound": upper,
            "covariance_minus_lower_identity": lower_certificate,
            "upper_identity_minus_covariance": upper_certificate,
            "positive_definite_from_lower_bound": lower > 0 and lower_certificate["is_psd"],
            "condition_number_upper_from_bracket": upper / lower if lower > 0 and bracket_holds else None,
        }

    accepted = covariance_psd["is_psd"] and rank_holds and bracket_holds
    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": "Finite rational covariance data only. R294's analytic single-Gaussian theorem permits every real PSD covariance, including singular matrices; this helper merely validates exact examples and optional conditioning brackets.",
        "dimension": dimension,
        "covariance": covariance,
        "covariance_psd_certificate": covariance_psd,
        "covariance_rank": rank_value,
        "claimed_rank_verified": rank_holds,
        "spectral_bracket": bracket,
        "not_certified": "No Gaussian integral, all-radius ball-maximal estimate, numerical eigenvalue approximation, or universal weak-type constant is computed here.",
    }
    return render(result), 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input must be a JSON object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    names = ("ball-gaussian-covariance-positive.json", "ball-gaussian-covariance-singular.json", "ball-gaussian-covariance-rejected.json")
    results = [certify(read_case(examples / name)) for name in names]
    return {
        "status": "exact-rational-self-test",
        "exit_codes": [code for _, code in results],
        "all_checks_passed": [code for _, code in results] == [0, 0, 1],
        "positive_condition_upper": results[0][0]["spectral_bracket"]["condition_number_upper_from_bracket"],
        "singular_rank": results[1][0]["covariance_rank"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result, code = (self_test(), 0) if args.self_test else certify(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "input-rejected", "reason": str(exc)}, indent=2, sort_keys=True), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
