#!/usr/bin/env python3
"""Certify finite receiver blocks for an axial rotational orbit mixture."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import factorial
from pathlib import Path
import sys
from typing import Any

from certify_axial_orbit_ball_mass import coordinate_vector, orbit_cap, rational, show
from spherical_cap_mass_interval import outward_dyadic_interval, pi_interval

Q = Fraction


def parse_atom(raw: Any, k: int, index: int) -> tuple[list[Q], Q, Q]:
    if not isinstance(raw, dict) or set(raw) != {"axial", "transverse_radius", "mass"}:
        raise ValueError("each atom needs axial, transverse_radius and mass")
    source = coordinate_vector(raw["axial"], k, f"atoms[{index}].axial")
    radius = rational(raw["transverse_radius"], f"atoms[{index}].transverse_radius")
    mass = rational(raw["mass"], f"atoms[{index}].mass")
    if radius < 0 or mass <= 0:
        raise ValueError("orbit radius is nonnegative and mass is positive")
    return source, radius, mass


def parse_block(raw: Any, k: int, index: int) -> tuple[list[Q], list[Q], Q, Q, Q]:
    fields = {"axial_lower", "axial_upper", "radial_lower", "radial_upper", "witness_squared_radius"}
    if not isinstance(raw, dict) or set(raw) != fields:
        raise ValueError("each block requires axial bounds, radial bounds and witness_squared_radius")
    lower = coordinate_vector(raw["axial_lower"], k, f"blocks[{index}].axial_lower")
    upper = coordinate_vector(raw["axial_upper"], k, f"blocks[{index}].axial_upper")
    radial_lower = rational(raw["radial_lower"], f"blocks[{index}].radial_lower")
    radial_upper = rational(raw["radial_upper"], f"blocks[{index}].radial_upper")
    radius_squared = rational(raw["witness_squared_radius"], f"blocks[{index}].witness_squared_radius")
    if any(lo >= hi for lo, hi in zip(lower, upper, strict=True)):
        raise ValueError("every axial interval has positive length")
    if radial_lower < 0 or radial_lower >= radial_upper or radius_squared <= 0:
        raise ValueError("receiver requires 0 <= radial_lower < radial_upper and positive witness radius")
    return lower, upper, radial_lower, radial_upper, radius_squared


def max_axial_square(lower: list[Q], upper: list[Q], source: list[Q]) -> Q:
    return sum((max((lo - y) ** 2, (hi - y) ** 2) for lo, hi, y in zip(lower, upper, source, strict=True)), Q())


def cap_for_all_radii(m: int, lo: Q, hi: Q, rho: Q, axial_square: Q,
                       radius_squared: Q, bits: int) -> dict[str, Any]:
    """Return a lower cap fraction uniform over r in the closed radial interval."""
    if rho == 0:
        maximum_square = axial_square + hi ** 2
        inside = maximum_square < radius_squared
        return {"kind": "uniform-fixed-distance", "maximum_squared_distance": show(maximum_square),
                "mass_fraction_lower": show(Q(1) if inside else Q()), "exact": True}
    constant = axial_square + rho ** 2 - radius_squared
    if lo == 0 and constant >= 0:
        return {"kind": "near-axis-empty-cap", "maximum_cosine_threshold": "infinity",
                "mass_fraction_lower": "0", "exact": True}
    endpoints = [hi] if lo == 0 else [lo, hi]
    caps = [orbit_cap(m, radial, rho, axial_square, radius_squared, bits) for radial in endpoints]
    fraction = min(Q(cap["mass_fraction_lower"]) for cap in caps)
    thresholded = [cap for cap in caps if "cosine_threshold" in cap]
    maximum_threshold = max((Q(cap["cosine_threshold"]) for cap in thresholded), default=None)
    return {"kind": "endpoint-threshold-cap", "radial_endpoints": [show(x) for x in endpoints],
            "endpoint_certificates": caps, "mass_fraction_lower": show(fraction),
            "exact": all(cap["exact"] for cap in caps),
            "maximum_cosine_threshold": show(maximum_threshold) if maximum_threshold is not None else "not-applicable"}


def omega_form(n: int) -> tuple[Q, int]:
    """Write omega_n as a rational coefficient times pi to an integer power."""
    if n < 0:
        raise ValueError("dimension is nonnegative")
    if n == 0:
        return Q(1), 0
    half = n // 2
    if n % 2 == 0:
        return Q(1, factorial(half)), half
    # omega_(2h+1) = 2^(2h+1) h!/(2h+1)! * pi^h.
    return Q(2 ** (2 * half + 1) * factorial(half), factorial(2 * half + 1)), half


def interiors_overlap(first: tuple[list[Q], list[Q], Q, Q, Q], second: tuple[list[Q], list[Q], Q, Q, Q]) -> bool:
    al, au, arl, aru, _ = first
    bl, bu, brl, bru, _ = second
    axial = all(max(lo, other_lo) < min(hi, other_hi) for lo, hi, other_lo, other_hi in zip(al, au, bl, bu, strict=True))
    radial = max(arl, brl) < min(aru, bru)
    return axial and radial


def pi_power_bracket(coefficient: Q, exponent: int, bits: int = 48) -> tuple[Q, Q]:
    """A directed rational bracket for coefficient*pi**exponent, exponent <= 0."""
    assert exponent <= 0
    # Machin endpoints have very large exact denominators.  Coarsen them
    # outward first, retaining a rigorous dyadic enclosure with compact JSON.
    pi_lower, pi_upper = outward_dyadic_interval(*pi_interval(bits), bits)
    power = -exponent
    return coefficient / pi_upper ** power, coefficient / pi_lower ** power


def self_test() -> dict[str, Any]:
    """Direct exact checks for the odd-dimensional unit-ball coefficients."""
    expected = {0: (Q(1), 0), 1: (Q(2), 0), 3: (Q(4, 3), 1), 5: (Q(8, 15), 2)}
    observed = {str(n): [show(coefficient), exponent]
                for n, (coefficient, exponent) in ((n, omega_form(n)) for n in expected)}
    sample, code = certificate({
        "axial_dimension": 1, "transverse_dimension": 3, "tau": "1/16",
        "atoms": [{"axial": ["0"], "transverse_radius": "0", "mass": "1"}],
        "blocks": [{"axial_lower": ["0"], "axial_upper": ["1"],
                    "radial_lower": "0", "radial_upper": "1", "witness_squared_radius": "3"}],
    })
    expected_actual = {"rational_factor": "1/6", "pi_power": -1}
    axis_cap = cap_for_all_radii(1, Q(), Q(1), Q(1), Q(), Q(1), 16)
    passed = (all(omega_form(n) == value for n, value in expected.items())
              and code == 0
              and all(sample["actual_weak_lower"][key] == value for key, value in expected_actual.items())
              and axis_cap["kind"] == "near-axis-empty-cap"
              and axis_cap["mass_fraction_lower"] == "0")
    return {"status": "self-test", "odd_omega_forms": observed,
            "k1_m3_actual_normalization": sample["actual_weak_lower"],
            "closed_axis_boundary_cap": axis_cap,
            "all_checks_passed": passed}


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    fields = {"axial_dimension", "transverse_dimension", "atoms", "tau", "blocks"}
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("input needs axial_dimension, transverse_dimension, atoms, tau and blocks")
    k, m = data["axial_dimension"], data["transverse_dimension"]
    if type(k) is not int or k < 0 or type(m) is not int or m < 1:
        raise ValueError("axial_dimension is nonnegative and transverse_dimension is positive")
    tau = rational(data["tau"], "tau")
    if tau <= 0:
        raise ValueError("tau must be positive")
    if not isinstance(data["atoms"], list) or not isinstance(data["blocks"], list):
        raise ValueError("atoms and blocks must be JSON lists")
    atoms = [parse_atom(raw, k, index) for index, raw in enumerate(data["atoms"])]
    blocks = [parse_block(raw, k, index) for index, raw in enumerate(data["blocks"])]
    if not atoms or not blocks:
        raise ValueError("atoms and blocks must both be nonempty")
    if any(interiors_overlap(left, right) for index, left in enumerate(blocks) for right in blocks[index + 1:]):
        raise ValueError("receiver blocks have overlapping interiors")
    d, bits = k + m, 32
    total_volume = Q()
    certified = True
    certificates = []
    for index, (lower, upper, radial_lower, radial_upper, radius_squared) in enumerate(blocks):
        axial_volume = Q(1)
        for lo, hi in zip(lower, upper, strict=True):
            axial_volume *= hi - lo
        volume = axial_volume * (radial_upper ** m - radial_lower ** m)
        total_volume += volume
        mass_lower = Q()
        source_rows = []
        for source_index, (source, rho, mass) in enumerate(atoms):
            axial_square = max_axial_square(lower, upper, source)
            cap = cap_for_all_radii(m, radial_lower, radial_upper, rho, axial_square, radius_squared, bits)
            fraction = Q(cap["mass_fraction_lower"])
            mass_lower += mass * fraction
            source_rows.append({"atom": source_index, "mass": show(mass), "transverse_radius": show(rho),
                                "maximum_axial_squared_distance": show(axial_square), **cap,
                                "mass_lower_contribution": show(mass * fraction)})
        threshold_square = tau ** 2 * radius_squared ** d
        passed = mass_lower ** 2 > threshold_square
        certified &= passed
        certificates.append({"block": index, "axial_lower": [show(x) for x in lower], "axial_upper": [show(x) for x in upper],
                             "radial_interval": [show(radial_lower), show(radial_upper)],
                             "witness_squared_radius": show(radius_squared),
                             "volume_divided_by_omega_m": show(volume), "certified_mass_lower": show(mass_lower),
                             "mass_square": show(mass_lower ** 2), "strict_threshold_square": show(threshold_square),
                             "strict_level_verified": passed, "atom_certificates": source_rows})
    total_mass = sum((mass for _, _, mass in atoms), Q())
    omega_m, pi_m = omega_form(m)
    omega_d, pi_d = omega_form(d)
    scaled = tau * total_volume / total_mass
    actual_coefficient = scaled * omega_m / omega_d
    pi_exponent = pi_m - pi_d
    actual_lower, actual_upper = pi_power_bracket(actual_coefficient, pi_exponent)
    actual = {"rational_factor": show(actual_coefficient), "pi_power": pi_exponent,
              "meaning": "rational_factor * pi^pi_power", "rational_bracket": [show(actual_lower), show(actual_upper)]}
    return {"status": "accepted" if certified else "rejected", "claim_verified": certified,
            "ambient_dimension": d, "axial_dimension": k, "transverse_dimension": m, "tau": show(tau),
            "cap_precision_bits": bits, "strict_open_ball": True, "interiors_pairwise_disjoint": True,
            "total_source_mass": show(total_mass), "receiver_volume_divided_by_omega_m": show(total_volume),
            "blocks": certificates, "certified_receiver_volume_divided_by_omega_m": show(total_volume if certified else Q()),
            "scaled_weak_lower_without_omega_ratio": show(scaled) if certified else None,
            "actual_weak_lower": actual if certified else None,
            "scope_limit": "This certifies the displayed finite receiver blocks and fixed witnesses. It does not prove a uniform weak-type inequality."}, 0 if certified else 1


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
            result, code = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
