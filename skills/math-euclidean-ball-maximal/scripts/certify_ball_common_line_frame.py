#!/usr/bin/env python3
"""Certify finite rational support on concurrent lines and a Bessel cap.

For nonzero rational direction vectors ``v_i`` through a common rational
origin, the script checks finite atoms assigned to those lines and certifies
the rational Loewner inequality

    sum_i v_i v_i^T / <v_i,v_i> <= B I.

It is a finite geometric hypothesis checker.  It does not evaluate a
maximal operator or supply a weak-type estimate by itself.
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


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a * b for a, b in zip(left, right, strict=True)), Q(0))


def subtract(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def psd_schur_certificate(matrix: list[list[Q]]) -> dict[str, Any]:
    """Certify PSD in O(d^3) exact arithmetic through symmetric Schur steps.

    A positive diagonal pivot is removed by congruence with its Schur
    complement.  If all remaining diagonal entries vanish, PSD forces every
    remaining off-diagonal entry to vanish, as its two-coordinate quadratic
    form has both signs otherwise.
    """
    work = [row[:] for row in matrix]
    coordinates = list(range(len(work)))
    pivots: list[dict[str, Any]] = []
    while work:
        negative = next((index for index, value in enumerate(work) if value[index] < 0), None)
        if negative is not None:
            return {
                "is_psd": False,
                "failure": {"kind": "negative_diagonal", "coordinate": coordinates[negative], "quadratic_value": work[negative][negative]},
                "positive_pivots": pivots,
            }
        positive = next((index for index, value in enumerate(work) if value[index] > 0), None)
        if positive is None:
            for row in range(len(work)):
                for column in range(row + 1, len(work)):
                    if work[row][column] != 0:
                        return {
                            "is_psd": False,
                            "failure": {
                                "kind": "zero_diagonal_nonzero_cross",
                                "coordinates": [coordinates[row], coordinates[column]],
                                "cross_term": work[row][column],
                                "negative_quadratic_witness": ["1", "-1" if work[row][column] > 0 else "1"],
                            },
                            "positive_pivots": pivots,
                        }
            return {"is_psd": True, "positive_pivots": pivots, "remaining_zero_coordinates": coordinates}
        pivot = work[positive][positive]
        pivot_coordinate = coordinates[positive]
        remaining = [index for index in range(len(work)) if index != positive]
        pivots.append({"coordinate": pivot_coordinate, "pivot": pivot})
        work = [
            [work[row][column] - work[row][positive] * work[positive][column] / pivot for column in remaining]
            for row in remaining
        ]
        coordinates = [coordinates[index] for index in remaining]
    return {"is_psd": True, "positive_pivots": pivots, "remaining_zero_coordinates": []}


def scalar_on_line(point: tuple[Q, ...], origin: tuple[Q, ...], direction: tuple[Q, ...]) -> Q:
    displacement = subtract(point, origin)
    index = next((index for index, entry in enumerate(direction) if entry != 0), None)
    if index is None:
        raise ValueError("directions must be nonzero")
    scalar = displacement[index] / direction[index]
    if any(coordinate != scalar * entry for coordinate, entry in zip(displacement, direction, strict=True)):
        raise ValueError("an assigned atom does not lie on its declared common-point line")
    return scalar


def same_unoriented_line(left: tuple[Q, ...], right: tuple[Q, ...]) -> bool:
    pivot = next(index for index, value in enumerate(left) if value != 0)
    scale = right[pivot] / left[pivot]
    return all(other == scale * value for value, other in zip(left, right, strict=True))


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    dimension = data.get("dimension")
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    origin = vector(data.get("common_origin"), dimension, "common_origin")
    cap = rational(data.get("bessel_cap"), "bessel_cap")
    if cap <= 0:
        raise ValueError("bessel_cap must be positive")

    raw_lines = data.get("lines")
    if not isinstance(raw_lines, list) or not raw_lines:
        raise ValueError("lines must be a nonempty list")
    directions: list[tuple[Q, ...]] = []
    line_ids: set[str] = set()
    for index, line in enumerate(raw_lines):
        if not isinstance(line, dict) or not isinstance(line.get("id"), str) or not line["id"]:
            raise ValueError(f"lines[{index}] requires a nonempty string id")
        if line["id"] in line_ids:
            raise ValueError("line ids must be distinct")
        line_ids.add(line["id"])
        direction = vector(line.get("direction"), dimension, f"lines[{index}].direction")
        if dot(direction, direction) == 0:
            raise ValueError("directions must be nonzero")
        if any(same_unoriented_line(direction, older) for older in directions):
            raise ValueError("duplicate or reversed directions must be merged before certification")
        directions.append(direction)
    line_by_id = {line["id"]: direction for line, direction in zip(raw_lines, directions, strict=True)}

    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atom_witnesses = []
    total_mass = Q(0)
    for index, atom in enumerate(raw_atoms):
        if not isinstance(atom, dict) or atom.get("line") not in line_by_id:
            raise ValueError(f"atoms[{index}].line must name a declared line")
        mass = rational(atom.get("mass"), f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        point = vector(atom.get("point"), dimension, f"atoms[{index}].point")
        line = atom["line"]
        scalar = scalar_on_line(point, origin, line_by_id[line])
        total_mass += mass
        atom_witnesses.append({"atom_index": index, "line": line, "mass": mass, "point": point, "line_scalar": scalar})

    operator = [
        [sum((direction[row] * direction[column] / dot(direction, direction) for direction in directions), Q(0))
         for column in range(dimension)]
        for row in range(dimension)
    ]
    residual = [[(cap if row == column else Q(0)) - operator[row][column] for column in range(dimension)] for row in range(dimension)]
    psd_certificate = psd_schur_certificate(residual)
    cap_holds = psd_certificate["is_psd"]
    claimed = data.get("claimed_line_count")
    count_holds = claimed is None or (isinstance(claimed, int) and not isinstance(claimed, bool) and claimed == len(directions))
    accepted = cap_holds and count_holds
    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": "Finite positive atomic inputs with rational common-origin line data. This verifies only line support and a finite Bessel cap. It does not prove a maximal-function inequality.",
        "dimension": dimension,
        "common_origin": origin,
        "line_count": len(directions),
        "total_mass": total_mass,
        "line_directions": directions,
        "atom_line_witnesses": atom_witnesses,
        "frame_operator_sum_u_u_transpose": operator,
        "bessel_cap": cap,
        "cap_minus_frame_operator": residual,
        "schur_psd_certificate": psd_certificate,
        "residual_is_positive_semidefinite": cap_holds,
        "claimed_line_count_verified": count_holds,
        "exact_psd_rule": "Exact symmetric Schur complements preserve positive semidefiniteness at positive pivots. A zero-diagonal residual block is PSD exactly when its off-diagonal entries vanish.",
        "not_certified": "No spherical integration, level-set estimate, nonatomic extension, or dimension-free endpoint conclusion is included.",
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
    names = ("common-line-frame-nonorthogonal.json", "common-line-frame-equality.json", "common-line-frame-cap-rejected.json", "common-line-frame-ambient-9.json")
    results = [certify(read_case(examples / name)) for name in names]
    return {
        "status": "exact-rational-self-test",
        "exit_codes": [result[1] for result in results],
        "all_checks_passed": [result[1] for result in results] == [0, 0, 1, 0],
        "equality_residual_zero": results[1][0]["cap_minus_frame_operator"] == [["0", "0"], ["0", "0"]],
        "nonorthogonal_off_diagonal": results[0][0]["frame_operator_sum_u_u_transpose"][0][1],
        "ambient_nine_line_count": results[3][0]["line_count"],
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
