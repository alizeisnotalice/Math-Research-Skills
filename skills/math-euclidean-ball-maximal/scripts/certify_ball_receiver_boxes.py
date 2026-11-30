#!/usr/bin/env python3
"""Certify finite rational receiver-box witnesses for centered ball maximal averages.

The input is JSON.  Every scalar which participates in a certificate must be
an integer or a rational string accepted by ``fractions.Fraction``.  No
floating-point calculation is used.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


class CertificateError(ValueError):
    """A syntactic error or a failed strict certificate condition."""


def rational(value: Any, where: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise CertificateError(f"{where} must be an integer or rational string, never a float")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{where} is not a rational number: {value!r}") from exc


def q(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def vector(value: Any, dimension: int, where: str) -> list[Fraction]:
    if not isinstance(value, list) or len(value) != dimension:
        raise CertificateError(f"{where} must be a list of exactly {dimension} rational coordinates")
    return [rational(entry, f"{where}[{index}]") for index, entry in enumerate(value)]


def farthest_corner_squared(
    lower: list[Fraction], upper: list[Fraction], center: list[Fraction]
) -> tuple[Fraction, int]:
    """Return max ||corner-center||^2 after explicitly checking every corner."""
    values: list[Fraction] = []
    for corner in itertools.product(*zip(lower, upper)):
        values.append(sum((coordinate - anchor) ** 2 for coordinate, anchor in zip(corner, center)))
    return max(values), len(values)


def strictly_separated(
    first_lower: list[Fraction],
    first_upper: list[Fraction],
    second_lower: list[Fraction],
    second_upper: list[Fraction],
) -> bool:
    # Strict separation makes the closed boxes disjoint, so their volumes add
    # without any convention about shared faces.
    return any(
        first_upper[index] < second_lower[index] or second_upper[index] < first_lower[index]
        for index in range(len(first_lower))
    )


def certify(payload: dict[str, Any]) -> dict[str, Any]:
    dimension = payload.get("dimension")
    if isinstance(dimension, bool) or not isinstance(dimension, int) or not 1 <= dimension <= 16:
        raise CertificateError("dimension must be an integer between 1 and 16")
    tau = rational(payload.get("tau"), "tau")
    if tau <= 0:
        raise CertificateError("tau must be strictly positive")

    raw_atoms = payload.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise CertificateError("atoms must be a nonempty list")
    atoms: list[dict[str, Any]] = []
    for index, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict):
            raise CertificateError(f"atoms[{index}] must be an object")
        mass = rational(raw.get("mass"), f"atoms[{index}].mass")
        epsilon = rational(raw.get("support_radius", "0"), f"atoms[{index}].support_radius")
        if mass < 0:
            raise CertificateError(f"atoms[{index}].mass must be nonnegative")
        if epsilon < 0:
            raise CertificateError(f"atoms[{index}].support_radius must be nonnegative")
        atoms.append(
            {
                "center": vector(raw.get("center"), dimension, f"atoms[{index}].center"),
                "mass": mass,
                "support_radius": epsilon,
            }
        )
    total_mass = sum((atom["mass"] for atom in atoms), Fraction(0))
    if total_mass <= 0:
        raise CertificateError("total source mass must be strictly positive")

    raw_receivers = payload.get("receivers")
    if not isinstance(raw_receivers, list) or not raw_receivers:
        raise CertificateError("receivers must be a nonempty list")
    parsed: list[dict[str, Any]] = []
    for index, raw in enumerate(raw_receivers):
        if not isinstance(raw, dict):
            raise CertificateError(f"receivers[{index}] must be an object")
        lower = vector(raw.get("lower"), dimension, f"receivers[{index}].lower")
        upper = vector(raw.get("upper"), dimension, f"receivers[{index}].upper")
        if any(left >= right for left, right in zip(lower, upper)):
            raise CertificateError(f"receivers[{index}] must have lower[k] < upper[k] in every coordinate")
        atom_index = raw.get("atom")
        if isinstance(atom_index, bool) or not isinstance(atom_index, int) or not 0 <= atom_index < len(atoms):
            raise CertificateError(f"receivers[{index}].atom must be a valid zero-based atom index")
        radius = rational(raw.get("radius"), f"receivers[{index}].radius")
        if radius <= 0:
            raise CertificateError(f"receivers[{index}].radius must be strictly positive")
        name = raw.get("name", f"receiver-{index}")
        if not isinstance(name, str) or not name:
            raise CertificateError(f"receivers[{index}].name must be a nonempty string when supplied")
        parsed.append({"lower": lower, "upper": upper, "atom": atom_index, "radius": radius, "name": name})

    for right in range(len(parsed)):
        for left in range(right):
            if not strictly_separated(
                parsed[left]["lower"], parsed[left]["upper"], parsed[right]["lower"], parsed[right]["upper"]
            ):
                raise CertificateError(
                    f"receiver boxes {parsed[left]['name']!r} and {parsed[right]['name']!r} are not strictly separated"
                )

    certificates: list[dict[str, Any]] = []
    receiver_volume = Fraction(0)
    for index, receiver in enumerate(parsed):
        atom = atoms[receiver["atom"]]
        farthest_sq, corners_checked = farthest_corner_squared(
            receiver["lower"], receiver["upper"], atom["center"]
        )
        radius_sq = receiver["radius"] ** 2
        if farthest_sq >= radius_sq:
            raise CertificateError(
                f"receiver {receiver['name']!r} fails strict atomic containment: "
                f"farthest_corner_squared={q(farthest_sq)} is not < radius_squared={q(radius_sq)}"
            )
        epsilon = atom["support_radius"]
        smooth_margin_sq: Fraction | None = None
        smooth_containment = False
        if epsilon > 0 and receiver["radius"] > epsilon:
            smooth_margin_sq = (receiver["radius"] - epsilon) ** 2 - farthest_sq
            smooth_containment = smooth_margin_sq > 0
        if epsilon > 0 and not smooth_containment:
            raise CertificateError(
                f"receiver {receiver['name']!r} fails support-thickened containment: "
                "need farthest_corner_distance + support_radius < radius"
            )
        radius_power = receiver["radius"] ** dimension
        required_mass = tau * radius_power
        if atom["mass"] <= required_mass:
            raise CertificateError(
                f"receiver {receiver['name']!r} fails strict threshold: assigned mass {q(atom['mass'])} "
                f"is not > tau*r^dimension {q(required_mass)}"
            )
        box_volume = Fraction(1)
        for lower, upper in zip(receiver["lower"], receiver["upper"]):
            box_volume *= upper - lower
        receiver_volume += box_volume
        certificates.append(
            {
                "name": receiver["name"],
                "atom_index": receiver["atom"],
                "radius": q(receiver["radius"]),
                "box_volume": q(box_volume),
                "all_corners_checked": corners_checked,
                "farthest_corner_squared": q(farthest_sq),
                "atomic_square_margin": q(radius_sq - farthest_sq),
                "support_radius": q(epsilon),
                "support_thickening_square_margin": None if smooth_margin_sq is None else q(smooth_margin_sq),
                "assigned_mass": q(atom["mass"]),
                "tau_times_radius_to_dimension": q(required_mass),
                "strict_mass_excess": q(atom["mass"] - required_mass),
            }
        )

    coefficient = tau * receiver_volume / total_mass
    smooth_applicable = all(atom["support_radius"] > 0 for atom in atoms)
    return {
        "valid": True,
        "certificate_type": "finite-centered-euclidean-ball-receiver-boxes",
        "dimension": dimension,
        "normalization": {
            "tau": q(tau),
            "level_lambda": f"{q(tau)}/v_{dimension}",
            "ball_volume_symbol": f"v_{dimension}",
            "definition": "v_d is the Lebesgue volume of the unit Euclidean ball in R^d",
        },
        "total_source_mass": q(total_mass),
        "receiver_box_count": len(parsed),
        "receiver_boxes_strictly_separated": True,
        "total_receiver_volume": q(receiver_volume),
        "weak_ratio_lower_bound": {
            "formula": "lambda*|E|/mass >= (tau*receiver_volume/total_mass)/v_d",
            "coefficient_over_v_d": q(coefficient),
            "exact_lower_bound": f"{q(coefficient)}/v_{dimension}",
        },
        "receiver_certificates": certificates,
        "smooth_l1_transfer": {
            "applicable": smooth_applicable,
            "statement": (
                "If each atom is replaced by a nonnegative C-infinity function of the same listed mass "
                "whose support lies in the open ball centered at that atom with the listed support_radius, "
                "then every certified receiver box remains in {M f > tau/v_d}. The total L1 mass is unchanged."
                if smooth_applicable
                else "Atomic certificate only: give every listed atom a positive support_radius to certify the stated smooth L1 transfer."
            ),
        },
        "scope": "A finite explicit lower-bound witness only; it neither proves nor estimates a general weak-(1,1) constant.",
    }


def load_input(path: str) -> dict[str, Any]:
    try:
        raw = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
        value = json.loads(raw)
    except (OSError, json.JSONDecodeError) as exc:
        raise CertificateError(f"cannot read JSON input: {exc}") from exc
    if not isinstance(value, dict):
        raise CertificateError("top-level JSON value must be an object")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON certificate input path, or - for stdin")
    parser.add_argument("--pretty", action="store_true", help="indent successful JSON output")
    args = parser.parse_args()
    try:
        result = certify(load_input(args.input))
    except CertificateError as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps(result, indent=2 if args.pretty else None, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
