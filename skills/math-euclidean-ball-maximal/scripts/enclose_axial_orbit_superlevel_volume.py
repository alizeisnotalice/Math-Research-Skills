#!/usr/bin/env python3
"""Enclose a finite orbit-mixture maximal superlevel volume by adaptive blocks.

The calculation is deliberately a certificate of a displayed finite partition.
It calls the Wave 35 strict receiver lower checker and the Wave 36 closed-block
upper checker.  Thus an equality at the level is never silently put inside.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from certify_axial_orbit_ball_mass import coordinate_vector, rational, show
from certify_axial_orbit_receiver_upper import certificate as upper_certificate
from certify_axial_orbit_receiver_volume import certificate as lower_certificate
from certify_axial_orbit_receiver_volume import omega_form, pi_power_bracket

Q = Fraction


def parse_atom(raw: Any, k: int, number: int) -> tuple[list[Q], Q, Q]:
    if not isinstance(raw, dict) or set(raw) != {"axial", "transverse_radius", "mass"}:
        raise ValueError("each atom needs axial, transverse_radius and mass")
    axial = coordinate_vector(raw["axial"], k, f"atoms[{number}].axial")
    rho = rational(raw["transverse_radius"], f"atoms[{number}].transverse_radius")
    mass = rational(raw["mass"], f"atoms[{number}].mass")
    if rho < 0 or mass <= 0:
        raise ValueError("orbit radius is nonnegative and mass is positive")
    return axial, rho, mass


def parse_domain(raw: Any, k: int) -> tuple[list[Q], list[Q], Q, Q]:
    fields = {"axial_lower", "axial_upper", "radial_lower", "radial_upper"}
    if not isinstance(raw, dict) or set(raw) != fields:
        raise ValueError("domain needs axial_lower, axial_upper, radial_lower and radial_upper")
    lower = coordinate_vector(raw["axial_lower"], k, "domain.axial_lower")
    upper = coordinate_vector(raw["axial_upper"], k, "domain.axial_upper")
    radial_lower = rational(raw["radial_lower"], "domain.radial_lower")
    radial_upper = rational(raw["radial_upper"], "domain.radial_upper")
    if any(lo >= hi for lo, hi in zip(lower, upper, strict=True)):
        raise ValueError("every domain axial interval must have positive length")
    if radial_lower < 0 or radial_lower >= radial_upper:
        raise ValueError("domain requires 0 <= radial_lower < radial_upper")
    return lower, upper, radial_lower, radial_upper


def block_volume(block: tuple[list[Q], list[Q], Q, Q], m: int) -> Q:
    lower, upper, radial_lower, radial_upper = block
    axial = Q(1)
    for lo, hi in zip(lower, upper, strict=True):
        axial *= hi - lo
    return axial * (radial_upper ** m - radial_lower ** m)


def show_block(block: tuple[list[Q], list[Q], Q, Q]) -> dict[str, Any]:
    lower, upper, radial_lower, radial_upper = block
    return {"axial_lower": [show(x) for x in lower], "axial_upper": [show(x) for x in upper],
            "radial_lower": show(radial_lower), "radial_upper": show(radial_upper)}


def auto_outer_domain(atoms: list[tuple[list[Q], Q, Q]], k: int, radius: Q) -> tuple[list[Q], list[Q], Q, Q]:
    lower = [min(atom[0][axis] for atom in atoms) - radius for axis in range(k)]
    upper = [max(atom[0][axis] for atom in atoms) + radius for axis in range(k)]
    return lower, upper, Q(), max(rho for _, rho, _ in atoms) + radius


def split_block(block: tuple[list[Q], list[Q], Q, Q]) -> tuple[tuple[list[Q], list[Q], Q, Q], tuple[list[Q], list[Q], Q, Q]]:
    """Bisect a coordinate or radial interval; interiors of children are disjoint."""
    lower, upper, radial_lower, radial_upper = block
    widths = [hi - lo for lo, hi in zip(lower, upper, strict=True)] + [radial_upper - radial_lower]
    choice = max(range(len(widths)), key=widths.__getitem__)
    if choice == len(lower):
        midpoint = (radial_lower + radial_upper) / 2
        return ((lower[:], upper[:], radial_lower, midpoint), (lower[:], upper[:], midpoint, radial_upper))
    midpoint = (lower[choice] + upper[choice]) / 2
    left_upper, right_lower = upper[:], lower[:]
    left_upper[choice] = midpoint
    right_lower[choice] = midpoint
    return ((lower[:], left_upper, radial_lower, radial_upper), (right_lower, upper[:], radial_lower, radial_upper))


def weak_form(scaled_volume: Q, tau: Q, total_mass: Q, m: int, d: int) -> dict[str, Any]:
    """Return (tau/omega_d)*volume/total_mass in an exact normalized form."""
    omega_m, pi_m = omega_form(m)
    omega_d, pi_d = omega_form(d)
    coefficient = tau * scaled_volume * omega_m / (total_mass * omega_d)
    exponent = pi_m - pi_d
    lo, hi = pi_power_bracket(coefficient, exponent)
    return {"rational_factor": show(coefficient), "pi_power": exponent,
            "meaning": "rational_factor * pi^pi_power = (tau/omega_d)*receiver_volume/total_source_mass",
            "rigorous_rational_bracket": [show(lo), show(hi)]}


def lower_receipt(block: tuple[list[Q], list[Q], Q, Q], witnesses: list[Q], k: int, m: int,
                  atoms_raw: list[dict[str, Any]], tau: Q) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    summaries: list[dict[str, Any]] = []
    for witness in witnesses:
        payload = {"axial_dimension": k, "transverse_dimension": m, "atoms": atoms_raw, "tau": show(tau),
                   "blocks": [{**show_block(block), "witness_squared_radius": show(witness)}]}
        result, _ = lower_certificate(payload)
        summary = {"witness_squared_radius": show(witness), "status": result["status"],
                   "strict_level_verified": result["claim_verified"], "certificate": result}
        summaries.append(summary)
        if result["claim_verified"]:
            return summary, summaries
    return None, summaries


def upper_receipt(block: tuple[list[Q], list[Q], Q, Q], k: int, m: int, atoms_raw: list[dict[str, Any]],
                  tau: Q, cutoff: Q, subdivisions: int, cap_bits: int) -> dict[str, Any]:
    payload = {"axial_dimension": k, "transverse_dimension": m, "atoms": atoms_raw, "tau": show(tau),
               "radius_squared_cutoff": show(cutoff), "subdivisions": subdivisions,
               "cap_precision_bits": cap_bits, "blocks": [show_block(block)]}
    result, _ = upper_certificate(payload)
    return {"status": result["status"], "closed_block_outside_verified": result["claim_verified"], "certificate": result}


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    common = {"axial_dimension", "transverse_dimension", "atoms", "tau", "inside_witness_squared_radii",
              "radius_squared_cutoff", "upper_subdivisions", "cap_precision_bits", "max_leaf_blocks"}
    keys = set(data) if isinstance(data, dict) else set()
    if not isinstance(data, dict) or not (keys == common | {"domain"} or keys == common | {"whole_space_radius_bound"}):
        raise ValueError("input needs common fields and exactly one of domain or whole_space_radius_bound")
    k, m = data["axial_dimension"], data["transverse_dimension"]
    if type(k) is not int or k < 0 or type(m) is not int or m < 1:
        raise ValueError("axial_dimension is nonnegative and transverse_dimension is positive")
    if type(data["upper_subdivisions"]) is not int or data["upper_subdivisions"] < 1:
        raise ValueError("upper_subdivisions must be positive")
    if type(data["cap_precision_bits"]) is not int or data["cap_precision_bits"] < 8:
        raise ValueError("cap_precision_bits must be at least 8")
    if type(data["max_leaf_blocks"]) is not int or data["max_leaf_blocks"] < 1:
        raise ValueError("max_leaf_blocks must be positive")
    tau, cutoff = rational(data["tau"], "tau"), rational(data["radius_squared_cutoff"], "radius_squared_cutoff")
    if tau <= 0 or cutoff <= 0:
        raise ValueError("tau and radius_squared_cutoff must be positive")
    if not isinstance(data["atoms"], list) or not data["atoms"]:
        raise ValueError("atoms must be a nonempty JSON list")
    atoms = [parse_atom(raw, k, index) for index, raw in enumerate(data["atoms"])]
    if not isinstance(data["inside_witness_squared_radii"], list) or not data["inside_witness_squared_radii"]:
        raise ValueError("inside_witness_squared_radii must be a nonempty JSON list")
    witnesses = [rational(value, "inside_witness_squared_radii") for value in data["inside_witness_squared_radii"]]
    if any(value <= 0 for value in witnesses):
        raise ValueError("inside witnesses must be positive")
    total_mass, d = sum((mass for _, _, mass in atoms), Q()), k + m
    if total_mass * total_mass > tau * tau * cutoff ** d:
        raise ValueError("radius_squared_cutoff fails the global tail inequality total_mass^2 <= tau^2*cutoff^d")

    if "whole_space_radius_bound" in data:
        radius = rational(data["whole_space_radius_bound"], "whole_space_radius_bound")
        if radius <= 0 or tau * radius ** d < total_mass:
            raise ValueError("whole_space_radius_bound must be positive and satisfy tau*radius_bound^d >= total_source_mass")
        domain = auto_outer_domain(atoms, k, radius)
        scope = "whole-space"
        containment = {"verified": True, "radius_bound": show(radius), "inequality": "tau*radius_bound^d >= total_source_mass",
                       "reason": "At a strict superlevel point some witnessing radius s has s < radius_bound. A source point then lies within radius_bound, so the point is in the displayed closed axial box times radial interval."}
    else:
        domain = parse_domain(data["domain"], k)
        scope = "displayed-domain-only"
        containment = {"verified": False, "reason": "No whole-space containment was supplied; all volume bounds concern only the displayed domain."}

    pending = [domain]
    leaves_created = 1
    inside: list[dict[str, Any]] = []
    outside: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    while pending:
        block = pending.pop(0)
        inside_result, attempts = lower_receipt(block, witnesses, k, m, data["atoms"], tau)
        volume = block_volume(block, m)
        if inside_result is not None:
            inside.append({"block": show_block(block), "volume_divided_by_omega_m": show(volume),
                           "inside_witness_receipts": attempts, "decision": "inside-strict"})
            continue
        outside_result = upper_receipt(block, k, m, data["atoms"], tau, cutoff, data["upper_subdivisions"], data["cap_precision_bits"])
        if outside_result["closed_block_outside_verified"]:
            outside.append({"block": show_block(block), "volume_divided_by_omega_m": show(volume),
                            "inside_witness_receipts": attempts, "outside_receipt": outside_result,
                            "decision": "outside-closed"})
            continue
        if leaves_created + 1 > data["max_leaf_blocks"]:
            unresolved.append({"block": show_block(block), "volume_divided_by_omega_m": show(volume),
                               "inside_witness_receipts": attempts, "outside_receipt": outside_result,
                               "decision": "unresolved-budget"})
            continue
        left, right = split_block(block)
        pending.extend((left, right))
        leaves_created += 1

    inside_volume = sum((rational(row["volume_divided_by_omega_m"], "receipt volume") for row in inside), Q())
    outside_volume = sum((rational(row["volume_divided_by_omega_m"], "receipt volume") for row in outside), Q())
    unresolved_volume = sum((rational(row["volume_divided_by_omega_m"], "receipt volume") for row in unresolved), Q())
    domain_volume = block_volume(domain, m)
    if inside_volume + outside_volume + unresolved_volume != domain_volume:
        raise AssertionError("partition volume accounting failed")
    complete = unresolved_volume == 0
    whole_space_interval = scope == "whole-space"
    whole_space_exact = whole_space_interval and complete
    output = {"status": "complete-envelope" if complete else "partial-envelope", "ambient_dimension": d,
              "axial_dimension": k, "transverse_dimension": m, "tau": show(tau), "strict_open_ball": True,
              "scope": scope, "whole_space_superlevel_volume_certified": whole_space_interval,
              "whole_space_superlevel_volume_exact": whole_space_exact, "containment": containment,
              "domain": show_block(domain), "partition_interiors_pairwise_disjoint": True,
              "max_leaf_blocks": data["max_leaf_blocks"], "leaf_blocks_created": leaves_created,
              "total_source_mass": show(total_mass), "domain_volume_divided_by_omega_m": show(domain_volume),
              "inside_volume_divided_by_omega_m": show(inside_volume), "outside_volume_divided_by_omega_m": show(outside_volume),
              "unresolved_volume_divided_by_omega_m": show(unresolved_volume),
              "superlevel_volume_interval_divided_by_omega_m": [show(inside_volume), show(inside_volume + unresolved_volume)],
              "normalized_weak_quotient_bounds": {"lower": weak_form(inside_volume, tau, total_mass, m, d),
                                                   "upper": weak_form(inside_volume + unresolved_volume, tau, total_mass, m, d)},
              "inside_receipts": inside, "outside_receipts": outside, "unresolved_receipts": unresolved,
              "boundary_policy": "Inside uses the Wave 35 strict inequality mass_lower^2 > tau^2*s^d. Outside uses the Wave 36 non-strict upper inequality, so equality can only be classified outside. Finite budgets retain every other block as unresolved.",
              "scope_limit": "The quoted interval is a rigorously enclosed superlevel volume for the displayed domain. It is a whole-space interval only when whole_space_superlevel_volume_certified is true; it is an exact whole-space volume only when whole_space_superlevel_volume_exact is true."}
    return output, 0


def read_case(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("input JSON must be an object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    point, point_code = certificate(read_case(examples / "axial-orbit-superlevel-volume-one-point.json"))
    point_eighth, eighth_code = certificate(read_case(examples / "axial-orbit-superlevel-volume-one-point-tau-eighth.json"))
    boundary, boundary_code = certificate(read_case(examples / "axial-orbit-superlevel-volume-boundary.json"))
    mixture, mixture_code = certificate(read_case(examples / "axial-orbit-superlevel-volume-mixture.json"))
    # For the R^3 point mass at tau=mass=1, the superlevel ball has radius 1;
    # at tau=1/8 it has radius 2.  Their scaled volumes are 1 and 8.
    point_lo, point_hi = (Q(value) for value in point["superlevel_volume_interval_divided_by_omega_m"])
    eighth_lo, eighth_hi = (Q(value) for value in point_eighth["superlevel_volume_interval_divided_by_omega_m"])
    return {"status": "self-test", "exit_codes": [point_code, eighth_code, boundary_code, mixture_code],
            "one_point_exact_benchmark_divided_by_omega_3": "1", "one_point_interval": [show(point_lo), show(point_hi)],
            "one_point_contains_exact_benchmark": point_lo <= 1 <= point_hi,
            "one_point_tau_eighth_exact_benchmark_divided_by_omega_3": "8", "one_point_tau_eighth_interval": [show(eighth_lo), show(eighth_hi)],
            "one_point_tau_eighth_contains_exact_benchmark": eighth_lo <= 8 <= eighth_hi,
            "strict_boundary_outside": boundary["inside_volume_divided_by_omega_m"] == "0" and boundary["unresolved_volume_divided_by_omega_m"] == "0" and boundary["outside_volume_divided_by_omega_m"] == "1",
            "mixture_status": mixture["status"], "mixture_has_receipt_arrays": all(key in mixture for key in ("inside_receipts", "outside_receipts", "unresolved_receipts")),
            "all_checks_passed": point_code == 0 and eighth_code == 0 and boundary_code == 0 and mixture_code == 0 and point_lo <= 1 <= point_hi and eighth_lo <= 8 <= eighth_hi
                                 and boundary["inside_volume_divided_by_omega_m"] == "0" and boundary["unresolved_volume_divided_by_omega_m"] == "0"
                                 and mixture["partition_interiors_pairwise_disjoint"]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            result = self_test()
            code = 0 if result["all_checks_passed"] else 1
        else:
            result, code = certificate(read_case(args.input))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
