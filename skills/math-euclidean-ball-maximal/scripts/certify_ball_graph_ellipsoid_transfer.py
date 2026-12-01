#!/usr/bin/env python3
"""Exact same-radius transfer for finitely many points on a graph.

For a graph ``(x,g(x))`` satisfying
``(g(u)-g(y))^2 <= (u-y)^T H (u-y)``, the certificate checks the exact
contraction

 ``(u-y)^T (I-lambda H)(u-y) + s^2 (z-g(u))^2``

where ``s^2=lambda/(1+lambda)``.  The input is deliberately finite: it
checks the displayed envelope only at the query--atom pairs supplied.  A
global graph-envelope verifier may be used to establish that hypothesis
separately; this program does not infer it from a finite sample.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from certify_ball_common_line_frame import psd_schur_certificate
from certify_affine_envelope_ellipsoid import certify as certify_affine_envelope
from certify_affine_envelope_ellipsoid import envelope_value
from certify_affine_envelope_ellipsoid import parse_affine_envelope


Q = Fraction
REQUIRED_FIELDS = ("base_dimension", "lambda", "H", "query", "radius", "atoms")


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


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must contain exactly {dimension} rational coordinates")
    return tuple(rational(item, f"{name}[{index}]") for index, item in enumerate(value))


def matrix(value: Any, dimension: int, name: str) -> list[list[Q]]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must contain {dimension} rows")
    answer = [list(vector(row, dimension, f"{name}[{index}]")) for index, row in enumerate(value)]
    if any(answer[row][column] != answer[column][row] for row in range(dimension) for column in range(dimension)):
        raise ValueError(f"{name} must be symmetric")
    return answer


def subtract(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a * b for a, b in zip(left, right, strict=True)), Q(0))


def quadratic(form: list[list[Q]], point: tuple[Q, ...]) -> Q:
    return sum((point[row] * form[row][column] * point[column]
                for row in range(len(point)) for column in range(len(point))), Q(0))


def determinant(form: list[list[Q]]) -> Q:
    """Exact determinant by fraction-preserving Gaussian elimination."""
    work = [row[:] for row in form]
    sign = Q(1)
    answer = Q(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column] != 0), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign = -sign
        value = work[column][column]
        answer *= value
        for row in range(column + 1, len(work)):
            factor = work[row][column] / value
            for tail in range(column + 1, len(work)):
                work[row][tail] -= factor * work[column][tail]
    return sign * answer


def parse_graph_point(raw: Any, dimension: int, name: str, need_id: bool) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError(f"{name} must be an object")
    point = {
        "base": vector(raw.get("base"), dimension, f"{name}.base"),
        "graph_value": rational(raw.get("graph_value"), f"{name}.graph_value"),
    }
    if need_id:
        identifier = raw.get("id")
        if not isinstance(identifier, str) or not identifier:
            raise ValueError(f"{name}.id must be a nonempty string")
        point["id"] = identifier
        mass = rational(raw.get("mass"), f"{name}.mass")
        if mass <= 0:
            raise ValueError(f"{name}.mass must be positive")
        point["mass"] = mass
    return point


def strict_pd(certificate: dict[str, Any], dimension: int) -> bool:
    return (certificate["is_psd"]
            and len(certificate.get("positive_pivots", [])) == dimension
            and certificate.get("remaining_zero_coordinates", []) == [])


def verify_affine_wrapper(raw: Any, dimension: int, hessian: list[list[Q]], query: dict[str, Any], atoms: list[dict[str, Any]]) -> dict[str, Any]:
    """Delegate the all-piece proof to the public affine-envelope API."""
    if not isinstance(raw, dict):
        raise ValueError("affine_envelope must be an object when supplied")
    result, exit_code = certify_affine_envelope(raw)
    wrapper_dimension, envelope, pieces, wrapper_hessian = parse_affine_envelope(raw)
    if wrapper_dimension != dimension:
        raise ValueError("affine_envelope.dimension must equal base_dimension")
    if wrapper_hessian != hessian:
        raise ValueError("affine_envelope.ellipsoid_matrix must equal H")
    bindings = []
    for point in [dict(query, id="query"), *atoms]:
        value, active = envelope_value(pieces, point["base"], envelope)
        bindings.append({"id": point["id"], "envelope_value": value, "active_piece_ids": active,
                         "supplied_graph_value": point["graph_value"], "graph_value_matches_envelope": value == point["graph_value"]})
    return {"provided": True, "public_certificate": result, "public_exit_code": exit_code,
            "all_piece_psd_verified": exit_code == 0,
            "graph_value_bindings": bindings,
            "all_graph_values_match": all(item["graph_value_matches_envelope"] for item in bindings)}


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    missing = [field for field in REQUIRED_FIELDS if field not in data]
    if missing:
        raise ValueError("missing required field(s): " + ", ".join(missing))
    dimension = data["base_dimension"]
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("base_dimension must be a positive integer")
    lam = rational(data["lambda"], "lambda")
    if lam <= 0:
        raise ValueError("lambda must be positive")
    hessian = matrix(data["H"], dimension, "H")
    h_psd = psd_schur_certificate(hessian)
    query_raw = data["query"]
    if not isinstance(query_raw, dict):
        raise ValueError("query must be an object")
    query = parse_graph_point(query_raw, dimension, "query", False)
    query["height"] = rational(query_raw.get("height"), "query.height")
    radius = rational(data["radius"], "radius")
    if radius <= 0:
        raise ValueError("radius must be positive")
    raw_atoms = data["atoms"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms = [parse_graph_point(atom, dimension, f"atoms[{index}]", True) for index, atom in enumerate(raw_atoms)]
    if len({atom["id"] for atom in atoms}) != len(atoms):
        raise ValueError("atom ids must be distinct")
    affine_wrapper = (verify_affine_wrapper(data["affine_envelope"], dimension, hessian, query, atoms)
                      if "affine_envelope" in data else {"provided": False, "all_piece_psd_verified": True,
                                                          "all_graph_values_match": True,
                                                          "graph_value_bindings": []})

    metric = [[(Q(1) if row == column else Q(0)) - lam * hessian[row][column]
               for column in range(dimension)] for row in range(dimension)]
    metric_psd = psd_schur_certificate(metric)
    metric_strict_pd = strict_pd(metric_psd, dimension)
    det_metric = determinant(metric)
    s_squared = lam / (Q(1) + lam)
    inverse_jacobian_squared = ((Q(1) + lam) / (lam * det_metric)
                                 if det_metric > 0 else None)
    claimed_loss = data.get("claimed_squared_inverse_jacobian_cap")
    if claimed_loss is None:
        loss_budget_verified = True
        loss_cap = None
    else:
        loss_cap = rational(claimed_loss, "claimed_squared_inverse_jacobian_cap")
        if loss_cap <= 0:
            raise ValueError("claimed_squared_inverse_jacobian_cap must be positive")
        loss_budget_verified = inverse_jacobian_squared is not None and inverse_jacobian_squared <= loss_cap

    radius_squared = radius * radius
    pairs: list[dict[str, Any]] = []
    for atom in atoms:
        displacement = subtract(query["base"], atom["base"])
        graph_gap = atom["graph_value"] - query["graph_value"]
        envelope_upper = quadratic(hessian, displacement)
        envelope_holds = graph_gap * graph_gap <= envelope_upper
        source_vertical = query["height"] - atom["graph_value"]
        original_squared = dot(displacement, displacement) + source_vertical * source_vertical
        transferred_squared = quadratic(metric, displacement) + s_squared * (query["height"] - query["graph_value"]) ** 2
        identity_slack = (lam * (envelope_upper - graph_gap * graph_gap)
                          + (source_vertical - lam * graph_gap) ** 2 / (Q(1) + lam))
        captures_original = original_squared < radius_squared
        captures_transferred = transferred_squared < radius_squared
        pairs.append({
            "id": atom["id"],
            "mass": atom["mass"],
            "base_displacement": displacement,
            "graph_gap_g_y_minus_g_u": graph_gap,
            "envelope_rhs": envelope_upper,
            "envelope_verified": envelope_holds,
            "original_squared_distance": original_squared,
            "transferred_squared_distance": transferred_squared,
            "distance_difference_original_minus_transferred": original_squared - transferred_squared,
            "nonnegative_identity_lower_bound": identity_slack,
            "identity_verified": original_squared - transferred_squared == identity_slack,
            "original_strict_capture": captures_original,
            "transferred_strict_capture": captures_transferred,
        })
    pair_verified = all(item["envelope_verified"] and item["identity_verified"]
                        and item["original_strict_capture"] and item["transferred_strict_capture"]
                        for item in pairs)
    accepted = (h_psd["is_psd"] and metric_strict_pd and loss_budget_verified and pair_verified
                and affine_wrapper["all_piece_psd_verified"] and affine_wrapper["all_graph_values_match"])
    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": ("Finite rational query--atom graph pairs.  It transfers each supplied strict Euclidean-ball capture to the contracted same-radius metric. "
                  "It does not turn a finite sample into a global graph-envelope or a maximal-operator theorem."),
        "six_required_input_fields": list(REQUIRED_FIELDS),
        "base_dimension": dimension,
        "lambda": lam,
        "s_squared": s_squared,
        "H": hessian,
        "H_psd_certificate": h_psd,
        "I_minus_lambda_H": metric,
        "strict_pd_certificate": metric_psd,
        "I_minus_lambda_H_is_strictly_positive_definite": metric_strict_pd,
        "det_I_minus_lambda_H": det_metric,
        "inverse_jacobian_squared": inverse_jacobian_squared,
        "claimed_squared_inverse_jacobian_cap": loss_cap,
        "squared_loss_budget_verified": loss_budget_verified,
        "query": query,
        "affine_envelope_wrapper": affine_wrapper,
        "radius": radius,
        "radius_squared": radius_squared,
        "capture_witnesses": pairs,
        "finite_pair_transfer_verified": pair_verified,
        "exact_identity": ("d_Euclidean^2 - d_transferred^2 = lambda*(delta^T H delta - (g(y)-g(u))^2) "
                           "+ (z-g(y)-lambda*(g(y)-g(u)))^2/(1+lambda)."),
        "jacobian_rule": ("If D^T D=I-lambda H, then the plane-coordinate map has squared inverse Jacobian "
                          "1/(s^2 det(I-lambda H))=(1+lambda)/(lambda det(I-lambda H))."),
        "not_certified": ("No global envelope beyond supplied pairs unless the optional affine wrapper is accepted, no construction of a rational square root D, no measure-theoretic change of variables, and no weak-type bound."),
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
    positive, positive_code = certificate(read_case(examples / "ball-graph-ellipsoid-transfer-positive.json"))
    affine, affine_code = certificate(read_case(examples / "ball-graph-ellipsoid-transfer-affine-positive.json"))
    loss_bad, loss_bad_code = certificate(read_case(examples / "ball-graph-ellipsoid-transfer-loss-rejected.json"))
    pd_bad, pd_bad_code = certificate(read_case(examples / "ball-graph-ellipsoid-transfer-pd-rejected.json"))
    return {
        "status": "exact-rational-self-test",
        "exit_codes": [positive_code, affine_code, loss_bad_code, pd_bad_code],
        "all_checks_passed": [positive_code, affine_code, loss_bad_code, pd_bad_code] == [0, 0, 1, 1],
        "positive_det": positive["det_I_minus_lambda_H"],
        "positive_inverse_jacobian_squared": positive["inverse_jacobian_squared"],
        "affine_wrapper_global_bound": affine["affine_envelope_wrapper"]["all_piece_psd_verified"],
        "loss_rejection": loss_bad["squared_loss_budget_verified"],
        "pd_rejection": pd_bad["I_minus_lambda_H_is_strictly_positive_definite"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="six-required-field rational JSON input")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result, code = (self_test(), 0) if args.self_test else certificate(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "input-rejected", "reason": str(exc)}, indent=2, sort_keys=True), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
