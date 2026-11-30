#!/usr/bin/env python3
"""Certify a normalized all-radius maximal height band on a rational box."""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("coordinates, masses and levels must be exact rational values")
    return Fraction(value)


def box_bounds(box):
    if not isinstance(box, list) or not box:
        raise ValueError("box must contain a nonempty list of coordinate intervals")
    result = []
    for interval in box:
        if not isinstance(interval, list) or len(interval) != 2:
            raise ValueError("coordinate intervals must be pairs")
        lower, upper = map(rational, interval)
        if lower > upper:
            raise ValueError("coordinate interval is reversed")
        result.append((lower, upper))
    return result


def distance_bounds_squared(point, box):
    lower = upper = Fraction()
    for p, (a, b) in zip(point, box):
        nearest = max(a-p, p-b, Fraction())
        farthest = max(abs(a-p), abs(b-p))
        lower += nearest**2
        upper += farthest**2
    return lower, upper


def best_squared_profile(grouped_masses, dimension):
    """An empty squared value represents +infinity at distance zero."""
    accumulated = Fraction()
    best = Fraction()
    for distance, mass in sorted(grouped_masses.items()):
        accumulated += mass
        if distance == 0:
            return None
        best = max(best, accumulated**2 / distance**dimension)
    return best


def certify(payload):
    if not isinstance(payload, dict):
        raise ValueError("top-level input must be a JSON object")
    box = box_bounds(payload.get("box"))
    low, cap = map(rational, (payload.get("tau"), payload.get("cap")))
    if not 0 < low <= cap:
        raise ValueError("require 0 < tau <= cap")
    sources = payload.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("sources must be a nonempty list")
    nearest_masses = defaultdict(Fraction)
    farthest_masses = defaultdict(Fraction)
    for item in sources:
        if not isinstance(item, dict):
            raise ValueError("each source must be a location and mass object")
        coordinates = item.get("position")
        if not isinstance(coordinates, list) or len(coordinates) != len(box):
            raise ValueError("source position dimension does not match the box")
        point = [rational(coordinate) for coordinate in coordinates]
        mass = rational(item.get("mass"))
        if mass <= 0:
            raise ValueError("every source mass must be strictly positive")
        nearest, farthest = distance_bounds_squared(point, box)
        nearest_masses[nearest] += mass
        farthest_masses[farthest] += mass
    lower = best_squared_profile(farthest_masses, len(box))
    upper = best_squared_profile(nearest_masses, len(box))
    strict_lower = lower is None or lower > low**2
    weak_upper = upper is not None and upper <= cap**2
    return {
        "dimension":len(box),
        "lower_bound_squared":None if lower is None else str(lower),
        "upper_bound_squared":None if upper is None else str(upper),
        "all_centers_above_tau":strict_lower,
        "all_centers_at_most_cap":weak_upper,
        "height_band_certified":strict_lower and weak_upper,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = certify(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result,sort_keys=True))
    return 0 if result["height_band_certified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
