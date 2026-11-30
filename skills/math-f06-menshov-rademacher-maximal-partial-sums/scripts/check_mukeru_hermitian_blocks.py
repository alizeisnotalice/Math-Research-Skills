#!/usr/bin/env python3
"""Certify finite dyadic-block budgets for Hermitian second moments.

The input records c_i=|a_i| and G_ij=|E[X_i conjugate(X_j)]|.  It is
deliberately an algebraic certificate: it verifies the finite quantities
entering the Rademacher--Menshov block argument, not that a supplied matrix
comes from random variables or an infinite-series conclusion.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def fraction(value: object, field: str) -> Fraction:
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{field} must be an integer or a p/q string") from error
    raise ValueError(f"{field} must be an integer or a p/q string")


def positive_moduli(value: object) -> list[Fraction]:
    if not isinstance(value, list) or not value:
        raise ValueError("coefficient_moduli must be a nonempty list")
    result = [fraction(item, "coefficient_moduli") for item in value]
    if any(item < 0 for item in result):
        raise ValueError("coefficient_moduli must be nonnegative")
    return result


def matrix(value: object, size: int) -> list[list[Fraction]]:
    if not isinstance(value, list) or len(value) != size:
        raise ValueError("absolute_hermitian_moments must be a square matrix")
    result: list[list[Fraction]] = []
    for row in value:
        if not isinstance(row, list) or len(row) != size:
            raise ValueError("absolute_hermitian_moments must be a square matrix")
        parsed = [fraction(item, "absolute_hermitian_moments") for item in row]
        if any(item < 0 for item in parsed):
            raise ValueError("absolute_hermitian_moments must be nonnegative")
        result.append(parsed)
    if any(result[i][j] != result[j][i] for i in range(size) for j in range(size)):
        raise ValueError("absolute_hermitian_moments must be symmetric")
    return result


def checked_claim(payload: dict, key: str, actual: Fraction) -> bool:
    claimed = payload.get(key)
    if claimed is None:
        return False
    if fraction(claimed, key) != actual:
        raise ValueError(f"{key} differs from the exact computed value")
    return True


def validate(payload: object) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    if payload.get("moment_convention") != "hermitian":
        raise ValueError(
            "moment_convention must be 'hermitian': use |E[X_i conjugate(X_j)]|, not bilinear E[X_i X_j]"
        )
    moduli = positive_moduli(payload.get("coefficient_moduli"))
    moments = matrix(payload.get("absolute_hermitian_moments"), len(moduli))
    size = len(moduli)
    blocks: list[dict[str, object]] = []
    source_total = Fraction()
    sharpened_total = Fraction()
    start = 1
    level = 0
    while start <= size:
        stop = min(2 ** (level + 1) - 1, size)
        indices = range(start - 1, stop)
        energy = sum(
            (moduli[i] * moduli[j] * moments[i][j] for i in indices for j in indices),
            Fraction(),
        )
        source_bound = (level + 2) ** 2 * energy
        sharpened_bound = (level + 1) ** 2 * energy
        source_total += source_bound
        sharpened_total += sharpened_bound
        blocks.append(
            {
                "level": level,
                "one_based_interval": [start, stop],
                "absolute_block_energy_Qk": str(energy),
                "printed_lemma_square_bound": str(source_bound),
                "sharpened_dyadic_square_bound": str(sharpened_bound),
            }
        )
        start = stop + 1
        level += 1
    claims = {
        "claimed_block_absolute_energies_verified": False,
        "claimed_printed_block_sum_bound_verified": checked_claim(
            payload, "claimed_printed_block_sum_bound", source_total
        ),
        "claimed_sharpened_block_sum_bound_verified": checked_claim(
            payload, "claimed_sharpened_block_sum_bound", sharpened_total
        ),
    }
    claimed_energies = payload.get("claimed_block_absolute_energies")
    if claimed_energies is not None:
        if not isinstance(claimed_energies, list) or len(claimed_energies) != len(blocks):
            raise ValueError("claimed_block_absolute_energies must match the dyadic block count")
        actual_energies = [fraction(row["absolute_block_energy_Qk"], "computed energy") for row in blocks]
        if [fraction(item, "claimed_block_absolute_energies") for item in claimed_energies] != actual_energies:
            raise ValueError("claimed_block_absolute_energies differs from the exact computed values")
        claims["claimed_block_absolute_energies_verified"] = True
    return {
        "terms": size,
        "moment_convention_verified": "hermitian",
        "blocks": blocks,
        "printed_lemma_block_max_square_sum_bound": str(source_total),
        "sharpened_dyadic_block_max_square_sum_bound": str(sharpened_total),
        "claims": claims,
        "implication": (
            "If the supplied entries are |E[X_i conjugate(X_j)]|, then the listed "
            "sums bound the sum of the dyadic intrablock maximum second moments. "
            "The sharpened column follows from the finite dyadic proof with a "
            "(level+1)^2 factor; the printed-paper column retains its (level+2)^2 factor."
        ),
        "scope": (
            "Finite ordered blocks only. This does not establish matrix realizability, "
            "the paper's printed complex bilinear theorem, its 8L constant, or an "
            "infinite-series convergence claim."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = validate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
