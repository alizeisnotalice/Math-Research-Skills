#!/usr/bin/env python3
"""Certify the least radius and strict capture of a specified finite atom set."""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path

from certify_ball_affine_support import dot, rational, render, subtract, vector
from solve_ball_fixed_source_budget import solve_square


def support_ball(points, support):
    """Return the circumcenter of a supporting simplex if it certifies the ball."""
    origin = points[support[0]]
    directions = [subtract(points[index], origin) for index in support[1:]]
    gram = [[dot(left, right) for right in directions] for left in directions]
    rhs = [dot(direction, direction) / 2 for direction in directions]
    coefficients = solve_square(gram, rhs) if directions else []
    if coefficients is None:
        return None
    weights = [1 - sum(coefficients, Q()), *coefficients]
    if any(weight <= 0 for weight in weights):
        return None
    center = tuple(sum((weight * points[index][axis]
                        for index, weight in zip(support, weights, strict=True)), Q())
                   for axis in range(len(origin)))
    displacements = [subtract(point, center) for point in points]
    distances = [dot(delta, delta) for delta in displacements]
    radius_squared = distances[support[0]]
    if any(distances[index] != radius_squared for index in support) or max(distances) > radius_squared:
        return None
    return center, radius_squared, weights, distances


def parse(payload):
    if not isinstance(payload, dict) or not {"sources", "tau"} <= set(payload) <= {"sources", "tau", "support_indices"}:
        raise ValueError("provide sources, tau and optionally support_indices")
    sources = payload["sources"]
    if not isinstance(sources, list) or not sources:
        raise ValueError("sources must be a nonempty list")
    if any(not isinstance(item, dict) or set(item) != {"position", "mass"} for item in sources):
        raise ValueError("every source needs position and mass")
    first = sources[0]["position"]
    if not isinstance(first, list) or not first:
        raise ValueError("every source must have the same positive position dimension")
    points = [vector(item["position"], len(first), f"sources[{i}].position")
              for i, item in enumerate(sources)]
    masses = [rational(item["mass"], f"sources[{i}].mass") for i, item in enumerate(sources)]
    tau = rational(payload["tau"], "tau")
    if tau <= 0 or any(mass <= 0 for mass in masses):
        raise ValueError("tau and all masses must be positive")
    support = payload.get("support_indices")
    if "support_indices" in payload:
        if (not isinstance(support, list) or not 1 <= len(support) <= len(first) + 1
                or any(type(i) is not int or not 0 <= i < len(points) for i in support)
                or len(set(support)) != len(support)):
            raise ValueError("support_indices must be 1 to dimension+1 distinct zero-based indices")
    return points, sum(masses, Q()), tau, support


def certificate(payload):
    points, total_mass, tau, support = parse(payload)
    dimension = len(points[0])
    tested = 0
    if support is not None:
        result = support_ball(points, support)
        tested = 1
        if result is None:
            raise ValueError("supplied indices do not certify a supporting simplex")
    else:
        result = None
        first_index = {}
        for index, point in enumerate(points):
            first_index.setdefault(point, index)
        unique_indices = tuple(first_index.values())
        for size in range(1, min(dimension + 1, len(unique_indices)) + 1):
            for subset in combinations(unique_indices, size):
                tested += 1
                result = support_ball(points, subset)
                if result is not None:
                    support = subset
                    break
            if result is not None:
                break
        if result is None:
            raise ArithmeticError("no support ball found for these points")
    center, radius_squared, weights, distances = result
    limit = total_mass**2
    minimum = tau**2 * radius_squared**dimension
    gap = limit - minimum
    open_witness = None
    if gap > 0:
        slope_bound = tau**2 * dimension * (radius_squared + 1)**(dimension - 1)
        increment = min(Q(1), gap / (2 * slope_bound))
        open_witness = radius_squared + increment
        if not radius_squared < open_witness or tau**2 * open_witness**dimension >= limit:
            raise ArithmeticError("invalid open-ball witness")
    return render({
        "dimension": dimension,
        "center": center,
        "minimum_closed_radius_squared": radius_squared,
        "support_indices": support,
        "support_weights": weights,
        "distance_squares": distances,
        "tested_supports": tested,
        "total_mass": total_mass,
        "tau": tau,
        "minimum_threshold_lhs": minimum,
        "mass_squared": limit,
        "strict_capture_possible": gap > 0,
        "open_witness_radius_squared": open_witness,
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
