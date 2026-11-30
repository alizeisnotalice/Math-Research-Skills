#!/usr/bin/env python3
"""Certify a two-row tableau pair-order count by two exact finite methods.

This implements the two explicit cases of Jaldevik--Snellman, Theorem 4.2.
It also independently counts the same restricted linear extensions by a
bit-mask ideal recurrence.  It intentionally accepts only a supplied finite
two-row partition and the two cross-row pairs stated in that theorem.
"""

from __future__ import annotations

from functools import lru_cache
import json
from math import factorial
from pathlib import Path
import sys


class InputError(ValueError):
    pass


def positive_int(value: object, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise InputError(f"{label} must be a positive integer")
    return value


def two_row_shape(value: object, label: str) -> tuple[int, int]:
    if not isinstance(value, list) or len(value) != 2:
        raise InputError(f"{label} must be a two-entry list")
    first, second = (positive_int(entry, f"{label}[{index}]") for index, entry in enumerate(value))
    if first < second:
        raise InputError(f"{label} must satisfy lambda_1 >= lambda_2")
    return first, second


def cell(value: object, label: str, shape: tuple[int, int]) -> tuple[int, int]:
    if not isinstance(value, list) or len(value) != 2:
        raise InputError(f"{label} must be [row, column]")
    row, column = (positive_int(entry, f"{label}[{index}]") for index, entry in enumerate(value))
    if row not in (1, 2) or column > shape[row - 1]:
        raise InputError(f"{label} is not a cell of the stated shape")
    return row, column


def tableau_count(shape: tuple[int, int]) -> int:
    """Hook-length count f^(p,q) for a two-row straight shape."""
    p, q = shape
    return factorial(p + q) * (p - q + 1) // (factorial(p + 1) * factorial(q))


def skew_count(shape: tuple[int, int], inner: tuple[int, int]) -> int:
    """Count standard tableaux of shape shape/inner by exact maximal-cell DP."""
    outer_cells = [(row, column) for row, length in enumerate(shape, 1) for column in range(1, length + 1)]
    inner_cells = {(row, column) for row, length in enumerate(inner, 1) for column in range(1, length + 1)}
    remaining = [item for item in outer_cells if item not in inner_cells]
    index = {item: position for position, item in enumerate(remaining)}
    successors: list[int] = [0] * len(remaining)
    for position, (row, column) in enumerate(remaining):
        for candidate in ((row, column + 1), (row + 1, column)):
            if candidate in index:
                successors[position] |= 1 << index[candidate]

    @lru_cache(maxsize=None)
    def count(mask: int) -> int:
        if mask == 0:
            return 1
        return sum(count(mask ^ (1 << pos)) for pos in range(len(remaining))
                   if mask & (1 << pos) and not (successors[pos] & mask))

    return count((1 << len(remaining)) - 1)


def source_formula(shape: tuple[int, int], alpha: tuple[int, int], beta: tuple[int, int]) -> tuple[int, list[dict[str, int]], str]:
    (alpha_row, alpha_column), (beta_row, beta_column) = alpha, beta
    terms: list[dict[str, int]] = []
    if alpha_row == 1 and beta_row == 2 and beta_column < alpha_column:
        for t in range(beta_column):
            left = tableau_count((alpha_column - 1, t))
            right = skew_count(shape, (alpha_column, t))
            terms.append({"t": t, "left": left, "right": right, "product": left * right})
        return sum(term["product"] for term in terms), terms, "top-before-bottom"
    if alpha_row == 2 and beta_row == 1 and alpha_column < beta_column:
        for t in range(alpha_column, beta_column):
            left = tableau_count((t, alpha_column - 1))
            right = skew_count(shape, (t, alpha_column))
            terms.append({"t": t, "left": left, "right": right, "product": left * right})
        return sum(term["product"] for term in terms), terms, "bottom-before-top"
    raise InputError("pair does not match either two-row Theorem 4.2 cross-row case")


def direct_restricted_count(shape: tuple[int, int], alpha: tuple[int, int], beta: tuple[int, int]) -> int:
    """Independent ideal DP for extensions that place alpha before beta."""
    cells = [(row, column) for row, length in enumerate(shape, 1) for column in range(1, length + 1)]
    index = {item: position for position, item in enumerate(cells)}
    predecessor_masks: list[int] = [0] * len(cells)
    for position, (row, column) in enumerate(cells):
        for candidate in ((row, column - 1), (row - 1, column)):
            if candidate in index:
                predecessor_masks[position] |= 1 << index[candidate]
    alpha_bit, beta_bit = 1 << index[alpha], 1 << index[beta]
    full = (1 << len(cells)) - 1

    @lru_cache(maxsize=None)
    def count(mask: int) -> int:
        if mask == full:
            return 1
        result = 0
        for pos in range(len(cells)):
            bit = 1 << pos
            if mask & bit or predecessor_masks[pos] & ~mask:
                continue
            if bit == beta_bit and not (mask & alpha_bit):
                continue
            result += count(mask | bit)
        return result

    return count(0)


def integer_claim(payload: dict[str, object], name: str, actual: int) -> None:
    if name in payload and payload[name] != actual:
        raise InputError(f"{name}={payload[name]!r} disagrees with exact value {actual}")


def certify(payload: dict[str, object]) -> dict[str, object]:
    shape = two_row_shape(payload.get("shape"), "shape")
    alpha = cell(payload.get("alpha"), "alpha", shape)
    beta = cell(payload.get("beta"), "beta", shape)
    if alpha == beta:
        raise InputError("alpha and beta must be distinct")
    source_count, terms, source_case = source_formula(shape, alpha, beta)
    direct_count = direct_restricted_count(shape, alpha, beta)
    total = tableau_count(shape)
    if source_count != direct_count:
        raise RuntimeError("source formula and independent ideal recurrence disagree")
    integer_claim(payload, "claimed_restricted_count", source_count)
    integer_claim(payload, "claimed_total_count", total)
    return {"status": "PASS", "shape": list(shape), "alpha": list(alpha), "beta": list(beta),
            "source_case": source_case, "formula_terms": terms, "restricted_extensions": source_count,
            "all_extensions": total, "probability": {"numerator": source_count, "denominator": total},
            "independent_ideal_recurrence": direct_count}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: certify_two_row_pair_order.py INPUT.json", file=sys.stderr)
        return 2
    try:
        payload = json.loads(Path(args[0]).read_text())
        if not isinstance(payload, dict):
            raise InputError("input must be a JSON object")
        print(json.dumps(certify(payload), ensure_ascii=False, sort_keys=True))
        return 0
    except (InputError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "REJECT", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
