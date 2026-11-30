#!/usr/bin/env python3
"""Exact finite gate for the two-planar-factor specialization of (3.7)."""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def rational(value: object) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError("matrix entries must be integers or rational strings")
    return Fraction(value)


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def quadratic(matrix: list[list[Fraction]], vector: list[Fraction]) -> Fraction:
    return sum(vector[i] * matrix[i][j] * vector[j] for i in range(4) for j in range(4))


def load(path: str) -> list[list[Fraction]]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if raw.get("frame") != "adapted_orthonormal_planar_product":
        raise ValueError("frame must be adapted_orthonormal_planar_product")
    data = raw["H"]
    if not isinstance(data, list) or len(data) != 4 or any(not isinstance(row, list) or len(row) != 4 for row in data):
        raise ValueError("H must be a 4 by 4 matrix in (n1,t1,n2,t2) order")
    matrix = [[rational(entry) for entry in row] for row in data]
    if any(matrix[i][j] != matrix[j][i] for i in range(4) for j in range(4)):
        raise ValueError("H must be symmetric")
    return matrix


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: check_planar_product_hessian_gate.py INPUT.json", file=sys.stderr)
        return 2
    try:
        matrix = load(argv[1])
    except (OSError, json.JSONDecodeError, KeyError, ValueError, ZeroDivisionError) as exc:
        print(f"input rejected: {exc}", file=sys.stderr)
        return 2

    normal = [Fraction(1), Fraction(0), Fraction(-1), Fraction(0)]
    normal_value = quadratic(matrix, normal)
    values = {}
    for label, s, t in (("++", 1, 1), ("+-", 1, -1)):
        tangent = [Fraction(0), Fraction(s), Fraction(0), Fraction(t)]
        values[label] = normal_value + quadratic(matrix, tangent)
    margin = min(values.values())
    result = {
        "scope": "only the two-planar-factor condition (3.7) in a caller-supplied adapted orthonormal frame",
        "normal_value": show(normal_value),
        "tangential_sign_values": {key: show(value) for key, value in values.items()},
        "strict_margin": show(margin),
        "status": "pass" if margin > 0 else "fail",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if margin > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
