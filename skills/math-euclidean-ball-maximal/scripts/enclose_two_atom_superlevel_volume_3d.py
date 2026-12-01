#!/usr/bin/env python3
"""Enclose the complete strict centered-ball superlevel volume for two atoms in R^3.

All input numbers are exact rationals.  The output encloses the volume divided
by pi and the centred weak quotient by rational intervals; no floating point
arithmetic or numerical value of pi is used.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact rational, never a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} must be an exact rational") from exc


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def interval_show(pair: tuple[Q, Q]) -> dict[str, str]:
    return {"lower": show(pair[0]), "upper": show(pair[1]), "direction": "lower <= exact <= upper"}


def integer_cuberoot_floor(number: int) -> int:
    """The greatest nonnegative integer whose cube is at most number."""
    if number < 0:
        raise ValueError("integer cube root needs a nonnegative integer")
    lo, hi = 0, 1
    while hi ** 3 <= number:
        lo, hi = hi, 2 * hi
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** 3 <= number:
            lo = mid
        else:
            hi = mid
    return lo


def exact_cuberoot(value: Q) -> Q | None:
    num = integer_cuberoot_floor(value.numerator)
    den = integer_cuberoot_floor(value.denominator)
    if num ** 3 == value.numerator and den ** 3 == value.denominator:
        return Q(num, den)
    return None


def positive_root_bracket(value: Q, degree: int, bits: int) -> tuple[Q, Q, bool]:
    """Dyadic directed enclosure of value**(1/degree), for positive rational value."""
    if value <= 0 or degree not in {2, 3} or bits < 1:
        raise ValueError("invalid positive root request")
    if degree == 3:
        exact = exact_cuberoot(value)
        if exact is not None:
            return exact, exact, True
    # Exact square roots are not needed for the theorem but cost little to detect.
    if degree == 2:
        from math import isqrt
        num, den = isqrt(value.numerator), isqrt(value.denominator)
        if num * num == value.numerator and den * den == value.denominator:
            return Q(num, den), Q(num, den), True
    lo, hi = Q(), Q(1)
    while hi ** degree < value:
        lo, hi = hi, 2 * hi
    for _ in range(bits):
        mid = (lo + hi) / 2
        if mid ** degree <= value:
            lo = mid
        else:
            hi = mid
    return lo, hi, False


def vector(raw: Any, label: str) -> tuple[Q, Q, Q]:
    if not isinstance(raw, list) or len(raw) != 3:
        raise ValueError(f"{label} must be a length-three rational vector")
    return tuple(rational(value, f"{label}[{axis}]") for axis, value in enumerate(raw))  # type: ignore[return-value]


def parse(payload: Any) -> tuple[Q, tuple[Q, Q, Q], Q, tuple[Q, Q, Q], Q, int]:
    allowed = {"tau", "atoms", "root_bits"}
    if not isinstance(payload, dict) or not {"tau", "atoms"} <= set(payload) <= allowed:
        raise ValueError("provide tau, atoms, and optional root_bits")
    tau = rational(payload["tau"], "tau")
    if tau <= 0:
        raise ValueError("tau must be positive")
    atoms = payload["atoms"]
    if not isinstance(atoms, list) or len(atoms) != 2:
        raise ValueError("this certificate requires exactly two positive atoms")
    parsed: list[tuple[tuple[Q, Q, Q], Q]] = []
    for index, atom in enumerate(atoms):
        if not isinstance(atom, dict) or set(atom) != {"position", "mass"}:
            raise ValueError(f"atoms[{index}] needs exactly position and mass")
        position = vector(atom["position"], f"atoms[{index}].position")
        mass = rational(atom["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        parsed.append((position, mass))
    bits = payload.get("root_bits", 96)
    if type(bits) is not int or not 8 <= bits <= 4096:
        raise ValueError("root_bits must be an integer in [8,4096]")
    return tau, parsed[0][0], parsed[0][1], parsed[1][0], parsed[1][1], bits


def volume_coefficient(radius: Q) -> Q:
    """Volume(B(0,radius))/pi in R^3."""
    return Q(4, 3) * radius ** 3


def lens_coefficient(left: Q, right: Q, separation: Q) -> tuple[Q, str]:
    """Intersection volume divided by pi for two closed 3-balls.

    Boundaries have zero 3-volume, so this is also the coefficient for open
    balls.  All branches, including zero distance and both tangencies, are
    deliberately exact rational comparisons.
    """
    if min(left, right) < 0 or separation < 0:
        raise ValueError("radii and separation must be nonnegative")
    if separation == 0:
        return volume_coefficient(min(left, right)), "collocated-contained"
    if separation >= left + right:
        return Q(), "external-tangent-or-disjoint"
    if separation <= abs(left - right):
        return volume_coefficient(min(left, right)), "internal-tangent-or-contained"
    # Proper overlap: sum of two spherical caps, in its standard symmetric form.
    total = left + right
    difference = left - right
    coefficient = (total - separation) ** 2 * (
        separation ** 2 + 2 * separation * total - 3 * difference ** 2
    ) / (12 * separation)
    if coefficient <= 0:
        raise ArithmeticError("proper-overlap lens coefficient should be positive")
    return coefficient, "proper-overlap"


def independent_sliced_lens_coefficient(left: Q, right: Q, separation: Q) -> Q:
    """Independent x-slice integration for a proper-overlap lens only."""
    if not abs(left - right) < separation < left + right:
        raise ValueError("slice checker is only for proper overlap")
    lower, upper = max(-left, separation - right), min(left, separation + right)
    switch = (separation ** 2 + left ** 2 - right ** 2) / (2 * separation)
    if not lower < switch < upper:
        raise ArithmeticError("invalid cap-switch location")
    primitive_left = lambda x: left ** 2 * x - x ** 3 / 3
    primitive_right = lambda x: right ** 2 * (x - separation) - (x - separation) ** 3 / 3
    # Left of switch the second sphere has the smaller cross-section; right of
    # switch the first sphere does.  This is independent of the cap formula.
    return primitive_right(switch) - primitive_right(lower) + primitive_left(upper) - primitive_left(switch)


def lens_interval(
    radii_left: tuple[Q, Q], radii_right: tuple[Q, Q], separation: tuple[Q, Q]
) -> tuple[Q, Q, str, str]:
    """Directed enclosure using monotonicity in radii and antitonicity in distance."""
    lower, lower_case = lens_coefficient(radii_left[0], radii_right[0], separation[1])
    upper, upper_case = lens_coefficient(radii_left[1], radii_right[1], separation[0])
    if lower > upper:
        raise ArithmeticError("lens monotonicity enclosure reversed")
    return lower, upper, lower_case, upper_case


def certificate(payload: Any) -> dict[str, Any]:
    tau, x1, mass1, x2, mass2, bits = parse(payload)
    distance_squared = sum((a - b) ** 2 for a, b in zip(x1, x2, strict=True))
    distance = (Q(), Q()) if distance_squared == 0 else positive_root_bracket(distance_squared, 2, bits)[:2]
    r1 = positive_root_bracket(mass1 / tau, 3, bits)
    r2 = positive_root_bracket(mass2 / tau, 3, bits)
    total = mass1 + mass2
    radius = positive_root_bracket(total / tau, 3, bits)
    r1_interval, r2_interval, radius_interval = r1[:2], r2[:2], radius[:2]
    single_volume = Q(4, 3) * total / tau
    big_lens = lens_interval(radius_interval, radius_interval, distance)
    first_lens = lens_interval(r1_interval, radius_interval, distance)
    second_lens = lens_interval(radius_interval, r2_interval, distance)
    # V(E)/pi = V(r1)/pi + V(r2)/pi + L(R,R)/pi - L(r1,R)/pi - L(R,r2)/pi.
    # For coincident centres, E is exactly B(x1,R).  Treat it separately:
    # interval arithmetic on the displayed cancellation would otherwise lose
    # the correlation between V(ri) and L(ri,R).
    if distance_squared == 0:
        coefficient_lower = coefficient_upper = single_volume
    else:
        coefficient_lower = max(Q(), single_volume + big_lens[0] - first_lens[1] - second_lens[1])
        coefficient_upper = single_volume + big_lens[1] - first_lens[0] - second_lens[0]
    if coefficient_lower > coefficient_upper:
        raise ArithmeticError("superlevel-volume interval reversed")
    quotient = (3 * tau * coefficient_lower / (4 * total), 3 * tau * coefficient_upper / (4 * total))
    def lens_record(item: tuple[Q, Q, str, str]) -> dict[str, Any]:
        return {**interval_show(item[:2]), "lower_geometry": item[2], "upper_geometry": item[3]}
    return {
        "status": "rigorous-two-atom-strict-superlevel-enclosure",
        "ambient_dimension": 3,
        "strict_open_ball": True,
        "tau": show(tau),
        "total_mass": show(total),
        "root_bits": bits,
        "atoms": [
            {"position": [show(a) for a in x1], "mass": show(mass1), "one_atom_radius_interval": interval_show(r1_interval), "root_exact": r1[2]},
            {"position": [show(a) for a in x2], "mass": show(mass2), "one_atom_radius_interval": interval_show(r2_interval), "root_exact": r2[2]},
        ],
        "pair_radius_interval": interval_show(radius_interval),
        "pair_radius_root_exact": radius[2],
        "center_distance_squared": show(distance_squared),
        "center_distance_interval": interval_show(distance),
        "distance_root_exact": distance[0] == distance[1],
        "lens_coefficients_over_pi": {
            "L_R_R": lens_record(big_lens),
            "L_r1_R": lens_record(first_lens),
            "L_R_r2": lens_record(second_lens),
        },
        "strict_superlevel_identity": "A1 union A2 union (B1(R) intersection B2(R)); boundaries are null",
        "collocated_reduction": distance_squared == 0,
        "volume_identity_over_pi": "V(r1)+V(r2)+L(R,R)-L(r1,R)-L(R,r2)",
        "strict_superlevel_volume_over_pi_interval": interval_show((coefficient_lower, coefficient_upper)),
        "normalized_weak_quotient_interval": interval_show(quotient),
        "strict_weak_quotient_above_one_certified": quotient[0] > 1,
        "normalization": "tau/omega_3 * |{M_B^c mu > tau/omega_3}| / mu(R), with omega_3=4*pi/3",
        "method": "dyadic directed square/cube-root brackets; monotone lens enclosure; exact rational 3-ball cap formula",
        "scope_limit": "Exactly two positive rational atoms in R^3. This is a finite atomic computation, not a weak-type bound for arbitrary measures.",
    }


def self_test() -> dict[str, Any]:
    # Four geometry branches and an independent cross-sectional integration.
    assert lens_coefficient(Q(1), Q(1), Q(2)) == (Q(), "external-tangent-or-disjoint")
    assert lens_coefficient(Q(1), Q(3), Q(2)) == (Q(4, 3), "internal-tangent-or-contained")
    assert lens_coefficient(Q(1), Q(3), Q())[0] == Q(4, 3)
    overlap, kind = lens_coefficient(Q(1), Q(1), Q(1))
    assert kind == "proper-overlap" and overlap == Q(5, 12)
    assert independent_sliced_lens_coefficient(Q(1), Q(1), Q(1)) == overlap
    unequal, _ = lens_coefficient(Q(3), Q(2), Q(4))
    assert independent_sliced_lens_coefficient(Q(3), Q(2), Q(4)) == unequal
    # The cube of the pair radius is exact, even with an irrational radius.
    coincident = certificate({"tau": 1, "root_bits": 32, "atoms": [
        {"position": [0, 0, 0], "mass": 1}, {"position": [0, 0, 0], "mass": 5}
    ]})
    assert not coincident["pair_radius_root_exact"]
    assert coincident["strict_superlevel_volume_over_pi_interval"] == {
        "lower": "8", "upper": "8", "direction": "lower <= exact <= upper"
    }
    separated = certificate({"tau": 1, "root_bits": 40, "atoms": [
        {"position": [0, 0, 0], "mass": 1}, {"position": [10, 0, 0], "mass": 1}
    ]})
    assert separated["lens_coefficients_over_pi"]["L_R_R"]["upper"] == "0"
    return {"status": "self-test", "tangent_checked": True, "collocated_checked": True,
            "proper_overlap_checked_by_independent_slices": True, "all_checks_passed": True}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result = self_test() if args.self_test else certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (ArithmeticError, OSError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
