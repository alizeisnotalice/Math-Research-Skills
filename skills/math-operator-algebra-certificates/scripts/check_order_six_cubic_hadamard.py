#!/usr/bin/env python3
"""Exact cube-root phase checks for the order-six S-Hadamard alternative.

The input encodes H_ij = omega**exponents[i][j], with omega a primitive
third root of unity.  No floating-point complex arithmetic is used:
sum omega**a vanishes exactly when its three residue multiplicities agree.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
import sys


ORDER = 6
MODULUS = 3


def _is_int(value: object) -> bool:
    return type(value) is int


def _matrix(payload: dict) -> list[list[int]]:
    raw = payload.get("exponents")
    if not isinstance(raw, list) or len(raw) != ORDER:
        raise ValueError("exponents must be a 6 by 6 integer matrix")
    matrix: list[list[int]] = []
    for row in raw:
        if not isinstance(row, list) or len(row) != ORDER or not all(_is_int(x) for x in row):
            raise ValueError("exponents must be a 6 by 6 integer matrix")
        matrix.append([x % MODULUS for x in row])
    return matrix


def _counts(values: list[int]) -> list[int]:
    tally = Counter(value % MODULUS for value in values)
    return [tally[residue] for residue in range(MODULUS)]


def _uniform_pairs(matrix: list[list[int]], transpose: bool) -> tuple[bool, list[dict[str, object]]]:
    profiles: list[dict[str, object]] = []
    for first in range(ORDER):
        for second in range(first + 1, ORDER):
            if transpose:
                differences = [matrix[index][first] - matrix[index][second] for index in range(ORDER)]
            else:
                differences = [matrix[first][index] - matrix[second][index] for index in range(ORDER)]
            profile = _counts(differences)
            profiles.append({"pair": [first, second], "residue_counts": profile, "phase_sum_zero": profile == [2, 2, 2]})
    return all(bool(item["phase_sum_zero"]) for item in profiles), profiles


def _character(matrix: list[list[int]], charge: list[int]) -> dict[str, object]:
    if len(charge) != ORDER or not all(_is_int(value) for value in charge):
        raise ValueError("each charge must be a six-entry integer vector")
    if sum(charge) != 0:
        raise ValueError("each charge must be balanced (sum zero)")
    phases = [sum(charge[row] * matrix[row][column] for row in range(ORDER)) % MODULUS for column in range(ORDER)]
    profile = _counts(phases)
    return {
        "charge": charge,
        "column_phase_exponents": phases,
        "residue_counts": profile,
        "phase_sum_zero": profile == [2, 2, 2],
        "phase_sum_one": profile == [6, 0, 0],
    }


def check(payload: dict) -> dict:
    if payload.get("modulus", MODULUS) != MODULUS:
        raise ValueError("this source-specific checker supports cube-root phases only (modulus 3)")
    matrix = _matrix(payload)
    require_dephased = payload.get("require_dephased", True)
    if type(require_dephased) is not bool:
        raise ValueError("require_dephased must be boolean")
    dephased = all(matrix[0][index] == 0 and matrix[index][0] == 0 for index in range(ORDER))
    row_hadamard, row_profiles = _uniform_pairs(matrix, False)
    column_hadamard, column_profiles = _uniform_pairs(matrix, True)
    squared = [[2 * value % MODULUS for value in row] for row in matrix]
    square_rows, square_row_profiles = _uniform_pairs(squared, False)
    square_columns, square_column_profiles = _uniform_pairs(squared, True)
    raw_charges = payload.get("charges", [])
    if not isinstance(raw_charges, list):
        raise ValueError("charges must be a list")
    characters = [_character(matrix, charge) for charge in raw_charges]
    certificate_passes = row_hadamard and column_hadamard and square_rows and square_columns
    if require_dephased:
        certificate_passes = certificate_passes and dephased
    return {
        "order": ORDER,
        "phase_modulus": MODULUS,
        "dephased": dephased,
        "hadamard": {
            "row_difference_phase_cancellation": row_hadamard,
            "column_difference_phase_cancellation": column_hadamard,
            "row_profiles": row_profiles,
            "column_profiles": column_profiles,
        },
        "entrywise_square_hadamard": {
            "row_difference_phase_cancellation": square_rows,
            "column_difference_phase_cancellation": square_columns,
            "row_profiles": square_row_profiles,
            "column_profiles": square_column_profiles,
        },
        "characters": characters,
        "certificate_passes": certificate_passes,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_order_six_cubic_hadamard.py INPUT.json")
    try:
        print(json.dumps(check(json.loads(Path(sys.argv[1]).read_text())), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise SystemExit(str(error)) from error
