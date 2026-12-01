#!/usr/bin/env python3
"""Certify finite R232 affine-branch and common-coordinate support gates.

The script checks rational atomic inputs.  It exposes the finite constants in
the affine-branch proof and separately validates the common-coordinate sparse
support hypothesis.  It does not enumerate a maximal-function level set.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from math import factorial
from pathlib import Path
import sys
from typing import Any

from enclose_ball_far_direction_budget import (
    independent_rows,
    log_inverse_upper,
    positive_int,
    rational,
    show,
    sqrt_upper,
    subtract,
    vector,
)


def log_bounds(value: Q, terms: int) -> tuple[Q, Q]:
    """Directed bounds for log(value), using the positive atanh series."""
    if value <= 0:
        raise ValueError("logarithm input must be positive")
    if value == 1:
        return Q(0), Q(0)
    if value < 1:
        lower, upper = log_bounds(1 / value, terms)
        return -upper, -lower
    probability = 1 / value
    t = (1 - probability) / (1 + probability)
    lower = 2 * sum((t ** (2 * index + 1) / (2 * index + 1) for index in range(terms)), Q(0))
    return lower, log_inverse_upper(probability, terms)


def exp_negative_upper(value: Q, terms: int = 4) -> Q:
    """Rational upper bound for exp(-value), value nonnegative."""
    if value < 0:
        raise ValueError("negative exponential input")
    partial = sum((value**index / factorial(index) for index in range(terms + 1)), Q(0))
    return 1 / partial


def relative_entropy_lower(q: Q, b: Q, terms: int) -> Q:
    if not 0 < q < 1 or not 0 < b < 1:
        raise ValueError("relative-entropy parameters must be in (0,1)")
    first_lower, _ = log_bounds(q / b, terms)
    second_lower, _ = log_bounds((1 - q) / (1 - b), terms)
    return q * first_lower + (1 - q) * second_lower


def parse_atoms(raw: Any, n: int) -> list[tuple[Q, tuple[Q, ...]]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("atoms must be a nonempty list")
    masses: dict[tuple[Q, ...], Q] = {}
    for index, item in enumerate(raw):
        if not isinstance(item, dict) or set(item) != {"mass", "point"}:
            raise ValueError(f"atoms[{index}] must contain exactly mass and point")
        mass = rational(item["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        point = vector(item["point"], n, f"atoms[{index}].point")
        masses[point] = masses.get(point, Q(0)) + mass
    atoms = [(mass, point) for point, mass in masses.items()]
    if sum((mass for mass, _ in atoms), Q(0)) != 1:
        raise ValueError("atom masses must sum to one exactly")
    return atoms


def rank_of(points: list[tuple[Q, ...]]) -> tuple[int, list[int], list[tuple[Q, ...]]]:
    if not points:
        return 0, [], []
    indices, basis = independent_rows([subtract(point, points[0]) for point in points[1:]])
    return len(basis), indices, basis


def parse_common(data: dict[str, Any]) -> tuple[int, list[tuple[Q, tuple[Q, ...]]], int]:
    n = positive_int(data.get("ambient_dimension"), "ambient_dimension")
    terms = positive_int(data.get("log_series_terms", 24), "log_series_terms")
    if terms > 48:
        raise ValueError("log_series_terms must be at most 48 to keep the exact certificate portable")
    return n, parse_atoms(data.get("atoms"), n), terms


def branch_union(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    allowed = {"mode", "ambient_dimension", "atoms", "branches", "dimension_ratio_cap", "direction_ratio_cap", "branch_exponent_cap", "projection_cutoff", "radial_cutoff", "scale_window_lower", "log_series_terms", "root_bits"}
    if set(data) - allowed or data.get("mode") != "affine_branch_union":
        raise ValueError("unrecognized affine_branch_union input")
    n, atoms, terms = parse_common(data)
    q = rational(data.get("dimension_ratio_cap"), "dimension_ratio_cap")
    q_direction = rational(data.get("direction_ratio_cap"), "direction_ratio_cap")
    delta = rational(data.get("branch_exponent_cap"), "branch_exponent_cap")
    b = rational(data.get("projection_cutoff"), "projection_cutoff")
    rho = rational(data.get("radial_cutoff"), "radial_cutoff")
    tau = rational(data.get("scale_window_lower"), "scale_window_lower")
    bits = positive_int(data.get("root_bits", 96), "root_bits")
    if not 0 < q < q_direction < b < Q(1, 2) or delta < 0 or not 0 < rho < 1 or not 0 < tau < 1:
        raise ValueError("need 0 < dimension_ratio_cap < direction_ratio_cap < b < 1/2, nonnegative delta, and rho,tau in (0,1)")
    raw_branches = data.get("branches")
    if not isinstance(raw_branches, list) or not raw_branches:
        raise ValueError("branches must be a nonempty list")
    point_to_branch: dict[tuple[Q, ...], int] = {}
    branch_ranks: list[int] = []
    branch_points: list[list[tuple[Q, ...]]] = []
    for branch_index, item in enumerate(raw_branches):
        if not isinstance(item, dict) or set(item) != {"points"} or not isinstance(item["points"], list) or not item["points"]:
            raise ValueError(f"branches[{branch_index}] must contain a nonempty points list")
        points = [vector(value, n, f"branches[{branch_index}].points[{i}]") for i, value in enumerate(item["points"])]
        branch_points.append(points)
        rank, _, _ = rank_of(points)
        branch_ranks.append(rank)
        if Q(rank, n) > q:
            return show({"status": "rejected", "reason": "a supplied branch exceeds dimension_ratio_cap", "branch_index": branch_index, "branch_rank": rank, "dimension_ratio_cap": q}), 1
        for point in points:
            if point in point_to_branch:
                raise ValueError("assign each finite atom to exactly one branch")
            point_to_branch[point] = branch_index
    unassigned = [point for _, point in atoms if point not in point_to_branch]
    if unassigned:
        raise ValueError("every atom must occur in exactly one supplied branch")
    direction_ranks = [
        rank_of([subtract(point, source) for point in points])[0]
        for _, source in atoms for points in branch_points
    ]
    max_direction_rank = max(direction_ranks, default=0)
    if Q(max_direction_rank, n) > q_direction:
        return show({"status": "rejected", "reason": "a source-to-branch direction space exceeds direction_ratio_cap", "max_direction_rank": max_direction_rank, "direction_ratio_cap": q_direction}), 1
    branch_count = len(raw_branches)
    _, log_m_upper = log_bounds(Q(branch_count), terms)
    if log_m_upper > delta * n:
        return show({"status": "rejected", "reason": "branch count exceeds the claimed exp(delta*n) cap", "branch_count": branch_count, "log_branch_count_upper": log_m_upper, "branch_exponent_cap": delta}), 1
    kl_lower = relative_entropy_lower(q_direction, b, terms)
    if not delta < kl_lower / 2:
        return show({"status": "rejected", "reason": "the certified relative-entropy gap does not dominate branch_exponent_cap", "kl_lower": kl_lower, "branch_exponent_cap": delta}), 1
    # This is the direct logarithmic verification of tau < exp(-1/100-delta)(1+4/eta)^(-q)-eta,
    # with eta chosen as tau/2.  It keeps the certificate finite and avoids a floating exp call.
    eta = tau / 2
    _, log_lattice_upper = log_bounds(1 + Q(4, 1) / eta, terms)
    _, log_tau_eta_upper = log_bounds(tau + eta, terms)
    scale_sum_upper = log_tau_eta_upper + Q(1, 100) + delta + q * log_lattice_upper
    if scale_sum_upper >= 0:
        return show({"status": "rejected", "reason": "the supplied scale_window_lower is not certified by the R232 branch cover bound", "scale_log_sum_upper": scale_sum_upper}), 1
    sqrt_b = sqrt_upper(b, bits)
    sqrt_complement = sqrt_upper(1 - rho * rho * (1 - b), bits)
    contraction = max(Q(0), ((sqrt_b + sqrt_complement) ** 2 - 1) / (rho * rho))
    if contraction >= 1:
        return show({"status": "rejected", "reason": "cutoffs do not give a strict repeated-direction contraction", "repetition_factor_upper": contraction}), 1
    log_tau_inverse = log_inverse_upper(tau, terms)
    if contraction <= tau:
        multiplicity = 1
    else:
        multiplicity = -(-log_tau_inverse // (1 - contraction))
    tail = min(Q(1), branch_count * exp_negative_upper(n * kl_lower / 2))
    inner = rho ** n
    exception = min(Q(1), inner + tail)
    epsilon = exp_negative_upper(Q(n, 100))
    ratio = (multiplicity + exception * (1 + n * log_tau_inverse)) / (1 - epsilon)
    return show({
        "status": "accepted",
        "scope": "Finite rational atomic probability input assigned to an explicitly supplied union of affine branches. The R232 proof transfers the theorem to arbitrary finite positive Borel measures whose full support is contained in such a union.",
        "ambient_dimension": n,
        "atom_count": len(atoms),
        "branch_count": branch_count,
        "branch_ranks": branch_ranks,
        "max_source_to_branch_direction_rank": max_direction_rank,
        "dimension_ratio_cap": q,
        "direction_ratio_cap": q_direction,
        "branch_exponent_cap": delta,
        "relative_entropy_lower": kl_lower,
        "scale_window_lower": tau,
        "scale_log_sum_upper": scale_sum_upper,
        "projection_cutoff": b,
        "radial_cutoff": rho,
        "repetition_factor_upper": contraction,
        "radial_multiplicity_upper": multiplicity,
        "exceptional_direction_upper": exception,
        "weak_type_ratio_upper": ratio,
        "not_certified": "The displayed finite constant does not prove a dimension-free endpoint for supports outside the declared affine-branch union.",
    }), 0


def coordinate_sparse(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    allowed = {"mode", "ambient_dimension", "atoms", "log_series_terms"}
    if set(data) - allowed or data.get("mode") != "coordinate_sparse":
        raise ValueError("unrecognized coordinate_sparse input")
    n, atoms, _ = parse_common(data)
    cap = (9 * n) // 100
    counts = [sum(coordinate != 0 for coordinate in point) for _, point in atoms]
    if any(count > cap for count in counts):
        return show({"status": "rejected", "reason": "an atom exceeds the floor(9n/100) coordinate-support cap", "coordinate_support_counts": counts, "cap": cap}), 1
    # The source's rational check works uniformly in n after raising the scale formula to n.
    source_check = (Q(1, 4) + Q(1, 16)) ** 100 * 2 ** 100 * 65 ** 9 < Q(99, 100) ** 100
    if not source_check:
        raise RuntimeError("stored R232 sparse scale inequality failed")
    return show({
        "status": "accepted",
        "scope": "Finite rational atomic probability input in one declared orthogonal coordinate system. The R232 sparse-support theorem applies to arbitrary finite positive Borel measures satisfying this coordinate sparsity condition.",
        "ambient_dimension": n,
        "atom_count": len(atoms),
        "coordinate_support_cap": cap,
        "coordinate_support_counts": counts,
        "scale_window_lower": Q(1, 4),
        "source_scale_check": "(1/4+1/16)^100*2^100*65^9 < (99/100)^100",
        "theorem_consequence": "R232 supplies an absolute dimension-uniform weak-type constant from the Gaussian sparse-chord argument. This finite checker certifies its input hypothesis and scale inequality, not a numerical value of that analytic constant.",
        "not_certified": "Changing the coordinate system per point or using merely a small global affine rank does not establish this common-coordinate sparse-support condition.",
    }), 0


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    modes = {"affine_branch_union": branch_union, "coordinate_sparse": coordinate_sparse}
    mode = data.get("mode")
    if mode not in modes:
        raise ValueError("mode must be affine_branch_union or coordinate_sparse")
    return modes[mode](data)


def read_case(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted, accepted_code = certify(read_case(examples / "affine-union-accepted.json"))
    sparse, sparse_code = certify(read_case(examples / "affine-union-sparse.json"))
    rejected, rejected_code = certify(read_case(examples / "affine-union-rejected.json"))
    return {
        "status": "self-test",
        "accepted_exit": accepted_code,
        "sparse_exit": sparse_code,
        "rejected_exit": rejected_code,
        "branch_ratio_is_finite": Q(accepted["weak_type_ratio_upper"]) > 1,
        "sparse_scale_window": sparse["scale_window_lower"],
        "all_checks_passed": accepted_code == sparse_code == 0 and rejected_code == 1,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result, code = certify(read_case(args.input)) if args.input else (self_test(), 0)
        print(json.dumps(result, indent=2, sort_keys=True))
        if code or (args.self_test and not result["all_checks_passed"]):
            raise SystemExit(code or 1)
    except (ArithmeticError, OSError, ValueError) as error:
        print(json.dumps({"status": "invalid-input", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
