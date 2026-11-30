#!/usr/bin/env python3
"""Check the exact finite hard-sphere collision sphere and plane identities."""

from fractions import Fraction
import json
from pathlib import Path
import sys


def vector(values, field):
    if not isinstance(values, list) or len(values) != 3:
        raise ValueError(f"{field} must be a three-coordinate vector")
    if any(type(value) not in (int, str) for value in values):
        raise ValueError(f"{field} coordinates must be integers or rational strings")
    return tuple(map(Fraction, values))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def collision_geometry(payload):
    if not isinstance(payload, dict) or ("normal" in payload) == ("outgoing" in payload):
        raise ValueError("supply exactly one of normal and outgoing")
    p = vector(payload.get("p"), "p")
    xi = vector(payload.get("xi"), "xi")
    relative = tuple(a - b for a, b in zip(p, xi))
    incoming_sum = tuple(a + b for a, b in zip(p, xi))
    incoming_gap_sq = dot(relative, relative)

    if "normal" in payload:
        normal = vector(payload["normal"], "normal")
        normal_sq = dot(normal, normal)
        if normal_sq == 0:
            raise ValueError("normal must be nonzero")
        multiplier = 2 * dot(relative, normal) / normal_sq
        reflected = tuple(g - multiplier * n for g, n in zip(relative, normal))
        v = tuple((a + b) / 2 for a, b in zip(incoming_sum, reflected))
    else:
        v = vector(payload["outgoing"], "outgoing")

    w = tuple(total - a for total, a in zip(incoming_sum, v))
    plane_normal = tuple(a - b for a, b in zip(v, p))
    plane_residual = dot(plane_normal, tuple(a - b for a, b in zip(xi, v)))
    gradient = tuple(a - b for a, b in zip(w, v))
    incoming_energy = dot(p, p) + dot(xi, xi)
    outgoing_energy = dot(v, v) + dot(w, w)
    valid = plane_residual == 0
    if outgoing_energy - incoming_energy != -2 * plane_residual:
        raise ArithmeticError("collision energy identity failed")
    if valid and dot(gradient, gradient) != incoming_gap_sq:
        raise ArithmeticError("sphere gradient identity failed")
    return {
        "outgoing": [str(a) for a in v],
        "partner": [str(a) for a in w],
        "plane_residual": str(plane_residual),
        "in_collision_sphere": valid,
        "sphere_radius_squared": str(incoming_gap_sq / 4),
        "sphere_defining_gradient_norm_squared": str(dot(gradient, gradient)),
        "plane_normal_norm_squared": str(dot(plane_normal, plane_normal)),
        "nonzero_incoming_relative_speed": incoming_gap_sq > 0,
        "incoming_energy": str(incoming_energy),
        "outgoing_energy": str(outgoing_energy),
        "large_incoming_speed_necessary_condition": 4 * max(dot(p, p), dot(xi, xi)) >= dot(v, v),
    }


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: check_collision_plane_geometry.py INPUT.json")
    result = collision_geometry(json.loads(Path(sys.argv[1]).read_text()))
    print(json.dumps(result, sort_keys=True))
    return 0 if result["in_collision_sphere"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, ZeroDivisionError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(2) from error
