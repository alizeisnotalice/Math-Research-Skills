#!/usr/bin/env python3
"""Exact finite certificate for a linear observation fiber.

For a full-row-rank rational matrix A and exact label y, this program checks
the finite algebra behind two different priors:

* X ~ N(0, I_d): X | AX=y has mean A^T(AA^T)^(-1)y and covariance I-P_A.
* S uniform on the sphere of squared radius R^2: AS=y is an affine sphere
  centered at the same mean, with squared residual radius R^2-||mean||^2.

The program does not sample either law and does not certify a streaming or
information-theoretic statement.  Every displayed matrix calculation is over
fractions.Fraction.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def q(value: Any) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("booleans are not rational inputs")
    return Fraction(str(value))


def vector(values: list[Any], n: int | None = None) -> list[Fraction]:
    answer = [q(value) for value in values]
    if n is not None and len(answer) != n:
        raise ValueError(f"expected a vector of length {n}, got {len(answer)}")
    return answer


def matrix(values: list[list[Any]]) -> list[list[Fraction]]:
    answer = [vector(row) for row in values]
    if not answer or not answer[0]:
        raise ValueError("matrix must have at least one row and one column")
    if any(len(row) != len(answer[0]) for row in answer):
        raise ValueError("matrix rows have inconsistent lengths")
    return answer


def transpose(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [list(column) for column in zip(*a)]


def matmul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    if len(a[0]) != len(b):
        raise ValueError("incompatible matrix dimensions")
    return [
        [sum((a_i[k] * b[k][j] for k in range(len(b))), Fraction(0)) for j in range(len(b[0]))]
        for a_i in a
    ]


def matvec(a: list[list[Fraction]], x: list[Fraction]) -> list[Fraction]:
    if len(a[0]) != len(x):
        raise ValueError("incompatible matrix/vector dimensions")
    return [sum((entry * x_j for entry, x_j in zip(row, x)), Fraction(0)) for row in a]


def sub(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[x - y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def identity(n: int) -> list[list[Fraction]]:
    return [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]


def inverse(a: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    if n != len(a[0]):
        raise ValueError("only square matrices can be inverted")
    work = [row[:] + ident for row, ident in zip(a, identity(n))]
    for column in range(n):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            raise ValueError("matrix is singular: rows are not linearly independent")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [entry / scale for entry in work[column]]
        for row in range(n):
            if row == column:
                continue
            scale = work[row][column]
            work[row] = [x - scale * y for x, y in zip(work[row], work[column])]
    return [row[n:] for row in work]


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def encode(value: Any) -> Any:
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, list):
        return [encode(item) for item in value]
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    return value


def projector(a: list[list[Fraction]]) -> list[list[Fraction]]:
    at = transpose(a)
    return matmul(matmul(at, inverse(matmul(a, at))), a)


def certify(observation: list[list[Fraction]], label: list[Fraction], radius_sq: Fraction) -> dict[str, Any]:
    rows, dimension = len(observation), len(observation[0])
    if radius_sq <= 0:
        raise ValueError("signal_radius_sq must be positive")
    gram_inverse = inverse(matmul(observation, transpose(observation)))
    center = matvec(matmul(transpose(observation), gram_inverse), label)
    projection = projector(observation)
    covariance = sub(identity(dimension), projection)
    if matvec(observation, center) != label:
        raise AssertionError("exact feasibility check failed")
    if matmul(projection, projection) != projection:
        raise AssertionError("projection idempotence check failed")
    if any(value != 0 for row in matmul(observation, covariance) for value in row):
        raise AssertionError("conditional covariance is not in the kernel")
    center_norm_sq = sum((value * value for value in center), Fraction(0))
    residual_sq = radius_sq - center_norm_sq
    kernel_dimension = dimension - rows
    sphere_nonempty = residual_sq >= 0 if kernel_dimension else residual_sq == 0
    sphere_nondegenerate = kernel_dimension > 0 and residual_sq > 0
    return {
        "ambient_dimension": dimension,
        "row_rank": rows,
        "fiber_linear_dimension": kernel_dimension,
        "conditional_gaussian_mean": center,
        "conditional_gaussian_covariance": covariance,
        "spherical_fiber_center": center,
        "spherical_fiber_radius_sq": residual_sq,
        "spherical_fiber_sphere_dimension": kernel_dimension - 1 if sphere_nondegenerate else None,
        "spherical_fiber_nonempty": sphere_nonempty,
        "spherical_fiber_nondegenerate": sphere_nondegenerate,
        "unconditional_uniform_sphere_rowspace_energy": Fraction(rows, dimension),
        "checks": {
            "exact_label_feasible": True,
            "projector_idempotent": True,
            "covariance_annihilated_by_observation": True,
        },
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {Path(argv[0]).name} INPUT.json", file=sys.stderr)
        return 2
    data = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    a = matrix(data["observation_matrix"])
    y = vector(data["label"], len(a))
    radius_sq = q(data.get("signal_radius_sq", 1))
    result = certify(a, y, radius_sq)
    comparison = data.get("comparison")
    if comparison is not None:
        b = matrix(comparison["observation_matrix"])
        if len(b[0]) != len(a[0]):
            raise ValueError("comparison observation has a different ambient dimension")
        z = vector(comparison["label"], len(b))
        comparison_result = certify(b, z, radius_sq)
        same_rowspace = projector(a) == projector(b)
        compatible = matvec(b, result["conditional_gaussian_mean"]) == z
        result["comparison"] = {
            "rowspace_projectors_equal": same_rowspace,
            "labels_compatible_at_shared_fiber_center": compatible,
            "same_exact_observation_sigma_field_if_both_true": same_rowspace and compatible,
            "comparison_row_rank": comparison_result["row_rank"],
        }
    print(json.dumps(encode(result), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv))
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        print(f"input error: {error}", file=sys.stderr)
        raise SystemExit(2)
