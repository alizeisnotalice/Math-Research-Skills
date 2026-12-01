#!/usr/bin/env python3
"""Certify a finite all-radius upper bound on closed axial receiver blocks.

The source is a finite mixture of rotational orbits in R^k x R^m.  This
checker is deliberately one-sided: a failed finite mesh says only that this
particular enclosure is too coarse, except for an explicit support
intersection, which really disproves a finite uniform height on the block.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys
from typing import Any

from certify_axial_orbit_ball_mass import coordinate_vector, rational, show
from spherical_cap_mass_interval import cap_mass_interval

Q = Fraction


def parse_atom(raw: Any, k: int, index: int) -> tuple[list[Q], Q, Q]:
    if not isinstance(raw, dict) or set(raw) != {"axial", "transverse_radius", "mass"}:
        raise ValueError("each atom needs axial, transverse_radius and mass")
    axial = coordinate_vector(raw["axial"], k, f"atoms[{index}].axial")
    rho = rational(raw["transverse_radius"], f"atoms[{index}].transverse_radius")
    mass = rational(raw["mass"], f"atoms[{index}].mass")
    if rho < 0 or mass <= 0:
        raise ValueError("orbit radius is nonnegative and mass is positive")
    return axial, rho, mass


def parse_block(raw: Any, k: int, index: int) -> tuple[list[Q], list[Q], Q, Q]:
    fields = {"axial_lower", "axial_upper", "radial_lower", "radial_upper"}
    if not isinstance(raw, dict) or set(raw) != fields:
        raise ValueError("each block needs axial_lower, axial_upper, radial_lower and radial_upper")
    lower = coordinate_vector(raw["axial_lower"], k, f"blocks[{index}].axial_lower")
    upper = coordinate_vector(raw["axial_upper"], k, f"blocks[{index}].axial_upper")
    lo = rational(raw["radial_lower"], f"blocks[{index}].radial_lower")
    hi = rational(raw["radial_upper"], f"blocks[{index}].radial_upper")
    if any(left > right for left, right in zip(lower, upper, strict=True)):
        raise ValueError("axial_lower must not exceed axial_upper")
    if lo < 0 or lo > hi:
        raise ValueError("receiver requires 0 <= radial_lower <= radial_upper")
    return lower, upper, lo, hi


def min_axial_square(lower: list[Q], upper: list[Q], source: list[Q]) -> Q:
    """Minimum squared axial distance from a source point to a closed box."""
    return sum((Q() if lo <= y <= hi else min((lo - y) ** 2, (hi - y) ** 2)
                for lo, hi, y in zip(lower, upper, source, strict=True)), Q())


def radial_gap_squared(lo: Q, hi: Q, rho: Q) -> Q:
    if lo <= rho <= hi:
        return Q()
    return min((lo - rho) ** 2, (hi - rho) ** 2)


def sqrt_lower(value: Q, bits: int) -> Q:
    """A directed dyadic lower bound for sqrt(value), for arbitrary value >= 0."""
    if value < 0:
        raise ValueError("square-root input must be nonnegative")
    scale = 1 << bits
    floor_numerator = isqrt(value.numerator * scale * scale // value.denominator)
    return Q(floor_numerator, scale)


def cap_upper(m: int, threshold_lower: Q, bits: int) -> tuple[Q, bool]:
    """Upper-bound Pr(U_1 > t) when the actual t is at least threshold_lower."""
    if m == 1:
        return Q(sum(sign > threshold_lower for sign in (-1, 1)), 2), True
    _, upper = cap_mass_interval(m, threshold_lower, bits)
    return upper, m % 2 == 1


def upper_fraction(m: int, lo: Q, hi: Q, rho: Q, axial_square: Q,
                   radius_squared: Q, bits: int) -> dict[str, Any]:
    """Uniform cap upper bound over the closed radial receiver interval.

    With C=A+rho^2-s, the cosine threshold is
    (r+C/r)/(2 rho).  For C>0 its unrestricted minimum is sqrt(C)/rho;
    a directed lower square root therefore supplies a safe, possibly loose,
    threshold on every radial interval.
    """
    nearest = axial_square + radial_gap_squared(lo, hi, rho)
    if rho == 0:
        fraction = Q(1) if radius_squared > nearest else Q()
        return {"kind": "fixed-point-orbit", "nearest_squared_distance": show(nearest),
                "mass_fraction_upper": show(fraction), "exact": True}

    constant = axial_square + rho * rho - radius_squared
    if constant < 0 and lo == 0:
        return {"kind": "axis-containing-full-orbit", "constant": show(constant),
                "mass_fraction_upper": "1", "exact": True}
    if constant == 0 and lo == 0:
        # r=0 itself is an open-ball boundary, but r down to zero has cap
        # thresholds down to zero; 1/2 is the correct closed-block supremum.
        fraction, exact = cap_upper(m, Q(), bits)
        return {"kind": "axis-boundary-half-cap", "constant": "0", "threshold_lower": "0",
                "mass_fraction_upper": show(fraction), "exact": exact}
    if constant <= 0:
        # Here r+C/r is increasing on r>0, so the left endpoint is exact.
        threshold = (lo + constant / lo) / (2 * rho)
        fraction, exact = cap_upper(m, threshold, bits)
        return {"kind": "left-endpoint-threshold", "constant": show(constant),
                "threshold_lower": show(threshold), "mass_fraction_upper": show(fraction), "exact": exact}

    if constant <= lo * lo:
        # lo is positive here (constant>0), and t is increasing on [lo,hi].
        threshold = (lo + constant / lo) / (2 * rho)
        fraction, exact = cap_upper(m, threshold, bits)
        return {"kind": "left-endpoint-positive-constant", "constant": show(constant),
                "threshold_lower": show(threshold), "mass_fraction_upper": show(fraction), "exact": exact}
    if constant >= hi * hi:
        # t is decreasing on [lo,hi].  This also covers a degenerate interval.
        threshold = (hi + constant / hi) / (2 * rho)
        fraction, exact = cap_upper(m, threshold, bits)
        return {"kind": "right-endpoint-positive-constant", "constant": show(constant),
                "threshold_lower": show(threshold), "mass_fraction_upper": show(fraction), "exact": exact}

    root = sqrt_lower(constant, bits)
    threshold = root / rho
    fraction, cap_exact = cap_upper(m, threshold, bits)
    root_exact = root * root == constant
    return {"kind": "interior-sqrt-interval-threshold", "constant": show(constant),
            "sqrt_constant_lower": show(root), "threshold_lower": show(threshold),
            "mass_fraction_upper": show(fraction), "exact": cap_exact and root_exact,
            "note": "The minimizer sqrt(C) lies strictly in the closed radial interval. A nonexact directed square root keeps this cap bound nonexact even when the cap polynomial itself is rational."}


def block_certificate(block_index: int, block: tuple[list[Q], list[Q], Q, Q],
                      atoms: list[tuple[list[Q], Q, Q]], tau: Q, cutoff: Q,
                      subdivisions: int, d: int, bits: int) -> tuple[dict[str, Any], bool, bool]:
    lower, upper, lo, hi = block
    atom_geometry = []
    support_hits = []
    nearest = None
    for atom_index, (source, rho, mass) in enumerate(atoms):
        axial = min_axial_square(lower, upper, source)
        radial = radial_gap_squared(lo, hi, rho)
        distance = axial + radial
        nearest = distance if nearest is None else min(nearest, distance)
        row = {"atom": atom_index, "mass": show(mass), "minimum_axial_squared_distance": show(axial),
               "minimum_radial_squared_distance": show(radial), "minimum_squared_distance": show(distance),
               "transverse_radius": show(rho)}
        atom_geometry.append((axial, rho, mass, row))
        if axial == 0 and lo <= rho <= hi:
            support_hits.append(atom_index)
    assert nearest is not None
    base = {"block": block_index, "axial_lower": [show(x) for x in lower],
            "axial_upper": [show(x) for x in upper], "radial_interval": [show(lo), show(hi)],
            "minimum_receiver_source_squared_distance": show(nearest),
            "atom_geometry": [row for _, _, _, row in atom_geometry]}
    if support_hits:
        base.update({"status": "rejected-support-intersection", "support_intersection_atoms": support_hits,
                     "reason": "A source orbit meets this closed receiver block, so the all-radius normalized height is unbounded."})
        return base, False, True
    if cutoff < nearest:
        # There is no finite-radius contribution before the tail, and the tail
        # check is retained globally below.
        base.update({"status": "finite-part-vacuous", "cells": []})
        return base, True, False

    cells = []
    passed = True
    for number in range(1, subdivisions + 1):
        left = nearest + (cutoff - nearest) * Q(number - 1, subdivisions)
        right = nearest + (cutoff - nearest) * Q(number, subdivisions)
        mass_upper = Q()
        rows = []
        exact = True
        for atom_index, (axial, rho, mass, geometry) in enumerate(atom_geometry):
            cap = upper_fraction(d - len(lower), lo, hi, rho, axial, right, bits)
            fraction = Q(cap["mass_fraction_upper"])
            mass_upper += mass * fraction
            exact &= bool(cap["exact"])
            rows.append({"atom": atom_index, **cap, "mass_upper_contribution": show(mass * fraction)})
        threshold_square = tau * tau * left ** d
        cell_passed = mass_upper * mass_upper <= threshold_square
        passed &= cell_passed
        cells.append({"squared_radius_interval": [show(left), show(right)],
                      "safe_mass_upper_at_right": show(mass_upper),
                      "upper_mass_square": show(mass_upper * mass_upper),
                      "lower_denominator_threshold_square": show(threshold_square),
                      "upper_level_verified": cell_passed, "all_cap_bounds_exact": exact,
                      "atom_cap_bounds": rows})
    base.update({"status": "finite-part-certified" if passed else "finite-part-unresolved",
                 "cells": cells, "finite_part_verified": passed,
                 "mesh_reason": "On each [a,b], open-ball mass is at most its upper enclosure at b and s^(d/2) is at least a^(d/2)."})
    return base, passed, False


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    required = {"axial_dimension", "transverse_dimension", "atoms", "tau", "radius_squared_cutoff", "subdivisions", "cap_precision_bits", "blocks"}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("input fields are " + ", ".join(sorted(required)))
    k, m = data["axial_dimension"], data["transverse_dimension"]
    if type(k) is not int or k < 0 or type(m) is not int or m < 1:
        raise ValueError("axial_dimension is nonnegative and transverse_dimension is positive")
    if type(data["subdivisions"]) is not int or data["subdivisions"] < 1:
        raise ValueError("subdivisions must be a positive integer")
    if type(data["cap_precision_bits"]) is not int or data["cap_precision_bits"] < 8:
        raise ValueError("cap_precision_bits must be an integer at least 8")
    tau = rational(data["tau"], "tau")
    cutoff = rational(data["radius_squared_cutoff"], "radius_squared_cutoff")
    if tau <= 0 or cutoff <= 0:
        raise ValueError("tau and radius_squared_cutoff must be positive")
    if not isinstance(data["atoms"], list) or not data["atoms"] or not isinstance(data["blocks"], list) or not data["blocks"]:
        raise ValueError("atoms and blocks must be nonempty JSON lists")
    atoms = [parse_atom(value, k, index) for index, value in enumerate(data["atoms"])]
    blocks = [parse_block(value, k, index) for index, value in enumerate(data["blocks"])]
    d, bits = k + m, data["cap_precision_bits"]
    total_mass = sum((mass for _, _, mass in atoms), Q())
    tail_threshold_square = tau * tau * cutoff ** d
    tail_verified = total_mass * total_mass <= tail_threshold_square
    block_rows = []
    finite_verified = True
    support_intersection = False
    for index, block in enumerate(blocks):
        row, finite_ok, hit = block_certificate(index, block, atoms, tau, cutoff, data["subdivisions"], d, bits)
        block_rows.append(row)
        finite_verified &= finite_ok
        support_intersection |= hit
    accepted = tail_verified and finite_verified and not support_intersection
    if support_intersection:
        status = "rejected-support-intersection"
    elif accepted:
        status = "accepted"
    else:
        status = "unresolved-mesh-or-tail"
    return {"status": status, "claim_verified": accepted, "ambient_dimension": d,
            "axial_dimension": k, "transverse_dimension": m, "tau": show(tau),
            "strict_open_ball": True, "cap_precision_bits": bits,
            "radius_squared_cutoff": show(cutoff), "subdivisions": data["subdivisions"],
            "total_source_mass": show(total_mass), "tail_upper_mass_square": show(total_mass * total_mass),
            "tail_lower_denominator_threshold_square": show(tail_threshold_square), "tail_verified": tail_verified,
            "finite_part_verified": finite_verified, "blocks": block_rows,
            "scope_limit": "Acceptance proves the stated all-radius normalized upper height only on the listed closed receiver blocks for this finite orbit mixture. A failed mesh is not a counterexample; refine it or improve its cap enclosure."}, 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("input JSON must be an object")
    return data


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted, accepted_code = certificate(read_case(examples / "axial-orbit-receiver-upper-positive.json"))
    hit, hit_code = certificate(read_case(examples / "axial-orbit-receiver-upper-support-hit.json"))
    endpoint, endpoint_code = certificate(read_case(examples / "axial-orbit-receiver-upper-endpoint.json"))
    cap = upper_fraction(3, Q(), Q(2), Q(1), Q(4), Q(3), 24)
    endpoint_kind = endpoint["blocks"][0]["cells"][2]["atom_cap_bounds"][0]["kind"]
    return {"status": "self-test", "exit_codes": [accepted_code, hit_code, endpoint_code],
            "positive_status": accepted["status"], "support_hit_status": hit["status"],
            "positive_cell_count": len(accepted["blocks"][0]["cells"]), "sqrt_cap_kind": cap["kind"],
            "endpoint_cap_kind": endpoint_kind,
            "sqrt_directed": sqrt_lower(Q(2), 24) ** 2 <= 2,
            "all_checks_passed": accepted_code == 0 and hit_code == 1 and accepted["tail_verified"]
                                and endpoint_code == 0 and endpoint_kind == "left-endpoint-positive-constant"
                                and cap["kind"] == "interior-sqrt-interval-threshold" and sqrt_lower(Q(2), 24) ** 2 <= 2}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            result, code = self_test(), 0
        else:
            result, code = certificate(read_case(args.input))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "invalid-input", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
