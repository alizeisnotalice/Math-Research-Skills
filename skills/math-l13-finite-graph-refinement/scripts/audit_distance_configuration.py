#!/usr/bin/env python3
"""Audit exact finite distance data used by several discrete-geometry interfaces."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import sys
from itertools import combinations
from typing import Any, Sequence


Point = tuple[Fraction, ...]


def fraction(value: Any) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError("coordinates and radius_squared must be integers or rational strings")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational value {value!r}") from exc


def parse_points(value: Any, name: str) -> list[Point]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{name} must be a nonempty list of coordinate vectors")
    if not all(isinstance(row, list) and row for row in value):
        raise ValueError(f"each {name} coordinate vector must be a nonempty list")
    points = [tuple(fraction(entry) for entry in row) for row in value]
    dimension = len(points[0])
    if any(len(point) != dimension for point in points):
        raise ValueError(f"all {name} must have one common dimension")
    if len(set(points)) != len(points):
        raise ValueError(f"{name} must be pairwise distinct")
    return points


def squared_distance(left: Point, right: Point) -> Fraction:
    return sum((x - y) ** 2 for x, y in zip(left, right))


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def separator_value(anchor: Point, point: Point, distances: Sequence[Fraction]) -> Fraction:
    value = Fraction(1)
    for distance in distances:
        value *= (squared_distance(point, anchor) - distance) / (-distance)
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description="Exact finite distance, coloring, and circle-incidence audit.")
    parser.add_argument("input", help="JSON configuration")
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError("top-level JSON value must be an object")
        points = parse_points(data.get("points"), "points")
        centers = parse_points(data.get("centers", data["points"]), "centers")
        if len(centers[0]) != len(points[0]):
            raise ValueError("points and centers must have the same dimension")
        radius_squared = fraction(data.get("radius_squared", 1))
        if radius_squared <= 0:
            raise ValueError("radius_squared must be positive")

        point_distances = sorted({squared_distance(left, right) for left, right in combinations(points, 2)})
        unit_edges = [
            [left, right]
            for left, right in combinations(range(len(points)), 2)
            if squared_distance(points[left], points[right]) == radius_squared
        ]
        separator_table = [
            [display(separator_value(anchor, point, point_distances)) for point in points]
            for anchor in points
        ]
        separator_identity = all(
            separator_table[anchor][point] == ("1" if anchor == point else "0")
            for anchor in range(len(points)) for point in range(len(points))
        )

        colors = data.get("colors")
        if colors is not None and (not isinstance(colors, list) or len(colors) != len(points)):
            raise ValueError("colors must be a list with one label per point")
        coloring_proper = None if colors is None else all(colors[left] != colors[right] for left, right in unit_edges)

        incidence = [
            [point_index, center_index]
            for point_index, point in enumerate(points)
            for center_index, center in enumerate(centers)
            if squared_distance(point, center) == radius_squared
        ]
        if len(points[0]) == 2:
            point_pair_center_counts = [
                sum(
                    squared_distance(points[left], center) == radius_squared
                    and squared_distance(points[right], center) == radius_squared
                    for center in centers
                )
                for left, right in combinations(range(len(points)), 2)
            ]
            center_pair_point_counts = [
                sum(
                    squared_distance(point, centers[left]) == radius_squared
                    and squared_distance(point, centers[right]) == radius_squared
                    for point in points
                )
                for left, right in combinations(range(len(centers)), 2)
            ]
            geometry = {
                "max_centers_through_a_supplied_point_pair": max(point_pair_center_counts, default=0),
                "max_supplied_points_on_a_circle_pair": max(center_pair_point_counts, default=0),
                "pair_bounds_hold": max(point_pair_center_counts, default=0) <= 2
                and max(center_pair_point_counts, default=0) <= 2,
            }
        else:
            geometry = None

        result = {
            "dimension": len(points[0]),
            "distance_class_count": len(point_distances),
            "distance_squares": [display(value) for value in point_distances],
            "input_point_count": len(points),
            "point_center_incidence_count": len(incidence),
            "proper_coloring_of_supplied_radius_graph": coloring_proper,
            "radius_squared": display(radius_squared),
            "separator_degree_bound": 2 * len(point_distances),
            "separator_identity_on_supplied_sample": separator_identity,
            "separator_value_table": separator_table,
            "supplied_unit_edges": unit_edges,
            "unit_circle_pair_incidence_check": geometry,
        }
        json.dump(result, sys.stdout, indent=2, sort_keys=True)
        sys.stdout.write("\n")
        return 0
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
