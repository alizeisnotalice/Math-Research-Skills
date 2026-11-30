#!/usr/bin/env python3
"""Check a finite exact Kleiman-positivity certificate on supplied cone rays."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


class InputError(ValueError):
    pass


def rational(value, label):
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact rational, not a float")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise InputError(f"{label} is not an exact rational") from error


def vector(value, label, dimension=None):
    if not isinstance(value, list) or not value:
        raise InputError(f"{label} must be a nonempty coordinate list")
    if dimension is not None and len(value) != dimension:
        raise InputError(f"{label} has dimension {len(value)}, expected {dimension}")
    return [rational(entry, f"{label}[{index}]") for index, entry in enumerate(value)]


def pairing(left, matrix, right):
    return sum(left[i] * matrix[i][j] * right[j]
               for i in range(len(left)) for j in range(len(right)))


def check(document):
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    required = (
        "complete_closed_polyhedral_curve_cone",
        "intersection_pairing_table_is_exact",
        "N_nef_on_the_supplied_cone",
        "H_ample_on_the_supplied_cone",
        "K_is_the_source_divisor",
        "kleiman_criterion_applies",
    )
    attestations = document.get("attestations")
    if not isinstance(attestations, dict) or any(attestations.get(item) is not True for item in required):
        raise InputError("missing complete-polyhedral-cone/Kleiman attestations")

    matrix_raw = document.get("intersection_matrix")
    if not isinstance(matrix_raw, list) or not matrix_raw:
        raise InputError("intersection_matrix must be a nonempty square matrix")
    dimension = len(matrix_raw)
    matrix = [vector(row, f"intersection_matrix[{index}]", dimension)
              for index, row in enumerate(matrix_raw)]
    n_divisor = vector(document.get("N"), "N", dimension)
    h_divisor = vector(document.get("H"), "H", dimension)
    k_divisor = vector(document.get("K"), "K", dimension)
    eta = rational(document.get("eta"), "eta")
    if eta <= 0:
        raise InputError("eta must be positive")
    expected_k = [n_divisor[index] + eta * h_divisor[index] for index in range(dimension)]
    if k_divisor != expected_k:
        raise InputError("K is not exactly N + eta H")

    rays_raw = document.get("rays")
    if not isinstance(rays_raw, list) or not rays_raw:
        raise InputError("rays must be a nonempty list")
    seen, rows = set(), []
    for index, entry in enumerate(rays_raw):
        if not isinstance(entry, dict):
            raise InputError(f"rays[{index}] must be an object")
        identifier = entry.get("id")
        if not isinstance(identifier, str) or not identifier or identifier in seen:
            raise InputError("ray ids must be unique nonempty strings")
        seen.add(identifier)
        curve = vector(entry.get("coordinates"), f"rays[{index}].coordinates", dimension)
        if not any(curve):
            raise InputError(f"ray {identifier} must be nonzero")
        n_degree = pairing(n_divisor, matrix, curve)
        h_degree = pairing(h_divisor, matrix, curve)
        k_degree = pairing(k_divisor, matrix, curve)
        if n_degree < 0:
            raise InputError(f"N has negative supplied-cone pairing on {identifier}: {n_degree}")
        if h_degree <= 0:
            raise InputError(f"H is not positive on supplied ray {identifier}: {h_degree}")
        if k_degree <= 0:
            raise InputError(f"K is not positive on supplied ray {identifier}: {k_degree}")
        rows.append({"ray": identifier, "N_pairing": str(n_degree),
                     "H_pairing": str(h_degree), "K_pairing": str(k_degree)})
    return {
        "valid": True,
        "eta": str(eta),
        "pairings": rows,
        "conclusion": (
            "K is strictly positive on every supplied nonzero extremal ray. "
            "Subject to the supplied complete-cone and Kleiman attestations, K is ample."
        ),
        "scope": "Finite exact certificate only; it does not establish completeness of the cone, nefness, ampleness, or Kleiman's criterion.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
