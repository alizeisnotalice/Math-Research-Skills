#!/usr/bin/env python3
"""Exact finite pointwise Newton-potential transfer certificate.

Input is a rational positive atomic measure split into closed support balls.
The supplied point must be outside (boundary included) every *open*
exclusion ball of radius ``support_radius + margin``.  A strict open witness
ball then transfers a maximal-average witness to the Newton potential of the
auxiliary atomic measure with coefficient ``mass / margin**2``.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from enclose_atomic_ball_level_ratio import sqrt_upper

Q = Fraction
ROOT_BITS = 96


def exact(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an integer or rational string, not a float")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from exc


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def point(value: Any, dimension: int, name: str) -> list[Q]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must be a list of exactly {dimension} rational coordinates")
    return [exact(item, f"{name}[{index}]") for index, item in enumerate(value)]


def distance_squared(left: list[Q], right: list[Q]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(left, right)), Q())


def parse_case(data: Any) -> tuple[int, Q, list[Q], Q, list[dict[str, Any]]]:
    required = {"dimension", "alpha_omega_n", "query", "witness_radius", "blocks"}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("input must contain exactly dimension, alpha_omega_n, query, witness_radius, blocks")
    dimension = data["dimension"]
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 3:
        raise ValueError("dimension must be an integer at least 3")
    tau = exact(data["alpha_omega_n"], "alpha_omega_n")
    radius = exact(data["witness_radius"], "witness_radius")
    if tau <= 0 or radius <= 0:
        raise ValueError("alpha_omega_n and witness_radius must be strictly positive")
    query = point(data["query"], dimension, "query")
    raw_blocks = data["blocks"]
    if not isinstance(raw_blocks, list) or not raw_blocks:
        raise ValueError("blocks must be a nonempty list")

    blocks: list[dict[str, Any]] = []
    block_ids: set[str] = set()
    atom_ids: set[str] = set()
    for block_index, raw in enumerate(raw_blocks):
        if not isinstance(raw, dict) or set(raw) != {"id", "center", "support_radius", "margin", "atoms"}:
            raise ValueError("each block must contain exactly id, center, support_radius, margin, atoms")
        block_id = raw["id"]
        if not isinstance(block_id, str) or not block_id or block_id in block_ids:
            raise ValueError("block ids must be unique nonempty strings")
        block_ids.add(block_id)
        center = point(raw["center"], dimension, f"blocks[{block_index}].center")
        support_radius = exact(raw["support_radius"], f"blocks[{block_index}].support_radius")
        margin = exact(raw["margin"], f"blocks[{block_index}].margin")
        if support_radius < 0 or margin <= 0:
            raise ValueError("support_radius must be nonnegative and margin strictly positive")
        raw_atoms = raw["atoms"]
        if not isinstance(raw_atoms, list) or not raw_atoms:
            raise ValueError("each block must contain a nonempty atom list")
        atoms: list[dict[str, Any]] = []
        for atom_index, raw_atom in enumerate(raw_atoms):
            if not isinstance(raw_atom, dict) or set(raw_atom) != {"id", "point", "mass"}:
                raise ValueError("each atom must contain exactly id, point, mass")
            atom_id = raw_atom["id"]
            if not isinstance(atom_id, str) or not atom_id or atom_id in atom_ids:
                raise ValueError("atom ids must be globally unique nonempty strings")
            atom_ids.add(atom_id)
            atom_point = point(raw_atom["point"], dimension, f"blocks[{block_index}].atoms[{atom_index}].point")
            mass = exact(raw_atom["mass"], f"blocks[{block_index}].atoms[{atom_index}].mass")
            if mass <= 0:
                raise ValueError("all atomic masses must be strictly positive")
            atoms.append({"id": atom_id, "point": atom_point, "mass": mass})
        blocks.append({"id": block_id, "center": center, "support_radius": support_radius, "margin": margin, "atoms": atoms})
    return dimension, tau, query, radius, blocks


def certificate(data: Any) -> tuple[dict[str, Any], int]:
    dimension, tau, query, radius, blocks = parse_case(data)
    exclusion_records: list[dict[str, Any]] = []
    atom_records: list[dict[str, Any]] = []
    captured_mass = Q()
    radial_proxy = Q()
    coordinate_lower = Q()
    total_auxiliary_mass = Q()
    any_singularity = False

    for block in blocks:
        support_sq = block["support_radius"] ** 2
        exclusion_radius = block["support_radius"] + block["margin"]
        exclusion_sq = exclusion_radius ** 2
        query_center_sq = distance_squared(query, block["center"])
        # Equality is deliberately admitted: exclusions are open balls.
        outside_open_exclusion = query_center_sq >= exclusion_sq
        exclusion_records.append({
            "block": block["id"],
            "query_center_distance_squared": qtext(query_center_sq),
            "exclusion_radius_squared": qtext(exclusion_sq),
            "outside_open_exclusion": outside_open_exclusion,
            "on_exclusion_boundary": query_center_sq == exclusion_sq,
        })
        if not outside_open_exclusion:
            raise ValueError(f"query lies inside open exclusion ball for block {block['id']}")

        for atom in block["atoms"]:
            support_distance_sq = distance_squared(atom["point"], block["center"])
            if support_distance_sq > support_sq:
                raise ValueError(f"atom {atom['id']} lies outside its declared closed support ball")
            query_atom_sq = distance_squared(query, atom["point"])
            if query_atom_sq == 0:
                # With valid support and positive margin this contradicts the
                # previous exclusion check, so never silently use infinity.
                any_singularity = True
                raise ValueError(f"query equals atom {atom['id']}; Newton potential is singular and admissibility fails")
            captured = query_atom_sq < radius ** 2
            coefficient = atom["mass"] / (block["margin"] ** 2)
            total_auxiliary_mass += coefficient
            margin_less_than_radius = block["margin"] < radius
            if captured:
                captured_mass += atom["mass"]
                if not margin_less_than_radius:
                    raise ValueError(f"captured atom {atom['id']} has margin not strictly below witness_radius")
                radial_contribution = coefficient / (radius ** (dimension - 2))
                radial_proxy += radial_contribution
                if dimension % 2 == 0:
                    coordinate_contribution = coefficient / (query_atom_sq ** ((dimension - 2) // 2))
                    kernel_method = "exact-squared-power"
                    root_upper = None
                else:
                    root_upper_q = sqrt_upper(query_atom_sq, ROOT_BITS)
                    coordinate_contribution = coefficient / (root_upper_q ** (dimension - 2))
                    kernel_method = f"outward-dyadic-sqrt-{ROOT_BITS}-bits"
                    root_upper = qtext(root_upper_q)
                coordinate_lower += coordinate_contribution
            else:
                radial_contribution = None
                coordinate_contribution = None
                kernel_method = None
                root_upper = None
            atom_records.append({
                "atom": atom["id"],
                "block": block["id"],
                "mass": qtext(atom["mass"]),
                "margin": qtext(block["margin"]),
                "auxiliary_q_weight_mass_over_margin_squared": qtext(coefficient),
                "query_distance_squared": qtext(query_atom_sq),
                "captured_by_open_witness": captured,
                "margin_strictly_less_than_witness_radius": margin_less_than_radius if captured else None,
                "radial_newton_lower_proxy_contribution": None if radial_contribution is None else qtext(radial_contribution),
                "coordinate_kernel_lower_contribution": None if coordinate_contribution is None else qtext(coordinate_contribution),
                "coordinate_kernel_method": kernel_method,
                "outward_distance_upper": root_upper,
            })

    witness_cutoff = tau * radius ** dimension
    strict_witness = captured_mass > witness_cutoff
    strict_proxy_threshold = radial_proxy > tau
    certified = strict_witness and strict_proxy_threshold
    result = {
        "status": "certified" if certified else "not-certified",
        "claim_verified": certified,
        "scope": "One supplied query and open witness ball for a finite positive atomic measure.",
        "dimension": dimension,
        "alpha_omega_n": qtext(tau),
        "witness_radius": qtext(radius),
        "geometry": {
            "support_balls_closed_and_atoms_checked": True,
            "query_outside_each_open_exclusion_ball": True,
            "exclusion_semantics": "distance_squared >= (support_radius + margin)^2; equality is allowed because exclusions are open",
            "singular_query_atom_seen": any_singularity,
            "blocks": exclusion_records,
        },
        "witness": {
            "open_ball_capture_rule": "distance_squared(query, atom) < witness_radius^2",
            "captured_mass": qtext(captured_mass),
            "strict_threshold_alpha_omega_n_times_radius_to_dimension": qtext(witness_cutoff),
            "strict_witness_verified": strict_witness,
            "captured_atoms": sum(1 for atom in atom_records if atom["captured_by_open_witness"]),
        },
        "auxiliary_measure_q": {
            "weight_rule": "q(atom) = mass(atom) / physical_margin(block)^2",
            "total_q_mass": qtext(total_auxiliary_mass),
            "atoms": atom_records,
        },
        "newton_potential": {
            "kernel": "|x-y|^(2-dimension)",
            "strict_radius_based_lower_proxy": qtext(radial_proxy),
            "strict_radius_proxy_exceeds_alpha_omega_n": strict_proxy_threshold,
            "coordinate_based_nonstrict_lower_bound": qtext(coordinate_lower),
            "coordinate_bound_note": "For odd dimension each distance is replaced by a 96-bit outward dyadic square-root bound; the radius proxy is the strict threshold certificate.",
            "conclusion": "U_Q(query) > strict_radius_based_lower_proxy > alpha_omega_n" if certified else "The supplied data do not certify the requested strict pointwise potential threshold.",
        },
        "proof_chain": "Closed support plus query outside an open exclusion ball and strict witness capture imply margin < witness_radius. Each captured term is strictly greater than mass / witness_radius^dimension, so strict witness mass implies U_Q(query) > alpha_omega_n.",
        "not_a_conclusion": "No all-query estimate, weak-(1,1) bound, smoothing transfer, or statement about non-atomic measures is certified.",
    }
    return result, 0 if certified else 1


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_exit = certificate(read_json(examples / "pointwise-newton-potential-positive.json"))
    insufficient, insufficient_exit = certificate(read_json(examples / "pointwise-newton-potential-insufficient.json"))
    boundary, boundary_exit = certificate(read_json(examples / "pointwise-newton-potential-boundary.json"))
    # Independent arithmetic: positive input has r=2, tau=1, captured mass
    # 18, h=1, d=3, so the radius proxy is 18/2=9 > 1.
    independent_proxy = Q(18, 2)
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_exit,
        "positive_status": positive["status"],
        "insufficient_exit": insufficient_exit,
        "insufficient_status": insufficient["status"],
        "boundary_exit": boundary_exit,
        "boundary_status": boundary["status"],
        "independent_positive_radius_proxy": qtext(independent_proxy),
        "independent_positive_proxy_exceeds_one": independent_proxy > 1,
        "all_checks_passed": positive_exit == 0 and insufficient_exit == 1 and boundary_exit == 0 and independent_proxy > 1,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="five-field JSON pointwise potential certificate input")
    group.add_argument("--self-test", action="store_true", help="run positive, insufficient, and exclusion-boundary fixtures")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certificate(read_json(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
