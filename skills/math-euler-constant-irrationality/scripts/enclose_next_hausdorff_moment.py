#!/usr/bin/env python3
"""Enclose the next moment of a declared positive measure on [0, 1]."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be an exact rational") from error


def determinant(matrix: list[list[Q]]) -> Q:
    """Exact Gaussian elimination with no pivoting assumption."""
    work = [row[:] for row in matrix]
    value = Q(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            value = -value
        entry = work[column][column]
        value *= entry
        for row in range(column + 1, len(work)):
            if not work[row][column]:
                continue
            scale = work[row][column] / entry
            for index in range(column + 1, len(work)):
                work[row][index] -= scale * work[column][index]
            work[row][column] = Q(0)
    return value


def solve(matrix: list[list[Q]], right: list[Q]) -> list[Q]:
    size = len(right)
    work = [row[:] + [right[index]] for index, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            raise ValueError("the weighted Hankel system is singular")
        work[column], work[pivot] = work[pivot], work[column]
        entry = work[column][column]
        work[column] = [value / entry for value in work[column]]
        for row in range(size):
            if row == column or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [value - scale * basis for value, basis in zip(work[row], work[column], strict=True)]
    return [work[row][-1] for row in range(size)]


def multiply(left: list[Q], right: list[Q]) -> list[Q]:
    product = [Q(0)] * (len(left) + len(right) - 1)
    for i, value in enumerate(left):
        for j, other in enumerate(right):
            product[i + j] += value * other
    return product


def weighted_moment(moments: list[Q], weight: list[Q], index: int) -> Q:
    return sum((coefficient * moments[index + degree]
                for degree, coefficient in enumerate(weight) if coefficient), Q(0))


def strict_hankel_check(moments: list[Q], weight: list[Q], size: int,
                         label: str) -> dict[str, Any]:
    """Check a truncated Hausdorff localizing matrix by its leading minors."""
    if size == 0:
        return {"weight": label, "size": 0, "leading_minors": []}
    matrix = [[weighted_moment(moments, weight, i + j) for j in range(size)]
              for i in range(size)]
    minors = [determinant([row[:width] for row in matrix[:width]])
              for width in range(1, size + 1)]
    if any(value <= 0 for value in minors):
        raise ValueError(f"the declared positive measure fails the strict {label} Hausdorff test")
    return {"weight": label, "size": size, "leading_minors": [text(value) for value in minors]}


def strict_hausdorff_checks(moments: list[Q]) -> list[dict[str, Any]]:
    """Test exactly the localizing matrices determined by the known degree."""
    order = len(moments)
    if order % 2:
        # Known degree 2k.  Check H_{k+1} and z(1-z)H_k.
        k = (order - 1) // 2
        return [
            strict_hankel_check(moments, [Q(1)], k + 1, "1"),
            strict_hankel_check(moments, [Q(0), Q(1), Q(-1)], k, "z(1-z)"),
        ]
    # Known degree 2k+1.  Check zH_{k+1} and (1-z)H_{k+1}.
    k = order // 2 - 1
    return [
        strict_hankel_check(moments, [Q(0), Q(1)], k + 1, "z"),
        strict_hankel_check(moments, [Q(1), Q(-1)], k + 1, "1-z"),
    ]


def monic_orthogonal(moments: list[Q], weight: list[Q], degree: int) -> tuple[list[Q], list[Q]]:
    if degree == 0:
        return [Q(1)], []
    matrix = [[weighted_moment(moments, weight, i + j) for j in range(degree)]
              for i in range(degree)]
    minors = [determinant([row[:size] for row in matrix[:size]]) for size in range(1, degree + 1)]
    if any(value <= 0 for value in minors):
        raise ValueError("the declared positive measure fails a required strict weighted Hankel minor")
    right = [-weighted_moment(moments, weight, i + degree) for i in range(degree)]
    return solve(matrix, right) + [Q(1)], minors


def polynomial_bound(moments: list[Q], weight: list[Q], degree: int) -> dict[str, Any]:
    polynomial, minors = monic_orthogonal(moments, weight, degree)
    square = multiply(polynomial, polynomial)
    certificate = multiply(weight, square)
    order = len(moments)
    if len(certificate) != order + 1 or abs(certificate[-1]) != 1:
        raise ValueError("the selected polynomial does not have the required next-moment degree")
    known = sum((coefficient * moments[index] for index, coefficient in enumerate(certificate[:-1])), Q(0))
    bound = -known / certificate[-1]
    return {
        "value": bound,
        "monic_polynomial": [text(value) for value in polynomial],
        "test_polynomial": [text(value) for value in certificate],
        "weighted_hankel_leading_minors": [text(value) for value in minors],
    }


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    required = {"moments", "positive_density_on_open_unit_interval"}
    optional = {"affine_gamma_form"}
    if not isinstance(raw, dict) or not required <= set(raw) <= required | optional:
        raise ValueError("input must contain moments and positive_density_on_open_unit_interval, with optional affine_gamma_form")
    if raw["positive_density_on_open_unit_interval"] is not True:
        raise ValueError("this certificate requires a declared strictly positive density on (0,1)")
    values = raw["moments"]
    if not isinstance(values, list) or not values:
        raise ValueError("moments must be a nonempty list")
    moments = [rational(value, f"moments[{index}]") for index, value in enumerate(values)]
    if moments[0] <= 0:
        raise ValueError("the zeroth moment must be positive")
    hausdorff = strict_hausdorff_checks(moments)
    order = len(moments)
    half = order // 2
    if order % 2:
        settings = (([Q(0), Q(1)], half, "lower"), ([Q(1), Q(-1)], half, "upper"))
    else:
        settings = (([Q(1)], half, "lower"), ([Q(0), Q(1), Q(-1)], half - 1, "upper"))
    bounds: dict[str, dict[str, Any]] = {}
    for weight, degree, label in settings:
        result = polynomial_bound(moments, weight, degree)
        bounds[label] = result
    lower, upper = bounds["lower"]["value"], bounds["upper"]["value"]
    if not lower < upper:
        raise ValueError("the two extremal certificates do not give a strict interval")
    if upper - lower > Q(4) ** (1 - order) * moments[0]:
        raise ValueError("the universal Chebyshev width bound failed")
    output: dict[str, Any] = {
        "status": "certified-next-hausdorff-moment-interval",
        "known_moment_order": order - 1,
        "declared_measure_scope": "a finite positive measure with density strictly positive on (0,1)",
        "known_moments": [text(value) for value in moments],
        "strict_truncated_hausdorff_checks": hausdorff,
        "next_moment_interval": [text(lower), text(upper)],
        "interval_width": text(upper - lower),
        "chebyshev_width_upper_bound": text(Q(4) ** (1 - order) * moments[0]),
        "endpoint_certificates": {
            label: {**record, "value": text(record["value"])}
            for label, record in bounds.items()
        },
        "optimality_scope": "the endpoints are optimal among all positive measures with these known moments; the declared positive-density measure lies strictly inside",
    }
    affine = raw.get("affine_gamma_form")
    if affine is not None:
        if not isinstance(affine, dict) or set(affine) != {"B", "A"}:
            raise ValueError("affine_gamma_form must contain exactly B and A")
        B, A = rational(affine["B"], "affine_gamma_form.B"), rational(affine["A"], "affine_gamma_form.A")
        if not B:
            raise ValueError("affine_gamma_form.B must be nonzero")
        endpoints = sorted(((lower + A) / B, (upper + A) / B))
        output["gamma_interval_from_m_s_equals_B_gamma_minus_A"] = [text(value) for value in endpoints]
        output["affine_gamma_form"] = {"B": text(B), "A": text(A)}
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
