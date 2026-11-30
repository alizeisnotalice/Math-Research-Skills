#!/usr/bin/env python3
"""Exact finite audit for a supplied signed-coordinate cube-shell isometry.

This is intentionally a finite certificate, not a proof of a sphere-isometry
extension theorem.  All arithmetic is rational.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


def vector(raw: object, dimension: int, label: str) -> tuple[Fraction, ...]:
    if not isinstance(raw, list) or len(raw) != dimension:
        raise ValueError(f"{label} must be a length-{dimension} vector")
    try:
        return tuple(Fraction(str(entry)) for entry in raw)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} has a non-rational coordinate") from exc


def linfty_norm(point: tuple[Fraction, ...]) -> Fraction:
    return max(abs(entry) for entry in point)


def distance(left: tuple[Fraction, ...], right: tuple[Fraction, ...]) -> Fraction:
    return linfty_norm(tuple(a - b for a, b in zip(left, right)))


def cube_shell(dimension: int) -> set[tuple[Fraction, ...]]:
    return {
        tuple(Fraction(entry) for entry in point)
        for point in itertools.product((-1, 0, 1), repeat=dimension)
        if max(abs(entry) for entry in point) == 1
    }


def signed_coordinate_map(
    data: dict[tuple[Fraction, ...], tuple[Fraction, ...]], dimension: int
) -> tuple[list[int], list[Fraction]]:
    permutation: list[int] = []
    signs: list[Fraction] = []
    for coordinate in range(dimension):
        unit = tuple(Fraction(int(index == coordinate)) for index in range(dimension))
        image = data[unit]
        support = [index for index, value in enumerate(image) if value]
        if len(support) != 1 or abs(image[support[0]]) != 1:
            raise ValueError("coordinate-unit image is not a signed coordinate unit")
        permutation.append(support[0])
        signs.append(image[support[0]])
    if len(set(permutation)) != dimension:
        raise ValueError("coordinate-unit images do not have distinct supports")
    return permutation, signs


def extension(
    point: tuple[Fraction, ...], permutation: list[int], signs: list[Fraction]
) -> tuple[Fraction, ...]:
    output = [Fraction(0) for _ in point]
    for source_coordinate, target_coordinate in enumerate(permutation):
        output[target_coordinate] = signs[source_coordinate] * point[source_coordinate]
    return tuple(output)


def audit(payload: object) -> tuple[int, int, list[int], list[Fraction]]:
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON value must be an object")
    dimension = payload.get("dimension")
    if not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    mapping_raw = payload.get("mapping")
    if not isinstance(mapping_raw, list):
        raise ValueError("mapping must be a list")

    mapping: dict[tuple[Fraction, ...], tuple[Fraction, ...]] = {}
    for index, row in enumerate(mapping_raw):
        if not isinstance(row, dict):
            raise ValueError(f"mapping[{index}] must be an object")
        source = vector(row.get("x"), dimension, f"mapping[{index}].x")
        target = vector(row.get("fx"), dimension, f"mapping[{index}].fx")
        if source in mapping:
            raise ValueError("domain shell point is duplicated")
        mapping[source] = target

    shell = cube_shell(dimension)
    if set(mapping) != shell:
        raise ValueError("mapping domain is not the complete {-1,0,1} cube shell")
    images = list(mapping.values())
    if set(images) != shell or len(set(images)) != len(images):
        raise ValueError("mapping image is not a bijection of the cube shell")

    ordered = sorted(shell)
    for source in ordered:
        antipode = tuple(-entry for entry in source)
        if mapping[antipode] != tuple(-entry for entry in mapping[source]):
            raise ValueError("sphere map fails exact antipode preservation")
    for left_index, left in enumerate(ordered):
        for right in ordered[left_index + 1 :]:
            if distance(left, right) != distance(mapping[left], mapping[right]):
                raise ValueError("sphere map fails exact pairwise distance preservation")

    permutation, signs = signed_coordinate_map(mapping, dimension)
    for source, target in mapping.items():
        if extension(source, permutation, signs) != target:
            raise ValueError("shell map disagrees with reconstructed signed-coordinate extension")

    ball_raw = payload.get("ball_points", [])
    if not isinstance(ball_raw, list):
        raise ValueError("ball_points must be a list")
    ball = [vector(point, dimension, f"ball_points[{index}]") for index, point in enumerate(ball_raw)]
    if any(linfty_norm(point) > 1 for point in ball):
        raise ValueError("ball_points contains a point outside the unit ball")
    images_ball = [extension(point, permutation, signs) for point in ball]
    for left_index, left in enumerate(ball):
        for right_index, right in enumerate(ball[left_index + 1 :], start=left_index + 1):
            if distance(left, right) != distance(images_ball[left_index], images_ball[right_index]):
                raise ValueError("reconstructed extension fails a supplied-ball distance check")
            midpoint = tuple((a + b) / 2 for a, b in zip(left, right))
            midpoint_image = extension(midpoint, permutation, signs)
            mean_image = tuple(
                (a + b) / 2 for a, b in zip(images_ball[left_index], images_ball[right_index])
            )
            if midpoint_image != mean_image:
                raise ValueError("reconstructed extension fails a supplied-ball midpoint check")
    return dimension, len(ball), permutation, signs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="JSON finite cube-shell datum")
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8") as handle:
            dimension, ball_count, permutation, signs = audit(json.load(handle))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"REJECT: {exc}")
        return 2
    shell_count = 3**dimension - 1
    pair_count = shell_count * (shell_count - 1) // 2
    print("ACCEPT: finite cube-shell datum agrees with the supplied signed-coordinate extension")
    print(f"dimension={dimension} shell_points={shell_count} shell_pairs={pair_count} ball_points={ball_count}")
    print(f"permutation={permutation} signs={[str(sign) for sign in signs]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
