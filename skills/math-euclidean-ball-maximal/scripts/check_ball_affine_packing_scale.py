#!/usr/bin/env python3
"""Certify the exact R291 dyadic all-scale affine-packing geometry.

The input fixes an ambient dimension d, an affine-dimension cap p<d, and
optionally an exact ratio_cap b with p/d <= b < 1.  It computes the
deliberately conservative reusable choice

    j = ceil((1 + 4 b)/(1-b)),  lambda = 2**(-j),  H = j+1.

For every actual affine rank k <= p, the R291 old-source packing term is at
most (1+12/lambda)**k * (2*lambda)**d.  This checker evaluates the finite-d
rational upper bound with k replaced by p.  Optional rational atoms certify
the affine-rank hypothesis exactly.  It does not evaluate a ball maximal
function or supply a numerical value of the analytic constant C_b.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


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


def integer(value: Any, name: str, *, positive: bool = False) -> int:
    lower = 1 if positive else 0
    if isinstance(value, bool) or not isinstance(value, int) or value < lower:
        adjective = "positive" if positive else "nonnegative"
        raise ValueError(f"{name} must be a {adjective} integer")
    return value


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from exc


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must be a list of exactly {dimension} rational coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def rref(rows: list[list[Q]]) -> tuple[list[list[Q]], list[int]]:
    work = [row[:] for row in rows]
    if not work:
        return work, []
    pivots: list[int] = []
    pivot_row = 0
    for column in range(len(work[0])):
        candidate = next((index for index in range(pivot_row, len(work)) if work[index][column]), None)
        if candidate is None:
            continue
        work[pivot_row], work[candidate] = work[candidate], work[pivot_row]
        divisor = work[pivot_row][column]
        work[pivot_row] = [entry / divisor for entry in work[pivot_row]]
        for index, row in enumerate(work):
            if index == pivot_row or not row[column]:
                continue
            factor = row[column]
            work[index] = [entry - factor * pivot for entry, pivot in zip(row, work[pivot_row], strict=True)]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(work):
            break
    return work, pivots


def independent_rows(rows: list[tuple[Q, ...]]) -> tuple[list[int], list[tuple[Q, ...]]]:
    chosen_indices: list[int] = []
    basis: list[tuple[Q, ...]] = []
    for index, row in enumerate(rows, start=1):
        if len(rref([list(candidate) for candidate in [*basis, row]])[1]) > len(basis):
            chosen_indices.append(index)
            basis.append(row)
    return chosen_indices, basis


def ceil_division(numerator: int, denominator: int) -> int:
    return (numerator + denominator - 1) // denominator


def read_atoms(value: Any, dimension: int) -> list[tuple[Q, tuple[Q, ...]]]:
    if not isinstance(value, list) or not value:
        raise ValueError("atoms must be a nonempty list when supplied")
    atoms: list[tuple[Q, tuple[Q, ...]]] = []
    for index, item in enumerate(value):
        if not isinstance(item, dict) or set(item) != {"mass", "point"}:
            raise ValueError(f"atoms[{index}] must contain exactly mass and point")
        mass = rational(item["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        atoms.append((mass, vector(item["point"], dimension, f"atoms[{index}].point")))
    return atoms


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    allowed = {"ambient_dimension", "affine_dimension_bound", "ratio_cap", "atoms"}
    unexpected = set(data) - allowed
    if unexpected:
        raise ValueError(f"unexpected input field(s): {', '.join(sorted(unexpected))}")
    d = integer(data.get("ambient_dimension"), "ambient_dimension", positive=True)
    p = integer(data.get("affine_dimension_bound"), "affine_dimension_bound")
    if p >= d:
        raise ValueError("affine_dimension_bound must be strictly less than ambient_dimension (positive codimension)")

    actual_ratio = Q(p, d)
    ratio_cap = rational(data["ratio_cap"], "ratio_cap") if "ratio_cap" in data else actual_ratio
    if not 0 <= ratio_cap < 1:
        raise ValueError("ratio_cap must lie in [0, 1)")
    if actual_ratio > ratio_cap:
        raise ValueError("affine_dimension_bound / ambient_dimension must not exceed ratio_cap")

    # For b=a/c, this is exactly ceil((c+4a)/(c-a)).  If ratio_cap is
    # omitted, b=p/d and this reduces to ceil((d+4p)/(d-p)).
    j = ceil_division(ratio_cap.denominator + 4 * ratio_cap.numerator, ratio_cap.denominator - ratio_cap.numerator)
    lam = Q(1, 2**j)
    modulus = j + 1
    cover_count_upper = (1 + 12 * 2**j) ** p
    observer_expansion = (2 * lam) ** d
    exact_budget = cover_count_upper * observer_expansion
    coarse_budget = Q(2 ** (d + 4 * p), 2 ** (j * (d - p)))
    ratio_cap_margin = j * (1 - ratio_cap) - (1 + 4 * ratio_cap)
    if not (exact_budget <= coarse_budget <= 1):
        raise ValueError("internal dyadic packing inequality failed")

    result: dict[str, Any] = {
        "status": "accepted",
        "scope": (
            "Exact finite-d geometry for the R291 affine positive-codimension all-scale grouping. "
            "It applies after a measure is known to be supported on an affine plane of dimension at most "
            "affine_dimension_bound."
        ),
        "ambient_dimension": d,
        "affine_dimension_bound": p,
        "actual_dimension_ratio": actual_ratio,
        "ratio_cap_b": ratio_cap,
        "ratio_cap_mode": "explicit" if "ratio_cap" in data else "derived from affine_dimension_bound / ambient_dimension",
        "positive_codimension": d - p,
        "dyadic_exponent_j": j,
        "lambda": lam,
        "dyadic_scale_modulus_H": modulus,
        "same_class_smaller_radius_condition": f"2^(1-H) = {qtext(lam)} = lambda",
        "packing_cover_count_upper": cover_count_upper,
        "observer_expansion_ratio": observer_expansion,
        "exact_old_source_volume_ratio_upper": exact_budget,
        "coarse_old_source_volume_ratio_upper": coarse_budget,
        "all_scale_condition": "2*lambda*(1+12/lambda)^b <= 1",
        "all_scale_condition_certified": True,
        "ratio_cap_exponent_margin": ratio_cap_margin,
        "finite_size_certificate": (
            "1+12*2^j < 16*2^j.  If p>0 the exact packing ratio is strictly below "
            "2^(d+4p-j(d-p)); if p=0 it equals that coarse ratio 2^(d*(1-j)).  "
            "The latter exponent is at most d*(1+4*b-j*(1-b)) <= 0."
        ),
        "theorem_consequence": (
            "R291 combines this no-growth old-source geometry with its single-band Gaussian transport estimate. "
            "For each fixed b<1 its all-scale weak-type constant is finite and may be taken schematically as "
            "H times a b-dependent one-band/overlap constant; this script does not compute that analytic constant."
        ),
        "not_certified": (
            "No maximal-function level-set volume, arbitrary-support theorem, or b-uniform constant is computed. "
            "If atoms are omitted, the affine support/rank hypothesis is a supplied condition rather than an independently checked fact."
        ),
    }
    if "atoms" not in data:
        result["rank_mode"] = "not supplied; conditional on an affine support of dimension at most p"
        return render(result), 0

    atoms = read_atoms(data["atoms"], d)
    origin = atoms[0][1]
    differences = [tuple(x - y for x, y in zip(point, origin, strict=True)) for _, point in atoms[1:]]
    indices, basis = independent_rows(differences)
    rank = len(basis)
    rank_ok = rank <= p
    result.update({
        "rank_mode": "exact rational row reduction on supplied finite atoms",
        "atom_count": len(atoms),
        "total_mass": sum((mass for mass, _ in atoms), Q(0)),
        "affine_origin": origin,
        "certified_affine_rank": rank,
        "basis_atom_indices_after_origin": indices,
        "basis_displacements": basis,
        "rank_bound_holds": rank_ok,
    })
    if not rank_ok:
        result["status"] = "rejected"
        result["theorem_consequence"] = "The R291 affine-support hypothesis is not certified for these supplied atoms."
        return render(result), 1
    return render(result), 0


def load(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as stream:
            value = json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must contain one object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    geometry, geometry_code = certify(load(examples / "ball-affine-packing-scale-positive.json"))
    rank_positive, rank_positive_code = certify(load(examples / "ball-affine-packing-scale-rank-positive.json"))
    rank_rejected, rank_rejected_code = certify(load(examples / "ball-affine-packing-scale-rank-rejected.json"))
    expected_geometry_ratio = Q((1 + 12 * 2**16) ** 6, 2 ** (15 * 8))
    return {
        "status": "exact-rational-self-test",
        "geometry_exit": geometry_code,
        "rank_positive_exit": rank_positive_code,
        "rank_rejected_exit": rank_rejected_code,
        "geometry_j": geometry["dyadic_exponent_j"],
        "geometry_H": geometry["dyadic_scale_modulus_H"],
        "geometry_exact_ratio": geometry["exact_old_source_volume_ratio_upper"],
        "expected_geometry_exact_ratio": qtext(expected_geometry_ratio),
        "rank_positive_rank": rank_positive["certified_affine_rank"],
        "rank_rejected_rank": rank_rejected["certified_affine_rank"],
        "all_checks_passed": (
            geometry_code == 0
            and rank_positive_code == 0
            and rank_rejected_code == 1
            and geometry["dyadic_exponent_j"] == 16
            and geometry["dyadic_scale_modulus_H"] == 17
            and geometry["exact_old_source_volume_ratio_upper"] == qtext(expected_geometry_ratio)
            and rank_positive["dyadic_exponent_j"] == geometry["dyadic_exponent_j"]
            and rank_positive["dyadic_scale_modulus_H"] == geometry["dyadic_scale_modulus_H"]
            and rank_positive["certified_affine_rank"] == 6
            and rank_rejected["certified_affine_rank"] == 6
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="JSON affine packing-scale certificate input")
    group.add_argument("--self-test", action="store_true", help="run the three bundled exact fixtures")
    args = parser.parse_args()
    try:
        if args.self_test:
            result, exit_code = self_test(), 0
        else:
            result, exit_code = certify(load(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(exit_code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
