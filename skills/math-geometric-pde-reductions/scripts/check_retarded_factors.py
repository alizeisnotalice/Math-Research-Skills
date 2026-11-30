#!/usr/bin/env python3
"""Check finite rational light-cone data and the source/receiver Jacobian factors."""

from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("inputs must be integers or rational strings")
    return Fraction(value)


def vector(value, field):
    if not isinstance(value, list) or len(value) != 3:
        raise ValueError(f"{field} must be a three-coordinate vector")
    return tuple(map(rational, value))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def retarded_factors(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    t = rational(data.get("receiver_time"))
    s = rational(data.get("source_time"))
    radius = t - s
    if radius <= 0:
        raise ValueError("the retarded radius t-s must be positive")
    receiver_position = vector(data.get("receiver_position"), "receiver_position")
    source_position = vector(data.get("source_position"), "source_position")
    direction = tuple((x - y) / radius for x, y in zip(receiver_position, source_position))
    if dot(direction, direction) != 1:
        raise ValueError("the points do not satisfy the null-cone relation")
    receiver_velocity = vector(data.get("receiver_velocity"), "receiver_velocity")
    source_velocity = vector(data.get("source_velocity"), "source_velocity")
    if dot(receiver_velocity, receiver_velocity) >= 1 or dot(source_velocity, source_velocity) >= 1:
        raise ValueError("both velocities must be strictly subluminal")
    receiver_factor = 1 - dot(direction, receiver_velocity)
    source_factor = 1 - dot(direction, source_velocity)
    if min(receiver_factor, source_factor) <= 0:
        raise ArithmeticError("a subluminal velocity gave a nonpositive cone factor")
    return {
        "radius": str(radius),
        "direction": [str(coordinate) for coordinate in direction],
        "receiver_factor_D": str(receiver_factor),
        "source_factor_d": str(source_factor),
        "ds_dt": str(receiver_factor / source_factor),
        "dt_ds": str(source_factor / receiver_factor),
        "fixed_source_time_spatial_jacobian": str(radius**2 * receiver_factor),
    }


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: check_retarded_factors.py INPUT.json")
    result = retarded_factors(json.loads(Path(sys.argv[1]).read_text()))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ZeroDivisionError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(2) from error
