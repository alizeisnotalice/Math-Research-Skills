#!/usr/bin/env python3
"""Certify a finite rational 2-D SOC outer approximation and one new cut.

For unit rational normals u, the cuts u^T x <= s are valid for
    L_3 = {(x,s): ||x||_2 <= s}.
On the s=1 slice, this verifier independently enumerates every feasible
intersection of two cut boundaries.  It thereby obtains the exact largest
square radius and polygon area of the finite outer approximation.  If a
candidate normal is supplied, it compares the old and new polygons exactly.
This checks a finite certificate; it does not establish a general MISOCP
algorithm, finite convergence, or a bound in dimensions other than two.
"""

from __future__ import annotations

import argparse
import functools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def q(value: Any) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError("all scalars must be integers or rational strings; floats are forbidden")
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError(f"not an exact rational: {value!r}")


def normal(raw: Any, name: str) -> tuple[Fraction, Fraction]:
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError(f"{name} must be a length-two rational list")
    answer = q(raw[0]), q(raw[1])
    if answer == (0, 0):
        raise ValueError(f"{name} must be nonzero")
    if answer[0] * answer[0] + answer[1] * answer[1] != 1:
        raise ValueError(f"{name} must have exact Euclidean norm one")
    return answer


def det(left: tuple[Fraction, Fraction], right: tuple[Fraction, Fraction]) -> Fraction:
    return left[0] * right[1] - left[1] * right[0]


def parse_normals(raw: Any, name: str) -> list[tuple[Fraction, Fraction]]:
    if not isinstance(raw, list) or len(raw) < 3:
        raise ValueError(f"{name} must contain at least three unit normals")
    answer = [normal(item, f"{name}[{index}]") for index, item in enumerate(raw)]
    if len(set(answer)) != len(answer):
        raise ValueError(f"{name} has duplicate normals")
    return answer


def zero_combination_witness(normals: list[tuple[Fraction, Fraction]]) -> list[str] | None:
    """Find a nonnegative two- or three-normal convex combination equal to zero."""
    for i, left in enumerate(normals):
        for right in normals[i + 1 :]:
            if left[0] + right[0] == 0 and left[1] + right[1] == 0:
                return ["1/2", "1/2"]
    for i in range(len(normals)):
        for j in range(i + 1, len(normals)):
            for k in range(j + 1, len(normals)):
                a, b, c = normals[i], normals[j], normals[k]
                denominator = det((a[0] - c[0], a[1] - c[1]), (b[0] - c[0], b[1] - c[1]))
                if denominator == 0:
                    continue
                alpha = det((-c[0], -c[1]), (b[0] - c[0], b[1] - c[1])) / denominator
                beta = det((a[0] - c[0], a[1] - c[1]), (-c[0], -c[1])) / denominator
                gamma = 1 - alpha - beta
                if alpha > 0 and beta > 0 and gamma > 0:
                    return [str(alpha), str(beta), str(gamma)]
    return None


def origin_is_strictly_in_convex_hull(normals: list[tuple[Fraction, Fraction]]) -> bool:
    """Use the exact boundary-direction test for strict containment of zero."""
    for unit in normals:
        boundary_direction = (-unit[1], unit[0])
        products = [boundary_direction[0] * other[0] + boundary_direction[1] * other[1] for other in normals]
        if all(value >= 0 for value in products) or all(value <= 0 for value in products):
            return False
    return True


def vertices(normals: list[tuple[Fraction, Fraction]]) -> list[tuple[Fraction, Fraction]]:
    """Enumerate feasible pair intersections of u_i^T x = u_j^T x = 1."""
    found: set[tuple[Fraction, Fraction]] = set()
    for i, left in enumerate(normals):
        for right in normals[i + 1 :]:
            denominator = det(left, right)
            if denominator == 0:
                continue
            point = ((right[1] - left[1]) / denominator, (left[0] - right[0]) / denominator)
            if all(unit[0] * point[0] + unit[1] * point[1] <= 1 for unit in normals):
                found.add(point)
    if len(found) < 3:
        raise ValueError("the unit slice has fewer than three vertices")
    return list(found)


def polygon_area(points: list[tuple[Fraction, Fraction]]) -> Fraction:
    center = (sum((point[0] for point in points), Fraction(0)) / len(points),
              sum((point[1] for point in points), Fraction(0)) / len(points))

    def half(point: tuple[Fraction, Fraction]) -> int:
        y, x = point[1] - center[1], point[0] - center[0]
        return 0 if y > 0 or (y == 0 and x >= 0) else 1

    def compare(left: tuple[Fraction, Fraction], right: tuple[Fraction, Fraction]) -> int:
        left_shift = (left[0] - center[0], left[1] - center[1])
        right_shift = (right[0] - center[0], right[1] - center[1])
        left_half, right_half = half(left), half(right)
        if left_half != right_half:
            return -1 if left_half < right_half else 1
        cross = det(left_shift, right_shift)
        if cross > 0:
            return -1
        if cross < 0:
            return 1
        return 0

    ordered = sorted(points, key=functools.cmp_to_key(compare))
    doubled = sum((ordered[i][0] * ordered[(i + 1) % len(ordered)][1]
                   - ordered[i][1] * ordered[(i + 1) % len(ordered)][0]
                   for i in range(len(ordered))), Fraction(0))
    return abs(doubled) / 2


def slice_certificate(normals: list[tuple[Fraction, Fraction]]) -> dict[str, Any]:
    witness = zero_combination_witness(normals)
    if witness is None:
        raise ValueError("cannot derive s >= 0: no nonnegative two- or three-normal zero combination")
    if not origin_is_strictly_in_convex_hull(normals):
        raise ValueError("cannot prove the slice bounded: zero is not strictly inside the convex hull of normals")
    points = vertices(normals)
    maximum = max((point[0] * point[0] + point[1] * point[1] for point in points))
    return {
        "unit_normals": len(normals),
        "zero_combination_weights": witness,
        "strict_origin_convex_hull_test": "passed",
        "vertices_enumerated": len(points),
        "outer_radius_squared": str(maximum),
        "unit_slice_area": str(polygon_area(points)),
        "vertices": [[str(x), str(y)] for x, y in sorted(points)],
    }


def claimed_equal(payload: dict[str, Any], key: str, actual: str) -> None:
    if key in payload and q(payload[key]) != q(actual):
        raise ValueError(f"{key}={payload[key]} disagrees with exact enumeration {actual}")


def verify(payload: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON must be an object")
    if "existing_normals" in payload or "candidate_normal" in payload:
        old = parse_normals(payload.get("existing_normals"), "existing_normals")
        candidate = normal(payload.get("candidate_normal"), "candidate_normal")
        if candidate in old:
            raise ValueError("candidate_normal duplicates an existing normal")
        before = slice_certificate(old)
        after = slice_certificate(old + [candidate])
        old_vertices = [(q(point[0]), q(point[1])) for point in before["vertices"]]
        maximum_violation = max((candidate[0] * point[0] + candidate[1] * point[1] - 1 for point in old_vertices))
        reduction = q(before["unit_slice_area"]) - q(after["unit_slice_area"])
        if payload.get("require_candidate_cut", False) and maximum_violation <= 0:
            raise ValueError("candidate_normal is redundant on the old unit slice")
        claimed_equal(payload, "claimed_outer_radius_squared", after["outer_radius_squared"])
        claimed_equal(payload, "claimed_area_reduction", str(reduction))
        return {
            "status": "verified-rational-soc-outer-approximation",
            "method": "exact Fraction arithmetic, strict-origin witness, and independent pair-intersection enumeration",
            "cone_inclusion": "L_3 is contained in every listed cut u^T x <= s by Cauchy--Schwarz; the zero combination forces s >= 0",
            "before": before,
            "after": after,
            "candidate_maximum_old_vertex_violation": str(maximum_violation),
            "candidate_is_nonredundant_on_unit_slice": maximum_violation > 0,
            "unit_slice_area_reduction": str(reduction),
            "scope": "the stated two-dimensional finite SOC cut sets and their s=1 slices",
            "not_certified": "finite-time MISOCP convergence, a higher-dimensional radius, numerical solver tolerances, or a global objective bound",
        }
    certificate = slice_certificate(parse_normals(payload.get("normals"), "normals"))
    claimed_equal(payload, "claimed_outer_radius_squared", certificate["outer_radius_squared"])
    return {
        "status": "verified-rational-soc-outer-approximation",
        "method": "exact Fraction arithmetic, strict-origin witness, and independent pair-intersection enumeration",
        "cone_inclusion": "L_3 is contained in every listed cut u^T x <= s by Cauchy--Schwarz; the zero combination forces s >= 0",
        "certificate": certificate,
        "scope": "the stated two-dimensional finite SOC cut set and its s=1 slice",
        "not_certified": "finite-time MISOCP convergence, a higher-dimensional radius, numerical solver tolerances, or a global objective bound",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON finite-cut certificate")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        result = verify(payload)
    except (OSError, json.JSONDecodeError, ValueError, ZeroDivisionError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
