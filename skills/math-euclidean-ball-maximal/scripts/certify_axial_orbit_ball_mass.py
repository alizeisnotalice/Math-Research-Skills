#!/usr/bin/env python3
"""Certify open-ball mass for a finite mixture of rotational orbits."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational, never a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be an exact rational") from exc


def coordinate_vector(value: Any, length: int, name: str) -> list[Q]:
    if not isinstance(value, list) or len(value) != length:
        raise ValueError(f"{name} must have exactly {length} exact rational coordinates")
    return [rational(item, name) for item in value]


def orbit_cap(transverse_dimension: int, radial_query: Q, radial_orbit: Q,
              axial_squared: Q, radius_squared: Q, cap_bits: int = 32) -> dict[str, Any]:
    """Give an exact contribution where possible and a safe lower bound otherwise."""
    fixed_squared = axial_squared + radial_query ** 2 + radial_orbit ** 2
    if radial_query == 0 or radial_orbit == 0:
        inside = fixed_squared < radius_squared
        return {"kind": "fixed-distance", "cutoff_squared_distance": show(fixed_squared),
                "strictly_inside": inside, "mass_fraction_lower": show(Q(1) if inside else Q()),
                "mass_fraction_upper": show(Q(1) if inside else Q()), "exact": True}
    threshold = (fixed_squared - radius_squared) / (2 * radial_query * radial_orbit)
    if transverse_dimension == 1:
        fraction = Q(sum(sign > threshold for sign in (-1, 1)), 2)
        return {"kind": "two-point-orbit", "cosine_threshold": show(threshold),
                "strict_inequality": "u_1 > cosine_threshold", "mass_fraction_lower": show(fraction),
                "mass_fraction_upper": show(fraction), "exact": True}
    if threshold <= -1 or threshold >= 1:
        fraction = Q(1) if threshold <= -1 else Q()
        return {"kind": "all-or-empty-sphere", "cosine_threshold": show(threshold),
                "strict_inequality": "u_1 > cosine_threshold", "mass_fraction_lower": show(fraction),
                "mass_fraction_upper": show(fraction), "exact": True}
    from spherical_cap_mass_interval import cap_mass_interval
    if transverse_dimension % 2 == 1:
        lower, upper = cap_mass_interval(transverse_dimension, threshold, cap_bits)
        assert lower == upper
        fraction = lower
        return {"kind": "odd-sphere-polynomial-cap", "cosine_threshold": show(threshold),
                "strict_inequality": "u_1 > cosine_threshold", "mass_fraction_lower": show(fraction),
                "mass_fraction_upper": show(fraction), "exact": True,
                "polynomial_power": (transverse_dimension - 3) // 2}
    lower, upper = cap_mass_interval(transverse_dimension, threshold, cap_bits)
    return {"kind": "even-sphere-directed-cap-interval", "cosine_threshold": show(threshold),
            "strict_inequality": "u_1 > cosine_threshold", "mass_fraction_lower": show(lower),
            "mass_fraction_upper": show(upper), "exact": False, "cap_precision_bits": cap_bits,
            "reason": "The half-integer density uses a directed rational interval."}


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    required = {"axial_dimension", "transverse_dimension", "query_axial", "query_transverse_radius",
                "ball_squared_radius", "atoms", "claimed_mass_lower"}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("input must contain exactly " + ", ".join(sorted(required)))
    axial_dimension, transverse_dimension = data["axial_dimension"], data["transverse_dimension"]
    if isinstance(axial_dimension, bool) or not isinstance(axial_dimension, int) or axial_dimension < 0:
        raise ValueError("axial_dimension must be a nonnegative integer")
    if isinstance(transverse_dimension, bool) or not isinstance(transverse_dimension, int) or transverse_dimension < 1:
        raise ValueError("transverse_dimension must be a positive integer")
    query = coordinate_vector(data["query_axial"], axial_dimension, "query_axial")
    radial_query = rational(data["query_transverse_radius"], "query_transverse_radius")
    radius_squared = rational(data["ball_squared_radius"], "ball_squared_radius")
    claimed = rational(data["claimed_mass_lower"], "claimed_mass_lower")
    if radial_query < 0 or radius_squared <= 0 or claimed < 0:
        raise ValueError("radii and claimed_mass_lower must be nonnegative, with positive ball_squared_radius")
    atoms = data["atoms"]
    if not isinstance(atoms, list) or not atoms:
        raise ValueError("atoms must be a nonempty list")
    exact_lower = Q()
    trivial_upper = Q()
    unresolved = 0
    records = []
    for number, atom in enumerate(atoms):
        if not isinstance(atom, dict) or set(atom) != {"axial", "transverse_radius", "mass"}:
            raise ValueError("each atom needs axial, transverse_radius and mass")
        axial = coordinate_vector(atom["axial"], axial_dimension, f"atoms[{number}].axial")
        radial_orbit = rational(atom["transverse_radius"], f"atoms[{number}].transverse_radius")
        mass = rational(atom["mass"], f"atoms[{number}].mass")
        if radial_orbit < 0 or mass <= 0:
            raise ValueError("each transverse_radius must be nonnegative and each mass positive")
        axial_squared = sum(((left - right) ** 2 for left, right in zip(query, axial, strict=True)), Q())
        cap = orbit_cap(transverse_dimension, radial_query, radial_orbit, axial_squared, radius_squared)
        lower, upper = Q(cap["mass_fraction_lower"]), Q(cap["mass_fraction_upper"])
        exact_lower += mass * lower
        trivial_upper += mass * upper
        unresolved += not cap["exact"]
        records.append({"atom": number, "mass": show(mass), "axial_squared_distance": show(axial_squared),
                        "transverse_radius": show(radial_orbit), **cap,
                        "mass_lower_contribution": show(mass * lower),
                        "mass_upper_contribution": show(mass * upper)})
    accepted = exact_lower >= claimed
    result = {"status": "accepted" if accepted else "rejected", "claim_verified": accepted,
              "ambient_dimension": axial_dimension + transverse_dimension,
              "axial_dimension": axial_dimension, "transverse_dimension": transverse_dimension,
              "ball_condition": "|axial-query|^2 + r^2 + rho^2 - 2*r*rho*u_1 < ball_squared_radius",
              "strict_open_ball": True, "atom_certificates": records,
              "certified_mass_lower": show(exact_lower), "safe_mass_upper": show(trivial_upper),
              "claimed_mass_lower": show(claimed), "directed_interval_orbits": unresolved,
              "scope_limit": "This checks one stated open ball and a finite orbit mixture. It supplies no maximal-function weak-type estimate."}
    return result, 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input JSON must be an object")
    return data


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certificate(read_case(examples / "axial-orbit-ball-mass-positive.json"))
    rejected, rejected_code = certificate(read_case(examples / "axial-orbit-ball-mass-rejected.json"))
    even, even_code = certificate(read_case(examples / "axial-orbit-ball-mass-even-directed.json"))
    two_point, two_point_code = certificate(read_case(examples / "axial-orbit-ball-mass-two-point.json"))
    return {"status": "exact-rational-self-test", "exit_codes": [positive_code, rejected_code, even_code, two_point_code],
            "odd_cap_lower": positive["certified_mass_lower"],
            "even_interval_orbits": even["directed_interval_orbits"],
            "two_point_lower": two_point["certified_mass_lower"],
            "all_checks_passed": (positive_code == 0 and rejected_code == 1 and even_code == 0 and two_point_code == 0
                                  and positive["certified_mass_lower"] == "3/4"
                                  and even["directed_interval_orbits"] == 1
                                  and Q(even["certified_mass_lower"]) > Q(1, 4)
                                  and two_point["certified_mass_lower"] == "1/2")}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certificate(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
