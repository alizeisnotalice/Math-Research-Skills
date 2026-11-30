#!/usr/bin/env python3
"""Exact rank replay for a supplied matrix or a finite Hasse-jet matrix.

The Hasse mode records coefficients of delta^alpha in f(P + delta), so it
remains meaningful in positive characteristic without derivative factorials.
It certifies only the explicitly supplied finite monomial system.
"""
from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path


def rat(value: object) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("a Boolean is not a rational number")
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError("rational entries must be integers or rational strings")


def rref(rows: list[list[Fraction]]) -> tuple[list[list[Fraction]], list[int]]:
    a = [row[:] for row in rows]
    pivots: list[int] = []
    row = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [entry / scale for entry in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                factor = a[i][col]
                a[i] = [entry - factor * pivot_entry
                        for entry, pivot_entry in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
        if row == len(a):
            break
    return a, pivots


def prime(p: int) -> bool:
    return p >= 2 and all(p % divisor for divisor in range(2, math.isqrt(p) + 1))


def mod_rank(rows: list[list[int]], p: int) -> list[int]:
    a = [[entry % p for entry in row] for row in rows]
    pivots: list[int] = []
    row = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(row, len(a)) if a[i][col] % p), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inverse = pow(a[row][col], -1, p)
        a[row] = [(inverse * entry) % p for entry in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                factor = a[i][col]
                a[i] = [(entry - factor * pivot_entry) % p
                        for entry, pivot_entry in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
        if row == len(a):
            break
    return pivots


def multiindices(variables: int, order: int) -> list[tuple[int, ...]]:
    def exact(total: int, dimension: int) -> list[tuple[int, ...]]:
        if dimension == 1:
            return [(total,)]
        return [(head,) + tail for head in range(total + 1)
                for tail in exact(total - head, dimension - 1)]
    return [alpha for total in range(order + 1) for alpha in exact(total, variables)]


def exponent_vectors(raw: object, variables: int, label: str) -> list[tuple[int, ...]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{label} must be a nonempty list")
    result: list[tuple[int, ...]] = []
    for vector in raw:
        if (not isinstance(vector, list) or len(vector) != variables or
                not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0
                        for x in vector)):
            raise ValueError(f"each {label[:-1]} must be a nonnegative integer vector of length variables")
        result.append(tuple(vector))
    return result


def hasse_entry(alpha: tuple[int, ...], exponent: tuple[int, ...], point: list[object],
                field: str, p: int | None) -> Fraction | int:
    if any(a > e for a, e in zip(alpha, exponent)):
        return Fraction(0) if field == "Q" else 0
    if field == "Q":
        value = Fraction(1)
        for a, e, coordinate in zip(alpha, exponent, point):
            value *= math.comb(e, a) * rat(coordinate) ** (e - a)
        return value
    assert p is not None
    value = 1
    for a, e, coordinate in zip(alpha, exponent, point):
        if not isinstance(coordinate, int) or isinstance(coordinate, bool):
            raise ValueError("F_p point coordinates must be integers")
        value = (value * math.comb(e, a) * pow(coordinate % p, e - a, p)) % p
    return value


def direct_matrix(data: dict[str, object]) -> tuple[dict[str, object], int]:
    rows_raw = data["matrix"]
    if not isinstance(rows_raw, list):
        raise ValueError("matrix must be a list")
    rows = [[rat(x) for x in row] for row in rows_raw]
    if not rows or not rows[0] or any(not isinstance(row, list) or len(row) != len(rows[0]) for row in rows):
        raise ValueError("matrix must be nonempty and rectangular")
    reduced, pivots = rref(rows)
    free = [j for j in range(len(rows[0])) if j not in pivots]
    kernel: list[list[str]] = []
    for free_col in free:
        vector = [Fraction(0) for _ in range(len(rows[0]))]
        vector[free_col] = Fraction(1)
        for i, pivot_col in enumerate(pivots):
            vector[pivot_col] = -reduced[i][free_col]
        kernel.append([str(entry) for entry in vector])
    result: dict[str, object] = {"rank": len(pivots), "nullity": len(free), "kernel_basis": kernel}
    expected = data.get("expected_nullity")
    if expected is not None and result["nullity"] != expected:
        result["expected_nullity"] = expected
        # Preserve the pre-existing direct-matrix contract: a rejected
        # nullity assertion is an invalid direct-matrix certificate.
        return result, 2
    return result, 0


def hasse_jet_matrix(data: dict[str, object]) -> tuple[dict[str, object], int]:
    allowed = {"field", "prime", "variables", "points", "jet_order", "monomials", "expected_rank"}
    required = {"field", "variables", "points", "jet_order", "monomials"}
    if set(data) - allowed or not required <= set(data):
        raise ValueError("Hasse mode needs field, variables, points, jet_order, monomials, and optional prime/expected_rank")
    field, variables, order = data["field"], data["variables"], data["jet_order"]
    if field not in {"Q", "F_p"}:
        raise ValueError("field must be Q or F_p")
    if not isinstance(variables, int) or isinstance(variables, bool) or variables < 1:
        raise ValueError("variables must be a positive integer")
    if not isinstance(order, int) or isinstance(order, bool) or order < 0:
        raise ValueError("jet_order must be a nonnegative integer")
    p = data.get("prime")
    if field == "F_p":
        if not isinstance(p, int) or isinstance(p, bool) or not prime(p):
            raise ValueError("F_p mode requires a prime integer prime")
    elif p is not None:
        raise ValueError("prime is permitted only in F_p mode")
    points = data["points"]
    if not isinstance(points, list) or not points or any(not isinstance(point, list) or len(point) != variables for point in points):
        raise ValueError("points must be a nonempty list of vectors of length variables")
    monomials = exponent_vectors(data["monomials"], variables, "monomials")
    if len(set(monomials)) != len(monomials):
        raise ValueError("monomials must not repeat")
    conditions = multiindices(variables, order)
    rows = [[hasse_entry(alpha, exponent, point, field, p)
             for exponent in monomials]
            for point in points for alpha in conditions]
    pivots = rref(rows)[1] if field == "Q" else mod_rank(rows, p)  # type: ignore[arg-type]
    result: dict[str, object] = {
        "coefficient_field": field if field == "Q" else f"F_{p}",
        "rank": len(pivots),
        "pivot_monomial_columns": pivots,
        "matrix_shape": [len(rows), len(monomials)],
        "jet_conditions_per_point": len(conditions),
        "jet_convention": "coefficient of delta^alpha in f(P + delta), for |alpha| <= jet_order",
        "scope": "exact finite Hasse-jet matrix for the supplied points and monomials only",
    }
    expected = data.get("expected_rank")
    if expected is not None:
        if not isinstance(expected, int) or isinstance(expected, bool) or expected < 0:
            raise ValueError("expected_rank must be a nonnegative integer")
        result["expected_rank"] = expected
        if len(pivots) != expected:
            return result, 1
    return result, 0


def main(path: str) -> int:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    if "matrix" in data:
        result, status = direct_matrix(data)
    else:
        result, status = hasse_jet_matrix(data)
    print(json.dumps({"valid": status == 0, **result}, sort_keys=True))
    return status


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1]))
    except (IndexError, KeyError, OSError, ValueError, json.JSONDecodeError, ZeroDivisionError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}))
        raise SystemExit(2)
