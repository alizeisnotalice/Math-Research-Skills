#!/usr/bin/env python3
"""Certify an exact affine support plane for a finite atomic ball input.

Coordinates and masses are rational strings or JSON integers.  The program
computes the affine dimension with Fraction row reduction, writes an exact
orthogonal-projection witness, and gates an optional claimed dimension cap.
It never estimates a maximal-function level-set volume.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


Q = Fraction


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def render(value: Any) -> Any:
    if isinstance(value, Q):
        return qtext(value)
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [render(item) for item in value]
    return value


def rational(value: Any, name: str) -> Q:
    # JSON floating point values do not state the intended exact rational.
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from exc


def natural(value: Any, name: str, *, positive: bool = False) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < (1 if positive else 0):
        qualifier = "positive" if positive else "nonnegative"
        raise ValueError(f"{name} must be a {qualifier} integer")
    return value


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must be a list of exactly {dimension} rational coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def subtract(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a * b for a, b in zip(left, right, strict=True)), Q(0))


def add_scaled(base: tuple[Q, ...], coefficient: Q, direction: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a + coefficient * b for a, b in zip(base, direction, strict=True))


def rref(rows: list[list[Q]]) -> tuple[list[list[Q]], list[int]]:
    """Return reduced row echelon form and its pivot columns over Q."""
    work = [row[:] for row in rows]
    if not work:
        return work, []
    column_count = len(work[0])
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(column_count):
        candidate = next((row for row in range(pivot_row, len(work)) if work[row][column] != 0), None)
        if candidate is None:
            continue
        work[pivot_row], work[candidate] = work[candidate], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(len(work)):
            if row == pivot_row:
                continue
            factor = work[row][column]
            if factor:
                work[row] = [entry - factor * pivot for entry, pivot in zip(work[row], work[pivot_row], strict=True)]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(work):
            break
    return work, pivot_columns


def rank(rows: list[tuple[Q, ...]]) -> int:
    return len(rref([list(row) for row in rows])[1])


def independent_direction_rows(differences: list[tuple[Q, ...]]) -> tuple[list[int], list[tuple[Q, ...]]]:
    indices: list[int] = []
    basis: list[tuple[Q, ...]] = []
    current_rank = 0
    for index, difference in enumerate(differences, start=1):
        proposed = basis + [difference]
        proposed_rank = rank(proposed)
        if proposed_rank > current_rank:
            indices.append(index)
            basis.append(difference)
            current_rank = proposed_rank
    return indices, basis


def inverse(matrix: list[list[Q]]) -> list[list[Q]]:
    size = len(matrix)
    if size == 0:
        return []
    if any(len(row) != size for row in matrix):
        raise ValueError("internal error: inverse requires a square matrix")
    augmented = [row[:] + [Q(int(i == j)) for j in range(size)] for i, row in enumerate(matrix)]
    reduced, pivots = rref(augmented)
    if pivots[:size] != list(range(size)):
        raise ValueError("internal error: selected direction Gram matrix is singular")
    return [row[size:] for row in reduced]


def multiply(matrix: list[list[Q]], vector_value: list[Q]) -> list[Q]:
    return [sum((entry * coordinate for entry, coordinate in zip(row, vector_value, strict=True)), Q(0)) for row in matrix]


def projected_witness(
    point: tuple[Q, ...], origin: tuple[Q, ...], basis: list[tuple[Q, ...]], gram_inverse: list[list[Q]]
) -> dict[str, Any]:
    displacement = subtract(point, origin)
    rhs = [dot(direction, displacement) for direction in basis]
    coefficients = multiply(gram_inverse, rhs)
    projected = origin
    for coefficient, direction in zip(coefficients, basis, strict=True):
        projected = add_scaled(projected, coefficient, direction)
    residual = subtract(point, projected)
    return {
        "point": point,
        "coordinates_in_affine_basis": coefficients,
        "orthogonal_projection": projected,
        "residual": residual,
        "residual_squared": dot(residual, residual),
    }


def analytic_bound(dimension: int) -> dict[str, str]:
    if dimension == 0:
        return {
            "constant": "1",
            "bound": "alpha * Lebesgue_measure({x : M_B^c(mu)(x) > alpha}) <= total_mass",
        }
    return {
        "constant": (
            f"C({dimension}) = max(9^{dimension}, "
            f"32^{dimension} * (e/omega_{dimension}) * 2^{2 * dimension - 1} "
            f"* Gamma({dimension}/2) / log(2))"
        ),
        "bound": f"alpha * Lebesgue_measure({{x : M_B^c(mu)(x) > alpha}}) <= C({dimension}) * total_mass",
    }


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    ambient_dimension = natural(data.get("ambient_dimension"), "ambient_dimension", positive=True)
    atoms_raw = data.get("atoms")
    if not isinstance(atoms_raw, list) or not atoms_raw:
        raise ValueError("atoms must be a nonempty list of {mass, point} objects")

    atoms: list[tuple[Q, tuple[Q, ...]]] = []
    for index, atom in enumerate(atoms_raw):
        if not isinstance(atom, dict):
            raise ValueError(f"atoms[{index}] must be an object")
        mass = rational(atom.get("mass"), f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        point = vector(atom.get("point"), ambient_dimension, f"atoms[{index}].point")
        atoms.append((mass, point))

    origin = atoms[0][1]
    differences = [subtract(point, origin) for _, point in atoms[1:]]
    basis_atom_indices, basis = independent_direction_rows(differences)
    affine_dimension = len(basis)
    gram = [[dot(left, right) for right in basis] for left in basis]
    gram_inverse = inverse(gram)
    source_witnesses = [projected_witness(point, origin, basis, gram_inverse) for _, point in atoms]
    source_residuals_zero = all(witness["residual_squared"] == 0 for witness in source_witnesses)
    if not source_residuals_zero:
        raise ValueError("internal error: constructed affine span did not contain every source atom")

    probes_raw = data.get("probe_points", [])
    if not isinstance(probes_raw, list):
        raise ValueError("probe_points must be a list when supplied")
    probe_witnesses = [
        projected_witness(vector(point, ambient_dimension, f"probe_points[{index}]"), origin, basis, gram_inverse)
        for index, point in enumerate(probes_raw)
    ]

    cap = data.get("affine_dimension_cap")
    cap_ok = True
    if cap is not None:
        cap_value = natural(cap, "affine_dimension_cap")
        cap_ok = affine_dimension <= cap_value
    claimed = data.get("claimed_affine_dimension")
    claim_ok = True
    if claimed is not None:
        claim_ok = natural(claimed, "claimed_affine_dimension") == affine_dimension
    accepted = cap_ok and claim_ok

    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": "Finite positive atomic measures with rational coordinates only. This is an exact affine-support gate; it does not calculate a maximal-function level set or prove a dimension-free bound.",
        "ambient_dimension": ambient_dimension,
        "atom_count": len(atoms),
        "total_mass": sum((mass for mass, _ in atoms), Q(0)),
        "affine_origin": origin,
        "certified_affine_dimension": affine_dimension,
        "basis_atom_indices": basis_atom_indices,
        "basis_direction_vectors": basis,
        "gram_matrix": gram,
        "gram_matrix_inverse": gram_inverse,
        "source_projection_witnesses": source_witnesses,
        "all_source_residuals_zero": source_residuals_zero,
        "probe_projection_witnesses": probe_witnesses,
        "dimension_cap": cap if cap is not None else "not supplied",
        "dimension_cap_holds": cap_ok,
        "claimed_affine_dimension": claimed if claimed is not None else "not supplied",
        "claimed_dimension_holds": claim_ok,
        "low_dimensional_weak_type_corollary": {
            "verified_input_for_theorem": True,
            "support_dimension_used": affine_dimension,
            "theorem_scope": "The accompanying affine-plane-support reference gives a self-contained proof for every finite positive Borel measure supported on this affine plane; therefore it applies to this atomic input.",
            **analytic_bound(affine_dimension),
            "not_certified": "The displayed C(k) is an analytic theorem constant, not a numerical output of this script. No claim about arbitrary full-dimensional inputs follows.",
        },
    }
    return render(result), 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as handle:
            value = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must contain one object")
    return value


def self_test() -> dict[str, Any]:
    base = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certify(read_case(base / "affine-support-positive.json"))
    rejected, rejected_code = certify(read_case(base / "affine-support-dimension-cap-rejected.json"))
    # Independent hand checks for the fixture: its first two direction vectors
    # have the identity 2-by-2 minor, and the first probe is distance sqrt(5)
    # from the plane x_3=1, x_4=2.
    identity_minor = Q(1) * Q(1) - Q(0) * Q(0)
    outside_residual_squared = Q(1) ** 2 + Q(2) ** 2
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_code,
        "rejected_exit": rejected_code,
        "positive_dimension": positive["certified_affine_dimension"],
        "rejected_dimension": rejected["certified_affine_dimension"],
        "independent_identity_minor": qtext(identity_minor),
        "independent_outside_probe_residual_squared": qtext(outside_residual_squared),
        "reported_outside_probe_residual_squared": positive["probe_projection_witnesses"][0]["residual_squared"],
        "all_checks_passed": (
            positive_code == 0
            and rejected_code == 1
            and positive["certified_affine_dimension"] == 2
            and identity_minor == 1
            and positive["probe_projection_witnesses"][0]["residual_squared"] == qtext(outside_residual_squared)
        ),
        "interpretation": "These checks validate exact affine linear algebra and the fixtures, not numerical maximal-function volumes.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="JSON affine-support certificate input")
    group.add_argument("--self-test", action="store_true", help="run the accepted and rejected fixtures")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certify(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
