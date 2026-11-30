#!/usr/bin/env python3
"""Check finite certificates used in common-parameter and sampling transfer."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def q(value: object) -> Fraction:
    if type(value) not in (int, str):
        raise ValueError("numbers must be integers or exact rational strings")
    return Fraction(value)


def probability(weights: object) -> list[Fraction]:
    if not isinstance(weights, list) or not weights:
        raise ValueError("weights must be a nonempty list")
    result = [q(value) for value in weights]
    if any(value < 0 for value in result) or sum(result) != 1:
        raise ValueError("weights must be nonnegative and sum exactly to one")
    return result


def pseudo_metric(rows: object, size: int) -> list[list[Fraction]]:
    if not isinstance(rows, list) or len(rows) != size:
        raise ValueError("distance matrix has the wrong number of rows")
    matrix = [[q(value) for value in row] for row in rows]
    if any(len(row) != size for row in matrix):
        raise ValueError("distance matrix has the wrong number of columns")
    for i in range(size):
        if matrix[i][i] != 0:
            raise ValueError("distance matrix diagonal must vanish")
        for j in range(size):
            if matrix[i][j] < 0 or matrix[i][j] != matrix[j][i]:
                raise ValueError("distance matrix must be symmetric and nonnegative")
            for k in range(size):
                if matrix[i][k] > matrix[i][j] + matrix[j][k]:
                    raise ValueError("distance matrix violates the triangle inequality")
    return matrix


def common_parameter(data: dict) -> dict:
    weights = probability(data.get("weights"))
    left = pseudo_metric(data.get("left_distances"), len(weights))
    right = pseudo_metric(data.get("right_distances"), len(weights))
    error = max(abs(left[i][j] - right[i][j]) for i in range(len(weights)) for j in range(len(weights)))
    bound = error / 2
    claimed = q(data["claimed_ghp_upper_bound"])
    if bound > claimed:
        raise ValueError(f"common-parameter bound {bound} exceeds claimed upper bound {claimed}")
    return {
        "mode": "common-parameter",
        "array_error": str(error),
        "certified_ghp_upper_bound": str(bound),
        "claimed_ghp_upper_bound": str(claimed),
    }


def empirical_cover(data: dict) -> dict:
    weights = probability(data.get("weights"))
    metric = pseudo_metric(data.get("distances"), len(weights))
    centers = data.get("centers")
    observations = data.get("observations")
    if not isinstance(centers, list) or not centers or not isinstance(observations, list) or not observations:
        raise ValueError("centers and observations must be nonempty lists")
    if any(type(i) is not int or i < 0 or i >= len(weights) for i in centers + observations):
        raise ValueError("center and observation indices must be valid integers")
    radius = max(min(metric[x][center] for center in centers) for x in range(len(weights)))
    cell_mass = [Fraction() for _ in centers]
    observed_mass = [Fraction() for _ in centers]
    for x, mass in enumerate(weights):
        cell_mass[min(range(len(centers)), key=lambda j: (metric[x][centers[j]], j))] += mass
    for x in observations:
        observed_mass[min(range(len(centers)), key=lambda j: (metric[x][centers[j]], j))] += Fraction(1, len(observations))
    variation = sum(abs(a - b) for a, b in zip(cell_mass, observed_mass)) / 2
    bound = 2 * radius + variation
    claimed = q(data["claimed_prokhorov_upper_bound"])
    if bound > claimed:
        raise ValueError(f"covering certificate gives {bound}, exceeding claimed upper bound {claimed}")
    return {
        "mode": "empirical-cover",
        "cover_radius": str(radius),
        "cell_total_variation": str(variation),
        "certified_prokhorov_upper_bound": str(bound),
        "claimed_prokhorov_upper_bound": str(claimed),
    }


def certificate(data: object) -> dict:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    mode = data.get("mode")
    if mode == "common-parameter":
        return common_parameter(data)
    if mode == "empirical-cover":
        return empirical_cover(data)
    raise ValueError("mode must be common-parameter or empirical-cover")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
