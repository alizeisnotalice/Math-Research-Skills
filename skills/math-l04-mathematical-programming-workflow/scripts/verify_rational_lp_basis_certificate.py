#!/usr/bin/env python3
"""Check a supplied exact certificate for min c^T x, Ax=b, x>=0.

This is a verifier, not an LP solver.  Coefficients and witnesses must be
integers or canonical fraction strings; floats are deliberately rejected.
When a basis is supplied it is checked against the claimed basic primal and
dual solution using rational Gaussian elimination.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any


class InputError(ValueError):
    pass


def q(value: Any, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise InputError(f"{name} must be an integer or fraction string, not {value!r}")
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise InputError(f"{name} is not an exact rational: {value!r}") from error
    if isinstance(value, str) and str(result) != value:
        raise InputError(f"{name} must be in canonical form; got {value!r}, expected {str(result)!r}")
    return result


def vector(raw: Any, name: str, length: int | None = None) -> list[Fraction]:
    if not isinstance(raw, list):
        raise InputError(f"{name} must be a list")
    if length is not None and len(raw) != length:
        raise InputError(f"{name} must have length {length}")
    return [q(value, f"{name}[{index}]") for index, value in enumerate(raw)]


def matrix(raw: Any, name: str) -> list[list[Fraction]]:
    if not isinstance(raw, list) or not raw or not all(isinstance(row, list) for row in raw):
        raise InputError(f"{name} must be a nonempty rectangular list of rows")
    width = len(raw[0])
    if width == 0 or any(len(row) != width for row in raw):
        raise InputError(f"{name} must be nonempty and rectangular")
    return [vector(row, f"{name}[{index}]", width) for index, row in enumerate(raw)]


def dot(left: list[Fraction], right: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(left, right)), Fraction(0))


def solve(square: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction] | None:
    """Return the exact solution of square*x=rhs, or None if square is singular."""
    n = len(square)
    rows = [row[:] + [rhs[index]] for index, row in enumerate(square)]
    for column in range(n):
        pivot = next((row for row in range(column, n) if rows[row][column] != 0), None)
        if pivot is None:
            return None
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [entry / divisor for entry in rows[column]]
        for row in range(n):
            if row == column:
                continue
            factor = rows[row][column]
            if factor:
                rows[row] = [entry - factor * pivot_entry for entry, pivot_entry in zip(rows[row], rows[column])]
    return [row[-1] for row in rows]


def render(value: Fraction) -> str:
    return str(value)


def parse(document: Any) -> tuple[list[list[Fraction]], list[Fraction], list[Fraction], list[Fraction], list[Fraction], list[int] | None]:
    if not isinstance(document, dict):
        raise InputError("certificate must be a JSON object")
    allowed = {"A", "b", "c", "x", "y", "basis"}
    extra = sorted(set(document) - allowed)
    missing = sorted({"A", "b", "c", "x", "y"} - set(document))
    if extra or missing:
        raise InputError(f"expected keys A, b, c, x, y, optional basis; missing={missing}, extra={extra}")
    A = matrix(document["A"], "A")
    m, n = len(A), len(A[0])
    b, c = vector(document["b"], "b", m), vector(document["c"], "c", n)
    x, y = vector(document["x"], "x", n), vector(document["y"], "y", m)
    basis_raw = document.get("basis")
    if basis_raw is None:
        basis = None
    else:
        if not isinstance(basis_raw, list) or len(basis_raw) != m or any(isinstance(i, bool) or not isinstance(i, int) for i in basis_raw):
            raise InputError("basis must be a list of exactly m integer column indices")
        if len(set(basis_raw)) != m or any(i < 0 or i >= n for i in basis_raw):
            raise InputError("basis indices must be distinct valid zero-based columns")
        basis = basis_raw
    return A, b, c, x, y, basis


def check(document: Any) -> dict[str, Any]:
    A, b, c, x, y, basis = parse(document)
    m, n = len(A), len(A[0])
    primal_residual = [dot(row, x) - target for row, target in zip(A, b)]
    reduced_costs = [cost - sum((A[row][column] * y[row] for row in range(m)), Fraction(0)) for column, cost in enumerate(c)]
    primal_value, dual_value = dot(c, x), dot(b, y)
    result: dict[str, Any] = {
        "model": "min c^T x subject to A x = b, x >= 0; dual max b^T y subject to A^T y <= c",
        "primal_feasible": all(value == 0 for value in primal_residual) and all(value >= 0 for value in x),
        "dual_feasible": all(value >= 0 for value in reduced_costs),
        "objective_match": primal_value == dual_value,
        "primal_value": render(primal_value),
        "dual_value": render(dual_value),
        "primal_residual": [render(value) for value in primal_residual],
        "reduced_costs": [render(value) for value in reduced_costs],
    }
    if basis is not None:
        B = [[A[row][column] for column in basis] for row in range(m)]
        basic_x = solve(B, b)
        transpose_B = [[B[column][row] for column in range(m)] for row in range(m)]
        basic_y = solve(transpose_B, [c[column] for column in basis])
        result["basis"] = basis
        result["basis_nonsingular"] = basic_x is not None and basic_y is not None
        result["basis_primal_match"] = basic_x is not None and all(x[column] == basic_x[index] for index, column in enumerate(basis)) and all(x[column] == 0 for column in range(n) if column not in basis)
        result["basis_dual_match"] = basic_y is not None and y == basic_y
    else:
        result["basis"] = None
        result["basis_nonsingular"] = None
        result["basis_primal_match"] = None
        result["basis_dual_match"] = None
    result["valid"] = bool(result["primal_feasible"] and result["dual_feasible"] and result["objective_match"] and (basis is None or (result["basis_nonsingular"] and result["basis_primal_match"] and result["basis_dual_match"])))
    return result


def self_test() -> None:
    good = check({"A": [["1", "1", "0"], ["1", "0", "1"]], "b": ["1", "1"], "c": ["4", "2", "2"], "x": ["0", "1", "1"], "y": ["2", "2"], "basis": [1, 2]})
    assert good["valid"] and good["primal_value"] == "4" and good["reduced_costs"] == ["0", "0", "0"]
    bad = check({"A": [["1", "1", "0"], ["1", "0", "1"]], "b": ["1", "1"], "c": ["4", "2", "2"], "x": ["0", "1", "1"], "y": ["3", "2"], "basis": [1, 2]})
    assert not bad["valid"] and not bad["dual_feasible"] and bad["reduced_costs"] == ["-1", "-1", "0"]
    print("self-test: exact primal-dual-basis acceptance and invalid-dual rejection passed")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", type=Path)
    parser.add_argument("--require-valid", action="store_true", help="return status 1 unless the certificate is valid")
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.certificate is not None:
                raise InputError("--self-test accepts no certificate")
            self_test()
            return 0
        if arguments.certificate is None:
            raise InputError("provide a certificate or --self-test")
        result = check(json.loads(arguments.certificate.read_text()))
        print(json.dumps(result, sort_keys=True))
        return 0 if result["valid"] or not arguments.require_valid else 1
    except (InputError, json.JSONDecodeError) as error:
        print(f"input-error: {error}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
