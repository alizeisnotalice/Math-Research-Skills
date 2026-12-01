#!/usr/bin/env python3
"""Certify the optimal separation of two equal atoms for the R^3 ball model.

The certificate concerns only two equal positive atoms, normalized so that an
individual capture radius is one.  It reports rational directed enclosures of
the algebraic maximizer and of the associated normalized weak quotient.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from enclose_two_atom_superlevel_volume_3d import positive_root_bracket


Q = Fraction


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def record(value: tuple[Q, Q]) -> dict[str, str]:
    return {"lower": show(value[0]), "upper": show(value[1]), "direction": "lower <= exact <= upper"}


def square_root(value: Q, bits: int) -> tuple[Q, Q]:
    lower, upper, _ = positive_root_bracket(value, 2, bits)
    return lower, upper


def parse(payload: Any) -> int:
    if not isinstance(payload, dict) or set(payload) - {"root_bits"}:
        raise ValueError("input accepts only optional integer root_bits")
    bits = payload.get("root_bits", 128)
    if type(bits) is not int or not 16 <= bits <= 4096:
        raise ValueError("root_bits must be an integer in [16,4096]")
    return bits


def product(left: tuple[Q, Q], right: tuple[Q, Q]) -> tuple[Q, Q]:
    # Every interval used here is nonnegative.
    if left[0] < 0 or right[0] < 0:
        raise ValueError("this directed product expects nonnegative intervals")
    return left[0] * right[0], left[1] * right[1]


def g_interval(c: tuple[Q, Q], z: tuple[Q, Q]) -> tuple[Q, Q]:
    """Natural directed interval for G=-4/3+z-z^3/12+a/(2z)."""
    if z[0] <= 0:
        raise ValueError("middle-interval G requires positive z")
    u = (c[0] * c[0] - 1, c[1] * c[1] - 1)
    a = product(u, u)
    lower = -Q(4, 3) + z[0] - z[1] ** 3 / 12 + a[0] / (2 * z[1])
    upper = -Q(4, 3) + z[1] - z[0] ** 3 / 12 + a[1] / (2 * z[0])
    return lower, upper


def quotient_interval(g: tuple[Q, Q]) -> tuple[Q, Q]:
    return 1 + 3 * g[0] / 8, 1 + 3 * g[1] / 8


def critical_quotient_interval(z_star: tuple[Q, Q]) -> tuple[Q, Q]:
    """Tight interval for Q(z*) using G'(z*)=0.

    At the upper critical point, (c^2-1)^2=2z^2-z^4/2, so
    Q(z*)=1/2+3z*/4-z*^3/8.  This function is decreasing for z*>sqrt(2),
    which is separately certified below; reverse the endpoint substitution.
    """
    value = lambda z: Q(1, 2) + 3 * z / 4 - z ** 3 / 8
    return value(z_star[1]), value(z_star[0])


def algebraic_intervals(bits: int) -> dict[str, tuple[Q, Q]]:
    c = positive_root_bracket(Q(2), 3, bits)[:2]
    c_squared = product(c, c)
    u = (c_squared[0] - 1, c_squared[1] - 1)
    a = product(u, u)
    discriminant = (4 - 2 * a[1], 4 - 2 * a[0])
    if discriminant[0] <= 0:
        raise ArithmeticError("critical-point discriminant must be positive")
    radical = square_root(discriminant[0], bits)[0], square_root(discriminant[1], bits)[1]
    z_minus = square_root(2 - radical[1], bits)[0], square_root(2 - radical[0], bits)[1]
    z_star = square_root(2 + radical[0], bits)[0], square_root(2 + radical[1], bits)[1]
    return {
        "c": c, "a": a, "discriminant": discriminant, "sqrt_discriminant": radical,
        "z_minus": z_minus, "z_star": z_star,
        "c_minus_one": (c[0] - 1, c[1] - 1),
        "c_plus_one": (c[0] + 1, c[1] + 1),
        "two_c": (2 * c[0], 2 * c[1]),
    }


def certificate(payload: Any) -> dict[str, Any]:
    bits = parse(payload)
    box = algebraic_intervals(bits)
    c, a, z_minus, z_star = box["c"], box["a"], box["z_minus"], box["z_star"]
    # z=2 is an exact, interior strict witness: G(2)=a/4.
    witness_g = a[0] / 4, a[1] / 4
    optimum_g = g_interval(c, z_star)
    optimum_q = critical_quotient_interval(z_star)
    boundary_g = {
        "z=0": (Q(), Q()),
        "z=c-1": g_interval(c, box["c_minus_one"]),
        "z=c+1": g_interval(c, box["c_plus_one"]),
        "z=2c": (Q(), Q()),
    }
    location_certified = (
        box["c_minus_one"][1] < z_minus[0] < z_minus[1] < z_star[0] < z_star[1] < box["c_plus_one"][0]
    )
    # The signs below are a directed rational check of all potential global
    # competitors: the left tail is at most G(0)=0, the far right tail is zero,
    # and the remaining tail decreases from c+1.  Inside the middle interval
    # z_minus is a minimum and z_star is the only maximum.
    boundary_dominated = (
        all(value[1] < optimum_g[0] for value in boundary_g.values())
        and optimum_g[0] > witness_g[1] > 0
    )
    return {
        "status": "rigorous-equal-two-atom-separation-optimizer",
        "ambient_dimension": 3,
        "scope": "Two equal positive atoms only; unit one-atom radius; all center separations z>=0.",
        "root_bits": bits,
        "normalization": "r=1, c=2^(1/3), z=separation/r, quotient=1+3G/8",
        "middle_interval": "c-1 < z < c+1",
        "middle_formula": "G=-4/3+z-z^3/12+(c^2-1)^2/(2z)",
        "derivative": "G'=1-z^2/4-(c^2-1)^2/(2z^2)",
        "global_maximizer": {
            "exact": "z*=sqrt(2+sqrt(4-2(c^2-1)^2))",
            "interval": record(z_star),
            "other_critical_point_interval": record(z_minus),
            "middle_location_certified": location_certified,
        },
        "algebraic_parameters": {key: record(box[key]) for key in ("c", "a", "discriminant", "sqrt_discriminant")},
        "G_at_global_maximizer_interval": record(optimum_g),
        "normalized_weak_quotient_at_global_maximizer_interval": record(optimum_q),
        "critical_value_identity": "At z*, (c^2-1)^2=2z*^2-z*^4/2 and quotient=1/2+3z*/4-z*^3/8; this is decreasing because z*>sqrt(2).",
        "strictly_above_one_certified": optimum_q[0] > 1,
        "strict_witness_z=2": {
            "G_interval": record(witness_g),
            "quotient_interval": record(quotient_interval(witness_g)),
            "identity": "G(2)=(c^2-1)^2/4>0",
        },
        "boundary_G_intervals": {key: record(value) for key, value in boundary_g.items()},
        "all_boundary_competitors_strictly_below_optimizer_certified": boundary_dominated,
        "tail_argument": (
            "On [0,c-1], G=L(c,c)-8/3 is nonincreasing and at most G(0)=0. "
            "On [c+1,2c], G=L(c,c) is decreasing; on [2c,infinity), G=0."
        ),
        "proof_route": (
            "In the middle interval, multiply G' by 4z^2: its roots in z^2 are "
            "2-sqrt(4-2(c^2-1)^2) and 2+sqrt(4-2(c^2-1)^2).  "
            "Their sign pattern makes the first point a minimum and z* a maximum. "
            "Directed rational boxes certify the stated location and every boundary comparison."
        ),
        "scope_limit": "This optimizes the exact two-equal-atom R^3 model only; it is not a weak-type theorem for arbitrary measures or dimensions.",
    }


def self_test() -> dict[str, Any]:
    result = certificate({"root_bits": 64})
    assert result["middle_formula"].startswith("G=-4/3")
    assert result["global_maximizer"]["middle_location_certified"]
    assert result["strictly_above_one_certified"]
    assert result["all_boundary_competitors_strictly_below_optimizer_certified"]
    assert result["boundary_G_intervals"]["z=0"]["upper"] == "0"
    return {"status": "self-test", "all_checks_passed": True, "directed_optimizer_and_boundaries_checked": True}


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
