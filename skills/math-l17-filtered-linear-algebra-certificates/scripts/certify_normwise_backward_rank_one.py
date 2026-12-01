#!/usr/bin/env python3
"""Exact rational certificate for matrix-only normwise backward error."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def q(value):
    return Q(value)


def vector(values, name, n=None):
    if not isinstance(values, list) or (n is not None and len(values) != n):
        raise ValueError(f"{name} has the wrong dimension")
    return [q(value) for value in values]


def matrix(values, name, rows=None, cols=None):
    if not isinstance(values, list) or not values:
        raise ValueError(f"{name} must be a nonempty matrix")
    if rows is not None and len(values) != rows:
        raise ValueError(f"{name} has the wrong row count")
    width = len(values[0]) if isinstance(values[0], list) else -1
    if width < 0 or (cols is not None and width != cols):
        raise ValueError(f"{name} has the wrong column count")
    if any(not isinstance(row, list) or len(row) != width for row in values):
        raise ValueError(f"{name} must be rectangular")
    return [[q(value) for value in row] for row in values]


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), Q(0))


def transpose(a):
    return [list(column) for column in zip(*a)]


def mat_vec(a, x):
    return [dot(row, x) for row in a]


def mat_mul(a, b):
    bt = transpose(b)
    return [[dot(row, column) for column in bt] for row in a]


def display(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def exact_spectral_norm_squared(data, a):
    fields = {"spectral_norm_squared", "spectral_upper_factor", "spectral_lower_probe"}
    present = fields & set(data)
    if not present:
        return None
    if present != fields:
        raise ValueError("supply all three spectral certificate fields or none")
    n = len(a)
    d = q(data["spectral_norm_squared"])
    if d <= 0:
        raise ValueError("spectral_norm_squared must be positive")
    u = matrix(data["spectral_upper_factor"], "spectral_upper_factor", n, n)
    probe = vector(data["spectral_lower_probe"], "spectral_lower_probe", n)
    probe_squared = dot(probe, probe)
    if probe_squared == 0:
        raise ValueError("spectral_lower_probe must be nonzero")
    ata = mat_mul(transpose(a), a)
    utu = mat_mul(transpose(u), u)
    target = [[(d if i == j else Q(0)) - ata[i][j] for j in range(n)] for i in range(n)]
    if utu != target:
        raise ValueError("spectral_upper_factor does not certify d I - A^T A = U^T U")
    image = mat_vec(a, probe)
    if dot(image, image) != d * probe_squared:
        raise ValueError("spectral_lower_probe does not attain the supplied norm bound")
    return d


def main(path):
    data = json.loads(Path(path).read_text())
    a = matrix(data["A"], "A")
    n = len(a)
    if len(a[0]) != n:
        raise ValueError("A must be square for this source normalization")
    b = vector(data["b"], "b", n)
    x = vector(data["x"], "x", n)
    x_squared = dot(x, x)
    if x_squared == 0:
        raise ValueError("x must be nonzero")
    residual = [value - rhs for value, rhs in zip(mat_vec(a, x), b)]
    residual_squared = dot(residual, residual)
    perturbation = [[-residual[i] * x[j] / x_squared for j in range(n)] for i in range(n)]
    corrected = [value + change - rhs for value, change, rhs in zip(mat_vec(a, x), mat_vec(perturbation, x), b)]
    if any(corrected):
        raise AssertionError("internal rank-one witness failure")
    result = {
        "residual": [display(value) for value in residual],
        "residual_norm_squared": display(residual_squared),
        "x_norm_squared": display(x_squared),
        "delta_A": [[display(value) for value in row] for row in perturbation],
        "delta_A_operator_norm_squared": display(residual_squared / x_squared),
        "witness_equation": "(A + delta_A) x = b",
    }
    d = exact_spectral_norm_squared(data, a)
    if d is not None:
        result["A_operator_norm_squared"] = display(d)
        result["exact_berr_squared"] = display(residual_squared / (d * x_squared))
    print("verified: exact rank-one matrix-only backward witness")
    print(json.dumps(result, indent=2, sort_keys=True))


try:
    raise SystemExit(main(sys.argv[1]))
except (IndexError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
    print("rejected: " + str(error), file=sys.stderr)
    raise SystemExit(2)
