#!/usr/bin/env python3
"""Certify the exact finite-atomic R324 far-source-pair lower bound.

The checker verifies the hypothesis over every centre of a closed r/2-ball.
For a finite support, a maximum-mass r/2-ball is detected by the minimum
enclosing ball of the atoms it captures. Its centre is in the affine span of
an affinely independent subset of the active boundary set, of size at most
d+1, so enumerating those exact rational circumcentres is complete.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import itertools
import json
import re
import sys
from pathlib import Path
from typing import Any


RATIONAL = re.compile(r"[+-]?\d+(?:/\d+)?\Z")


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def rational(value: Any, name: str) -> Q:
    if not isinstance(value, str) or RATIONAL.fullmatch(value) is None:
        raise ValueError(f"{name} must be an exact integer or a/b string")
    try:
        return Q(value)
    except ZeroDivisionError as exc:
        raise ValueError(f"{name} has zero denominator") from exc


def vector_subtract(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right))


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((a * b for a, b in zip(left, right)), Q())


def squared_distance(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return dot(vector_subtract(left, right), vector_subtract(left, right))


def solve_square(matrix: list[list[Q]], target: list[Q]) -> list[Q] | None:
    """Solve a rational square linear system, returning None when singular."""
    size = len(matrix)
    rows = [row[:] + [value] for row, value in zip(matrix, target)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            return None
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [value / divisor for value in rows[column]]
        for row in range(size):
            if row == column:
                continue
            factor = rows[row][column]
            if factor:
                rows[row] = [value - factor * base for value, base in zip(rows[row], rows[column])]
    return [rows[row][-1] for row in range(size)]


def circumcentre(active: tuple[tuple[Q, ...], ...]) -> tuple[Q, ...] | None:
    """Return the affine circumcentre of an affinely independent active set."""
    if len(active) == 1:
        return active[0]
    base = active[0]
    vectors = [vector_subtract(point, base) for point in active[1:]]
    gram = [[dot(left, right) for right in vectors] for left in vectors]
    coefficients = solve_square(gram, [dot(vector, vector) / 2 for vector in vectors])
    if coefficients is None:
        return None
    return tuple(base[coordinate] + sum(
        (coefficient * vector[coordinate] for coefficient, vector in zip(coefficients, vectors)), Q()
    ) for coordinate in range(len(base)))


def parse(data: Any) -> tuple[list[str], list[tuple[Q, ...]], list[Q], Q, Q]:
    if not isinstance(data, dict) or set(data) != {"atoms", "radius", "t"}:
        raise ValueError("input must contain exactly atoms, radius, and t")
    radius = rational(data["radius"], "radius")
    threshold = rational(data["t"], "t")
    if radius <= 0:
        raise ValueError("radius must be positive")
    if not Q() < threshold < Q(1):
        raise ValueError("t must satisfy 0 < t < 1")
    if 2 * threshold * threshold >= 1:
        raise ValueError("R324 requires the strict condition t^2 < 1/2")
    raw_atoms = data["atoms"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    identifiers: list[str] = []
    points: list[tuple[Q, ...]] = []
    masses: list[Q] = []
    dimension: int | None = None
    seen_points: set[tuple[Q, ...]] = set()
    for index, raw_atom in enumerate(raw_atoms):
        if not isinstance(raw_atom, dict) or set(raw_atom) != {"id", "point", "mass"}:
            raise ValueError(f"atoms[{index}] must contain exactly id, point, mass")
        identifier = raw_atom["id"]
        if not isinstance(identifier, str) or not identifier or identifier in identifiers:
            raise ValueError(f"atoms[{index}].id must be a distinct nonempty string")
        raw_point = raw_atom["point"]
        if not isinstance(raw_point, list) or not raw_point:
            raise ValueError(f"atoms[{index}].point must be a nonempty coordinate list")
        point = tuple(rational(value, f"atoms[{index}].point[{coordinate}]")
                      for coordinate, value in enumerate(raw_point))
        if dimension is None:
            dimension = len(point)
        if len(point) != dimension:
            raise ValueError("all atom points must have the same dimension")
        if point in seen_points:
            raise ValueError("coincident atoms must be merged before this certificate")
        mass = rational(raw_atom["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        identifiers.append(identifier)
        points.append(point)
        masses.append(mass)
        seen_points.add(point)
    if sum(masses, Q()) != 1:
        raise ValueError("R324 input nu must have total mass exactly one")
    return identifiers, points, masses, radius, threshold


def maximum_half_ball_mass(
    points: list[tuple[Q, ...]], masses: list[Q], radius: Q
) -> tuple[int, Q, list[dict[str, Any]]]:
    """Compute max_c nu(closed B(c,r/2)) by all active MEB certificates."""
    dimension = len(points[0])
    half_radius_squared = radius * radius / 4
    best_mass = Q(-1)
    witnesses: list[dict[str, Any]] = []
    candidates = 0
    for count in range(1, min(dimension + 1, len(points)) + 1):
        for indices in itertools.combinations(range(len(points)), count):
            center = circumcentre(tuple(points[index] for index in indices))
            if center is None:
                continue
            candidates += 1
            captured = [index for index, point in enumerate(points)
                        if squared_distance(point, center) <= half_radius_squared]
            captured_mass = sum((masses[index] for index in captured), Q())
            witness = {"active_indices": list(indices), "captured_indices": captured, "center": center}
            if captured_mass > best_mass:
                best_mass = captured_mass
                witnesses = [witness]
            elif captured_mass == best_mass:
                witnesses.append(witness)
    return candidates, best_mass, witnesses


def least_m(threshold: Q) -> int:
    total = Q()
    for m in itertools.count(2):
        total += Q(m - 1, m)
        if total > 2 * (m - 1) * threshold * threshold:
            return m


def certify(data: Any) -> tuple[dict[str, Any], int]:
    identifiers, points, masses, radius, threshold = parse(data)
    candidates, maximum_mass, witnesses = maximum_half_ball_mass(points, masses, radius)
    m = least_m(threshold)
    lower_bound = Q(1, 32 * m)
    far_threshold_squared = threshold * threshold * radius * radius
    far_pairs = [(left, right) for left in range(len(points)) for right in range(len(points))
                 if squared_distance(points[left], points[right]) > far_threshold_squared]
    boundary_pair_count = sum(
        1 for left in range(len(points)) for right in range(len(points))
        if squared_distance(points[left], points[right]) == far_threshold_squared
    )
    beta = sum((masses[left] * masses[right] for left, right in far_pairs), Q())
    hypothesis_holds = maximum_mass <= Q(1, 2)
    lower_bound_holds = beta >= lower_bound
    status = "accepted" if hypothesis_holds and lower_bound_holds else (
        "hypothesis-failed" if not hypothesis_holds else "bound-failed"
    )
    result = {
        "status": status,
        "dimension": len(points[0]),
        "atom_count": len(points),
        "radius_r": show(radius),
        "t": show(threshold),
        "strict_t_squared_below_one_half": True,
        "minimal_m": m,
        "R324_far_pair_lower_bound": show(lower_bound),
        "maximum_closed_r_over_2_ball_mass": show(maximum_mass),
        "closed_half_ball_condition": "verified" if hypothesis_holds else "failed",
        "minimum_enclosing_ball_candidate_count": candidates,
        "maximum_mass_witnesses": [{
            "active_atoms": [identifiers[index] for index in witness["active_indices"]],
            "captured_atoms": [identifiers[index] for index in witness["captured_indices"]],
            "center": [show(value) for value in witness["center"]],
        } for witness in witnesses],
        "strict_far_pair_threshold_tr": show(threshold * radius),
        "strict_far_ordered_pair_count": len(far_pairs),
        "boundary_ordered_pair_count_excluded_from_far_pairs": boundary_pair_count,
        "far_pair_probability_beta": show(beta),
        "claimed_lower_bound_verified": hypothesis_holds and lower_bound_holds,
        "scope": (
            "Exact finite atomic verification of the R324 single-ball far-pair lemma. "
            "It does not bound the later cross-scale integral or prove a general Euclidean-ball weak-(1,1) estimate."
        ),
    }
    return result, 0 if hypothesis_holds and lower_bound_holds else 1


def read_case(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc


def self_test() -> dict[str, Any]:
    accepted, code = certify({
        "radius": "1", "t": "1/2",
        "atoms": [
            {"id": "a", "point": ["0", "0"], "mass": "1/3"},
            {"id": "b", "point": ["2", "0"], "mass": "1/3"},
            {"id": "c", "point": ["0", "2"], "mass": "1/3"},
        ],
    })
    boundary, boundary_code = certify({
        "radius": "2", "t": "1/2",
        "atoms": [
            {"id": "a", "point": ["0"], "mass": "1/4"},
            {"id": "b", "point": ["1"], "mass": "1/4"},
            {"id": "c", "point": ["4"], "mass": "1/4"},
            {"id": "d", "point": ["7"], "mass": "1/4"},
        ],
    })
    rejected, rejected_code = certify({
        "radius": "2", "t": "1/2",
        "atoms": [
            {"id": "a", "point": ["0"], "mass": "1/2"},
            {"id": "b", "point": ["1"], "mass": "1/2"},
        ],
    })
    passed = (
        code == 0 and accepted["far_pair_probability_beta"] == "2/3"
        and boundary_code == 0 and boundary["boundary_ordered_pair_count_excluded_from_far_pairs"] == 2
        and boundary["far_pair_probability_beta"] == "5/8"
        and rejected_code == 1 and rejected["maximum_closed_r_over_2_ball_mass"] == "1"
    )
    return {"status": "self-test", "all_checks_passed": passed, "accepted": accepted,
            "strict_boundary": boundary, "half_ball_hypothesis_failure": rejected}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        result, status = certify(read_case(arguments.input)) if arguments.input else (self_test(), 0)
    except (ArithmeticError, OSError, ValueError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    raise SystemExit(status if arguments.input else (0 if result["all_checks_passed"] else 1))


if __name__ == "__main__":
    main()
