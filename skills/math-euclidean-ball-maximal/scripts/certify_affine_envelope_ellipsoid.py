#!/usr/bin/env python3
"""Certify an exact common quadratic difference bound for a finite affine envelope.

For ``g(u)=max_i(a_i.u+b_i)`` (or the corresponding minimum), this checks
``H-a_i a_i^T >= 0`` over the rationals for every supplied affine row.  Those
finite conditions imply a global graph-difference inequality, not weak type.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from certify_ball_common_line_frame import Q, dot, psd_schur_certificate, render, rational, vector


def matrix(value: Any, dimension: int, name: str) -> list[list[Q]]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must have exactly {dimension} rows")
    result = [list(vector(row, dimension, f"{name}[{index}]")) for index, row in enumerate(value)]
    for row in range(dimension):
        for column in range(row + 1, dimension):
            if result[row][column] != result[column][row]:
                raise ValueError(f"{name} must be symmetric; entries [{row}][{column}] and [{column}][{row}] differ")
    return result


def outer(value: tuple[Q, ...]) -> list[list[Q]]:
    return [[left * right for right in value] for left in value]


def subtract_matrices(left: list[list[Q]], right: list[list[Q]]) -> list[list[Q]]:
    return [[entry - right[row][column] for column, entry in enumerate(line)] for row, line in enumerate(left)]


def quadratic(matrix_value: list[list[Q]], direction: tuple[Q, ...]) -> Q:
    return sum((direction[row] * matrix_value[row][column] * direction[column]
                for row in range(len(direction)) for column in range(len(direction))), Q(0))


def difference(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def envelope_value(pieces: list[dict[str, Any]], point: tuple[Q, ...], envelope: str) -> tuple[Q, list[str]]:
    values = [(dot(piece["slope"], point) + piece["intercept"], piece["id"]) for piece in pieces]
    value = max(item[0] for item in values) if envelope == "max" else min(item[0] for item in values)
    return value, [identifier for candidate, identifier in values if candidate == value]


def claimed_active(value: Any, active: list[str], name: str) -> bool:
    if value is None:
        return True
    if not isinstance(value, str) or not value:
        raise ValueError(f"{name} must be a nonempty piece id when supplied")
    return value in active


def parse_affine_envelope(data: dict[str, Any]) -> tuple[int, str, list[dict[str, Any]], list[list[Q]]]:
    """Parse the public affine-envelope contract into exact rational data.

    This is intentionally exported for graph-transfer certificates that need
    to evaluate the same envelope without reimplementing its JSON parser.
    """
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    dimension = data.get("dimension")
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    envelope = data.get("envelope")
    if envelope not in {"max", "min"}:
        raise ValueError("envelope must be exactly 'max' or 'min'")
    raw_pieces = data.get("affine_pieces")
    if not isinstance(raw_pieces, list) or not raw_pieces:
        raise ValueError("affine_pieces must be a nonempty list")
    pieces: list[dict[str, Any]] = []
    identifiers: set[str] = set()
    for index, raw_piece in enumerate(raw_pieces):
        if not isinstance(raw_piece, dict):
            raise ValueError(f"affine_pieces[{index}] must be an object")
        identifier = raw_piece.get("id")
        if not isinstance(identifier, str) or not identifier:
            raise ValueError(f"affine_pieces[{index}].id must be a nonempty string")
        if identifier in identifiers:
            raise ValueError("affine piece ids must be distinct")
        identifiers.add(identifier)
        pieces.append({"id": identifier,
                       "slope": vector(raw_piece.get("slope"), dimension, f"affine_pieces[{index}].slope"),
                       "intercept": rational(raw_piece.get("intercept"), f"affine_pieces[{index}].intercept")})
    hessian = matrix(data.get("ellipsoid_matrix"), dimension, "ellipsoid_matrix")
    return dimension, envelope, pieces, hessian


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    dimension, envelope, pieces, hessian = parse_affine_envelope(data)
    trace = sum((hessian[index][index] for index in range(dimension)), Q(0))
    proposed_trace_cap = data.get("claimed_trace_cap")
    trace_cap_holds = True
    if proposed_trace_cap is not None:
        proposed_trace_cap = rational(proposed_trace_cap, "claimed_trace_cap")
        trace_cap_holds = trace <= proposed_trace_cap

    residuals = []
    for piece in pieces:
        residual = subtract_matrices(hessian, outer(piece["slope"]))
        psd = psd_schur_certificate(residual)
        residuals.append({"id": piece["id"], "slope": piece["slope"], "intercept": piece["intercept"],
                          "h_minus_slope_outer_product": residual, "schur_psd_certificate": psd,
                          "residual_is_positive_semidefinite": psd["is_psd"]})
    residuals_hold = all(item["residual_is_positive_semidefinite"] for item in residuals)

    raw_samples = data.get("sample_pairs", [])
    if not isinstance(raw_samples, list):
        raise ValueError("sample_pairs must be a list when supplied")
    samples = []
    for index, raw_sample in enumerate(raw_samples):
        if not isinstance(raw_sample, dict):
            raise ValueError(f"sample_pairs[{index}] must be an object")
        left = vector(raw_sample.get("left"), dimension, f"sample_pairs[{index}].left")
        right = vector(raw_sample.get("right"), dimension, f"sample_pairs[{index}].right")
        left_value, left_active = envelope_value(pieces, left, envelope)
        right_value, right_active = envelope_value(pieces, right, envelope)
        left_claim_holds = claimed_active(raw_sample.get("claimed_left_active_piece"), left_active, f"sample_pairs[{index}].claimed_left_active_piece")
        right_claim_holds = claimed_active(raw_sample.get("claimed_right_active_piece"), right_active, f"sample_pairs[{index}].claimed_right_active_piece")
        displacement = difference(left, right)
        gap_squared = (left_value - right_value) ** 2
        ellipsoid_quadratic = quadratic(hessian, displacement)
        samples.append({"sample_index": index, "left": left, "right": right, "left_value": left_value,
                        "right_value": right_value, "left_active_piece_ids": left_active,
                        "right_active_piece_ids": right_active,
                        "claimed_left_active_piece": raw_sample.get("claimed_left_active_piece", "not supplied"),
                        "claimed_right_active_piece": raw_sample.get("claimed_right_active_piece", "not supplied"),
                        "claimed_left_active_piece_holds": left_claim_holds,
                        "claimed_right_active_piece_holds": right_claim_holds,
                        "difference_squared": gap_squared, "ellipsoid_quadratic": ellipsoid_quadratic,
                        "finite_difference_bound_holds": gap_squared <= ellipsoid_quadratic})
    samples_hold = all(sample["finite_difference_bound_holds"] and sample["claimed_left_active_piece_holds"] and sample["claimed_right_active_piece_holds"] for sample in samples)
    accepted = residuals_hold and trace_cap_holds and samples_hold
    result = {
        "status": "accepted" if accepted else "rejected", "claim_verified": accepted,
        "scope": "An exact finite affine-envelope graph certificate. It proves the displayed common quadratic difference inequality for this explicit max/min envelope on all rational or real ambient points. It does not establish a continuum weak-type estimate, a maximal-operator bound, or a statement for an unspecified graph.",
        "dimension": dimension, "envelope": envelope, "affine_piece_count": len(pieces),
        "ellipsoid_matrix": hessian, "ellipsoid_trace": trace,
        "claimed_trace_cap": proposed_trace_cap if proposed_trace_cap is not None else "not supplied",
        "claimed_trace_cap_holds": trace_cap_holds, "piece_residuals": residuals,
        "all_piece_residuals_positive_semidefinite": residuals_hold, "finite_sample_checks": samples,
        "all_finite_sample_checks_hold": samples_hold,
        "certified_global_statement": "For every u,v in R^dimension, |g(u)-g(v)|^2 <= (u-v)^T H (u-v), where g is the supplied finite max/min affine envelope and H is ellipsoid_matrix.",
        "exact_psd_rule": "Each rational residual H-a_i a_i^T is checked by exact symmetric Schur complements. Positive pivots are removed by congruence; a zero-diagonal remaining block is PSD exactly when every remaining cross term is zero. Thus rank-deficient residuals are allowed.",
        "proof": "For max envelopes, g(u)-g(v) <= max_i a_i.(u-v), while the reversed difference gives g(v)-g(u) <= max_i -a_i.(u-v). Each residual PSD gives |a_i.d|^2 <= d^T H d, so both one-sided differences have absolute value at most sqrt(d^T H d). For min envelopes apply the max argument to -g; the slope outer products are unchanged.",
        "not_certified": "Finite samples illustrate the claim but are not its proof; the all-piece residual test is the proof gate. No integration, covering argument, or weak (1,1) conclusion is included."}
    return render(result), 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input must be a JSON object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    names = ("affine-envelope-ellipsoid-max.json", "affine-envelope-ellipsoid-min.json",
             "affine-envelope-ellipsoid-residual-rejected.json", "affine-envelope-ellipsoid-trace-rejected.json")
    results = [certify(read_case(examples / name)) for name in names]
    return {"status": "exact-rational-self-test", "exit_codes": [result[1] for result in results],
            "all_checks_passed": [result[1] for result in results] == [0, 0, 1, 1],
            "max_singular_residual": results[0][0]["piece_residuals"][0]["schur_psd_certificate"]["remaining_zero_coordinates"],
            "min_envelope": results[1][0]["envelope"],
            "residual_rejection_kind": results[2][0]["piece_residuals"][0]["schur_psd_certificate"]["failure"]["kind"]}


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
