#!/usr/bin/env python3
"""Certify a finite two-slot reflection-positive kernel from an exact Gram witness."""

from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import sys


def reject(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def fraction(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        reject(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError):
        reject(f"{name} is not a rational")


def vector(value: object, name: str) -> list[Fraction]:
    if not isinstance(value, list) or not value:
        reject(f"{name} must be a nonempty list")
    return [fraction(item, f"{name}[{index}]") for index, item in enumerate(value)]


def dot(left: list[Fraction], right: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(left, right)), Fraction())


def text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main(path: str) -> None:
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, json.JSONDecodeError) as error:
        reject(f"invalid JSON: {error}")
    if not isinstance(data, dict):
        reject("input must be an object")
    allowed = {"gram_vectors", "functions", "left", "right", "claimed_abs_cross_upper"}
    if set(data) - allowed or "gram_vectors" not in data or "functions" not in data:
        reject("need gram_vectors and functions, with optional left, right, claimed_abs_cross_upper")
    rows = data["gram_vectors"]
    if not isinstance(rows, list) or not rows:
        reject("gram_vectors must be a nonempty list of state vectors")
    gram = [vector(row, f"gram_vectors[{index}]") for index, row in enumerate(rows)]
    dimension = len(gram[0])
    if any(len(row) != dimension for row in gram):
        reject("all gram_vectors must have the same dimension")
    raw_functions = data["functions"]
    if not isinstance(raw_functions, list) or not raw_functions:
        reject("functions must be a nonempty list")
    functions = [vector(row, f"functions[{index}]") for index, row in enumerate(raw_functions)]
    states = len(gram)
    if any(len(row) != states for row in functions):
        reject("every function must have one value per state")
    left, right = data.get("left", 0), data.get("right", 1 if len(functions) > 1 else 0)
    if any(isinstance(item, bool) or not isinstance(item, int) or not 0 <= item < len(functions)
           for item in (left, right)):
        reject("left and right must be valid function indices")

    kernel = [[dot(gram[i], gram[j]) for j in range(states)] for i in range(states)]
    def form(first: int, second: int) -> Fraction:
        return sum((functions[first][i] * kernel[i][j] * functions[second][j]
                    for i in range(states) for j in range(states)), Fraction())

    diagonal = [form(index, index) for index in range(len(functions))]
    cross = form(left, right)
    if any(value < 0 for value in diagonal):
        reject("supplied Gram construction produced a negative diagonal")
    square_bound = diagonal[left] * diagonal[right]
    if cross * cross > square_bound:
        reject("cross value violates the Gram Cauchy--Schwarz inequality")
    if "claimed_abs_cross_upper" in data:
        upper = fraction(data["claimed_abs_cross_upper"], "claimed_abs_cross_upper")
        if upper < 0 or abs(cross) > upper:
            reject("claimed_abs_cross_upper is below the exact absolute cross value")

    all_crosses = [abs(form(first, second))
                   for first in range(len(functions)) for second in range(len(functions))]
    maximum = max(all_crosses)
    maximum_diagonal = max(diagonal)
    if maximum != maximum_diagonal:
        reject("finite chessboard maximum identity failed")
    print(json.dumps({
        "ok": True,
        "states": states,
        "gram_dimension": dimension,
        "kernel": [[text(value) for value in row] for row in kernel],
        "left": left,
        "right": right,
        "cross_value": text(cross),
        "absolute_cross_value": text(abs(cross)),
        "diagonal_values": [text(value) for value in diagonal],
        "cauchy_schwarz_square_bound": text(square_bound),
        "finite_chessboard_maximum": text(maximum),
        "finite_chessboard_maximum_diagonal": text(maximum_diagonal),
        "source_scope": (
            "finite two-slot reflection-positive Gram kernel only; no source "
            "prime law, conductor decay, square-difference-free set, or density bound"
        ),
    }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check_binary_reflection_fold.py INSTANCE.json", file=sys.stderr)
        raise SystemExit(2)
    main(sys.argv[1])
