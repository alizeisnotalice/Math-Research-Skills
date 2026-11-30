#!/usr/bin/env python3
"""Exhaust a small, explicitly bounded box of Sondow log-kernel candidates.

This is a finite candidate generator.  It never turns a finite relation, an
Abel sign gate, or a nonzero integer form into an irrationality proof for
Euler's constant.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
from runpy import run_path
from typing import Any


_dense = run_path(str(Path(__file__).with_name("sondow_dense_kernel.py")))
denominator = _dense["denominator"]
integer_linear_form = _dense["integer_linear_form"]
integer_row = _dense["integer_row"]
independent_integer_row = _dense["independent_integer_row"]


def _integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    return value


def _fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def _rref_kernel(matrix: list[list[int]]) -> tuple[list[list[int]], list[int], list[int]]:
    """Return primitive integral vectors spanning the rational nullspace.

    Clearing denominators in a rational basis is deliberately *not* called a
    saturated Z-basis.  The search certificate records that limitation.
    """
    if not matrix:
        return [], [], []
    data = [[Fraction(value) for value in row] for row in matrix]
    height, width = len(data), len(data[0])
    pivots: list[int] = []
    pivot_row = 0
    for column in range(width):
        chosen = next((row for row in range(pivot_row, height) if data[row][column]), None)
        if chosen is None:
            continue
        data[pivot_row], data[chosen] = data[chosen], data[pivot_row]
        scale = data[pivot_row][column]
        data[pivot_row] = [value / scale for value in data[pivot_row]]
        for row in range(height):
            if row != pivot_row and data[row][column]:
                scale = data[row][column]
                data[row] = [left - scale * right for left, right in zip(data[row], data[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == height:
            break
    free = [column for column in range(width) if column not in pivots]
    basis: list[list[int]] = []
    for column in free:
        vector = [Fraction() for _ in range(width)]
        vector[column] = Fraction(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -data[row][column]
        scale = reduce(lcm, (value.denominator for value in vector), 1)
        integers = [int(scale * value) for value in vector]
        common = reduce(gcd, (abs(value) for value in integers if value), 0)
        integers = [value // common for value in integers]
        first = next(value for value in integers if value)
        if first < 0:
            integers = [-value for value in integers]
        basis.append(integers)
    return basis, pivots, free


def _abel(weights: dict[int, int], n: int, start: int, end: int) -> tuple[list[Fraction], int]:
    running = Fraction()
    values: list[Fraction] = []
    for index in range(start, end + 1):
        running += Fraction(weights[index] * denominator(index), 16 ** (index - n))
        values.append(running)
    if all(value >= 0 for value in values) and any(value > 0 for value in values):
        return values, 1
    if all(value <= 0 for value in values) and any(value < 0 for value in values):
        return values, -1
    return values, 0


def _parse(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("top-level JSON value must be an object")
    n = _integer(raw.get("N"), "N")
    if n < 1:
        raise ValueError("N must be positive")
    interval = raw.get("range")
    if not isinstance(interval, dict):
        raise ValueError("range must be an object with explicit start and end")
    start = _integer(interval.get("start"), "range.start")
    end = _integer(interval.get("end"), "range.end")
    if start < n or end < start:
        raise ValueError("require N <= range.start <= range.end")
    coefficient_bound = _integer(raw.get("coefficient_bound", 1), "coefficient_bound")
    if coefficient_bound < 1:
        raise ValueError("coefficient_bound must be positive")
    maximum = _integer(raw.get("max_enumerations", 200000), "max_enumerations")
    if maximum < 1:
        raise ValueError("max_enumerations must be positive")
    abel_mode = raw.get("abel_mode", "either")
    if abel_mode not in {"none", "either", "positive", "negative"}:
        raise ValueError("abel_mode must be none, either, positive, or negative")
    return {"N": n, "start": start, "end": end, "coefficient_bound": coefficient_bound,
            "max_enumerations": maximum, "abel_mode": abel_mode}


def _candidate(
    coefficients: tuple[int, ...], basis: list[list[int]], indices: list[int], n: int,
    independent_rows: list[Counter[int]], abel_mode: str,
) -> tuple[dict[str, Any] | None, str | None]:
    weights = {index: sum(coefficient * vector[offset] for coefficient, vector in zip(coefficients, basis))
               for offset, index in enumerate(indices)}
    if not any(weights.values()):
        return None, "zero"
    residual: Counter[int] = Counter()
    for weight, row in zip(weights.values(), independent_rows):
        for prime, exponent in row.items():
            residual[prime] += weight * exponent
    residual = Counter({prime: value for prime, value in residual.items() if value})
    if residual:
        raise ArithmeticError("independent prime-row check rejected a generated rational-kernel vector")
    a, b = integer_linear_form(weights)
    if a == 0 and b == 0:
        return None, "zero_integer_form"
    cumulative, sign = _abel(weights, n, indices[0], indices[-1])
    if abel_mode == "positive" and sign != 1:
        return None, "abel"
    if abel_mode == "negative" and sign != -1:
        return None, "abel"
    if abel_mode == "either" and not sign:
        return None, "abel"
    l1_norm = sum(abs(value) for value in weights.values())
    return {
        "basis_coefficients": list(coefficients),
        "l1_norm": l1_norm,
        "integer_form_a": a,
        "integer_form_b": b,
        "integer_form_pair_nonzero": True,
        "abel_certified_orientation": sign if sign else None,
        "abel_cumulatives_s_j": [_fraction_text(value) for value in cumulative],
        "remainder_bound_sum_abs_vj_2_minus_j": _fraction_text(
            sum((Fraction(abs(value), 2 ** index) for index, value in weights.items()), Fraction())
        ),
        "certificate_input": {
            "N": n,
            "range": {"start": indices[0], "end": indices[-1]},
            "weights": [weights[index] for index in indices],
        },
    }, None


def search(path: Path) -> dict[str, Any]:
    settings = _parse(path)
    n, start, end = settings["N"], settings["start"], settings["end"]
    indices = list(range(start, end + 1))
    rows = [integer_row(index) for index in indices]
    independent_rows = [independent_integer_row(index) for index in indices]
    if rows != independent_rows:
        raise ArithmeticError("two exact prime-row implementations disagreed")
    primes = sorted(set().union(*(set(row) for row in rows)))
    matrix = [[row[prime] for row in rows] for prime in primes]
    basis, pivots, free = _rref_kernel(matrix)
    dimension = len(basis)
    total = (2 * settings["coefficient_bound"] + 1) ** dimension - 1
    if total > settings["max_enumerations"]:
        raise ValueError(
            f"coefficient box has {total} nonzero vectors, exceeding max_enumerations={settings['max_enumerations']}; "
            "refuse partial enumeration"
        )
    accepted: list[dict[str, Any]] = []
    rejected_zero_forms = rejected_abel = 0
    for coefficients in itertools.product(range(-settings["coefficient_bound"], settings["coefficient_bound"] + 1), repeat=dimension):
        if not any(coefficients):
            continue
        item, rejection = _candidate(coefficients, basis, indices, n, independent_rows, settings["abel_mode"])
        if item is not None:
            accepted.append(item)
        elif rejection == "zero_integer_form":
            rejected_zero_forms += 1
        elif rejection == "abel":
            rejected_abel += 1
    accepted.sort(key=lambda item: (item["l1_norm"], item["basis_coefficients"]))
    return {
        "input": {"N": n, "range": [start, end], "coefficient_bound": settings["coefficient_bound"],
                  "max_enumerations": settings["max_enumerations"], "abel_mode": settings["abel_mode"]},
        "prime_rows_recomputed_independently": True,
        "prime_count": len(primes),
        "matrix_rank_over_Q": len(pivots),
        "rational_kernel_dimension": dimension,
        "rref_pivot_columns": pivots,
        "rref_free_columns": free,
        "integral_rational_kernel_basis": basis,
        "basis_status": (
            "Primitive integral vectors obtained by clearing a Q-rref nullspace basis. They span the rational "
            "kernel but are not asserted to be a saturated Z-basis."
        ),
        "enumerated_nonzero_basis_coefficient_vectors": total,
        "enumeration_status": "exhaustive over the displayed closed coefficient box of the displayed basis",
        "rejected_a_equals_b_equals_zero": rejected_zero_forms,
        "rejected_by_requested_abel_gate": rejected_abel,
        "accepted_candidate_count": len(accepted),
        "best_candidate": accepted[0] if accepted else None,
        "scope": (
            "No candidate is a certified no-solution outside this finite coefficient box, nor outside the displayed "
            "possibly nonsaturated integral sublattice. A nonzero (A,B) only defines B*gamma-A. It does not prove "
            "that residual nonzero. The Abel field is solely the supplied sufficient finite sign gate."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("search_json", type=Path)
    parser.add_argument("--output", type=Path, help="also write the JSON result to this path")
    arguments = parser.parse_args()
    try:
        result = search(arguments.search_json)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    text = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
    if arguments.output is not None:
        arguments.output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    raise SystemExit(main())
