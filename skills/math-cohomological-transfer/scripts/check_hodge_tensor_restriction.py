#!/usr/bin/env python3
"""Verify the finite rational identity in Lemma 9.1 of the cited source.

This is intentionally a matrix certificate checker.  It does not decide whether
the supplied maps are Hodge maps or algebraic correspondences.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def q(value: object) -> Fraction:
    return Fraction(str(value))


def matrix(values: object, name: str) -> list[list[Fraction]]:
    if not isinstance(values, list) or not values or not all(isinstance(row, list) and row for row in values):
        raise ValueError(f"{name} must be a nonempty rectangular matrix")
    result = [[q(entry) for entry in row] for row in values]
    width = len(result[0])
    if any(len(row) != width for row in result):
        raise ValueError(f"{name} is not rectangular")
    return result


def shape(a: list[list[Fraction]]) -> tuple[int, int]:
    return len(a), len(a[0])


def transpose(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [list(column) for column in zip(*a)]


def product(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    rows, inner = shape(a)
    inner_b, cols = shape(b)
    if inner != inner_b:
        raise ValueError(f"matrix product has incompatible shapes {rows}x{inner} and {inner_b}x{cols}")
    return [[sum((a[i][k] * b[k][j] for k in range(inner)), Fraction()) for j in range(cols)] for i in range(rows)]


def identity(n: int) -> list[list[Fraction]]:
    return [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]


def inverse(a: list[list[Fraction]], name: str) -> list[list[Fraction]]:
    n, m = shape(a)
    if n != m:
        raise ValueError(f"{name} must be square")
    work = [row[:] + identity(n)[i] for i, row in enumerate(a)]
    for column in range(n):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            raise ValueError(f"{name} is singular")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [entry / scale for entry in work[column]]
        for row in range(n):
            if row != column and work[row][column]:
                scale = work[row][column]
                work[row] = [entry - scale * pivot_entry for entry, pivot_entry in zip(work[row], work[column])]
    return [row[n:] for row in work]


def format_matrix(a: list[list[Fraction]]) -> list[list[str]]:
    return [[str(entry) for entry in row] for row in a]


def fail(message: str) -> None:
    print(f"REJECT: {message}", file=sys.stderr)
    raise SystemExit(2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Check the exact tensor restriction identity of Lemma 9.1.")
    parser.add_argument("certificate", type=Path, help="JSON finite-dimensional rational matrix certificate")
    args = parser.parse_args()
    try:
        data = json.loads(args.certificate.read_text())
        eu = matrix(data["ambient_polarization"], "ambient_polarization")
        et = matrix(data["restricted_polarization"], "restricted_polarization")
        inclusion = matrix(data["inclusion"], "inclusion")
        retraction = matrix(data["retraction"], "retraction")
        ambient, ambient_again = shape(eu)
        restricted, restricted_again = shape(et)
        if ambient != ambient_again or restricted != restricted_again:
            fail("both polarizations must be square")
        if shape(inclusion) != (ambient, restricted):
            fail("inclusion must have shape ambient_dimension x restricted_dimension")
        if shape(retraction) != (restricted, ambient):
            fail("retraction must have shape restricted_dimension x ambient_dimension")
        if product(retraction, inclusion) != identity(restricted):
            fail("retraction ∘ inclusion is not the identity")
        b = product(product(inverse(et, "restricted_polarization"), transpose(inclusion)), eu)
        asserted_b = data.get("asserted_second_slot_map")
        if asserted_b is not None and matrix(asserted_b, "asserted_second_slot_map") != b:
            fail("asserted_second_slot_map is not E_T^-1 i^vee E_U")
        endomorphisms = data.get("endomorphisms")
        if not isinstance(endomorphisms, list) or not endomorphisms:
            fail("endomorphisms must be a nonempty list")
        eu_inverse_transpose = transpose(inverse(eu, "ambient_polarization"))
        et_inverse_transpose = transpose(inverse(et, "restricted_polarization"))
        labels: list[str] = []
        for item in endomorphisms:
            if not isinstance(item, dict):
                fail("every endomorphism entry must be an object")
            label = str(item.get("label", f"endomorphism-{len(labels) + 1}"))
            j = matrix(item["matrix"], f"endomorphism {label}")
            if shape(j) != (ambient, ambient):
                fail(f"endomorphism {label} does not act on the ambient space")
            # Tensor coordinates use columns for the second tensor factor:
            # iota(j,E) = j (E^{-1})^T.  Thus p ⊗ b is p iota b^T.
            left = product(product(product(retraction, product(j, eu_inverse_transpose)), transpose(b)), identity(restricted))
            right = product(product(product(retraction, product(j, inclusion)), et_inverse_transpose), identity(restricted))
            if left != right:
                fail(f"tensor restriction identity fails for {label}")
            labels.append(label)
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        fail(str(error))
    print(json.dumps({
        "status": "PASS",
        "lemma": "Kuga-Satake Lemma 9.1 finite rational identity",
        "ambient_dimension": ambient,
        "restricted_dimension": restricted,
        "checked_endomorphisms": labels,
        "second_slot_map": format_matrix(b),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
