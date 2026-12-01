#!/usr/bin/env python3
"""Certify a finite three-shift rank calculation for Aptekarev's recurrence.

The three columns are the public recurrence solutions ``q``, ``p``, and
``r`` with their printed initial values from A. I. Aptekarev, arXiv:0902.1768v2,
physical p.3, equation (8). This program supplies a finite linear-algebra
witness only. It does not use that paper's equations (9)--(11), or control a
gcd, a reduced linear form, an approximation error, or any limiting property
of Euler's constant.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

from aptekarev_reduced_prime_audit import is_prime
from check_aptekarev_mixed_forms import integer_sequence, original_coefficients


def determinant(matrix: list[list[int]]) -> int:
    """Return the determinant of a three-by-three integer matrix."""
    return (
        matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
        - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
        + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    )


def rational_rank(matrix: list[list[int]]) -> int:
    """Return the rank of a three-by-three integer matrix over Q.

    Checking the minors, rather than inferring rank from a nonzero determinant,
    makes the output meaningful for a user-selected singular triple as well.
    """
    if determinant(matrix) != 0:
        return 3
    for row_a in range(3):
        for row_b in range(row_a + 1, 3):
            for column_a in range(3):
                for column_b in range(column_a + 1, 3):
                    if (matrix[row_a][column_a] * matrix[row_b][column_b]
                            != matrix[row_a][column_b] * matrix[row_b][column_a]):
                        return 2
    return 1 if any(entry != 0 for row in matrix for entry in row) else 0


def rank_mod_prime(matrix: list[list[int]], prime: int) -> tuple[int, list[dict[str, int]]]:
    """Gaussian elimination over the supplied prime field, with pivot data."""
    work = [[entry % prime for entry in row] for row in matrix]
    pivots: list[dict[str, int]] = []
    pivot_row = 0
    for column in range(3):
        candidate = next((row for row in range(pivot_row, 3) if work[row][column]), None)
        if candidate is None:
            continue
        work[pivot_row], work[candidate] = work[candidate], work[pivot_row]
        inverse = pow(work[pivot_row][column], -1, prime)
        work[pivot_row] = [(inverse * entry) % prime for entry in work[pivot_row]]
        for row in range(3):
            if row == pivot_row:
                continue
            scale = work[row][column]
            work[row] = [(entry - scale * pivot_entry) % prime
                         for entry, pivot_entry in zip(work[row], work[pivot_row], strict=True)]
        pivots.append({"row": pivot_row, "column": column})
        pivot_row += 1
    return pivot_row, pivots


def parse(path: Path) -> tuple[list[int], int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {"indices", "prime"}:
        raise ValueError("input must have exactly indices and prime")
    indices = data["indices"]
    valid_indices = (
        isinstance(indices, list) and len(indices) == 3
        and all(isinstance(index, int) and not isinstance(index, bool) and index >= 0 for index in indices)
        and len(set(indices)) == 3
    )
    if not valid_indices:
        raise ValueError("indices must be three distinct nonnegative integers")
    prime = data["prime"]
    if isinstance(prime, bool) or not isinstance(prime, int) or not is_prime(prime):
        raise ValueError("prime must be a prime integer")
    return sorted(indices), prime


def certificate(path: Path) -> dict[str, Any]:
    indices, prime = parse(path)
    maximum = max(indices)
    p_values = integer_sequence((0, 2, 31), maximum)
    q_values = integer_sequence((1, 3, 50), maximum)
    r_values = integer_sequence((0, 1, 24), maximum)
    matrix = [[q_values[index], p_values[index], r_values[index]] for index in indices]
    det = determinant(matrix)
    q_rank = rational_rank(matrix)
    modular_rank, pivots = rank_mod_prime(matrix, prime)
    recurrence_steps = []
    for index in range(2, maximum):
        leading, _, _, _ = original_coefficients(index)
        recurrence_steps.append({
            "step": index,
            "leading_coefficient_mod_prime": leading % prime,
            "invertible_mod_prime": leading % prime != 0,
        })
    singular_steps = [row["step"] for row in recurrence_steps if not row["invertible_mod_prime"]]
    return {
        "certificate": "finite-aptekarev-three-shift-rank",
        "source": "A. I. Aptekarev, arXiv:0902.1768v2, physical p.3, equation (8)",
        "indices": indices,
        "columns": ["q_n", "p_n", "r_n"],
        "evaluation_matrix": [[str(entry) for entry in row] for row in matrix],
        "determinant": str(det),
        "rational_rank": q_rank,
        "prime": prime,
        "determinant_mod_prime": det % prime,
        "rank_mod_prime": modular_rank,
        "mod_prime_pivots": pivots,
        "recurrence_steps": recurrence_steps,
        "singular_recurrence_steps_mod_prime": singular_steps,
        "scope": (
            "A nonzero determinant proves linear independence of exactly these three finite evaluations. "
            "The finite-field rank uses unreduced recurrence values. It does not determine which primes survive "
            "any gcd reduction, establish an error bound, or prove irrationality of gamma."
        ),
    }


def self_test() -> None:
    root = Path(__file__).resolve().parents[1] / "examples"
    result = certificate(root / "aptekarev-shift-rank-positive.json")
    assert result["determinant"] == "7056"
    assert result["rational_rank"] == result["rank_mod_prime"] == 3
    assert result["singular_recurrence_steps_mod_prime"] == []
    rank_drop = certificate(root / "aptekarev-shift-rank-drop.json")
    assert rank_drop["rational_rank"] == 3
    assert rank_drop["rank_mod_prime"] == 2
    assert rank_drop["singular_recurrence_steps_mod_prime"] == []
    special = certificate(root / "aptekarev-shift-rank-singular-step.json")
    assert special["rational_rank"] == 3
    assert special["rank_mod_prime"] == 3
    assert special["singular_recurrence_steps_mod_prime"] == [2]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if (args.input is None) == (not args.self_test):
        parser.error("choose exactly one of --input or --self-test")
    try:
        if args.self_test:
            self_test()
            print(json.dumps({"self_test": "passed", "public_initial_determinant": 7056}, sort_keys=True))
        else:
            print(json.dumps(certificate(args.input), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
