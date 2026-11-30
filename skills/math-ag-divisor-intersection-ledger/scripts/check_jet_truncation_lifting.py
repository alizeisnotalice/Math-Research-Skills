#!/usr/bin/env python3
"""Exactly check a supplied finite jet/truncation diagram over Q.

The input gives evaluations V -> V/I^d at consecutive ideal powers and
surjective quotient maps V/I^(d+1) -> V/I^d.  It checks commuting squares,
surjectivity and one claimed ideal-power membership.  Geometry identifying
these matrices with actual jets or thickenings is deliberately external.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


class InputError(ValueError):
    pass


def exact(value, label):
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise InputError(f"{label} is not an exact rational") from error


def positive_integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise InputError(f"{label} must be a positive integer")
    return value


def vector(value, label):
    if not isinstance(value, list) or not value:
        raise InputError(f"{label} must be a nonempty vector")
    return [exact(entry, f"{label}[{i}]") for i, entry in enumerate(value)]


def matrix(value, label, columns=None):
    if not isinstance(value, list) or not value:
        raise InputError(f"{label} must be a nonempty matrix")
    rows = [vector(row, f"{label}[{i}]") for i, row in enumerate(value)]
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise InputError(f"{label} is not rectangular")
    if columns is not None and width != columns:
        raise InputError(f"{label} has {width} columns, expected {columns}")
    return rows


def product(left, right):
    if len(left[0]) != len(right):
        raise InputError("matrix product has incompatible dimensions")
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def apply(left, right):
    if len(left[0]) != len(right):
        raise InputError("matrix/vector product has incompatible dimensions")
    return [sum(row[j] * right[j] for j in range(len(right))) for row in left]


def rank(values):
    work = [row[:] for row in values]
    pivot_row = 0
    for col in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][col]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        divisor = work[pivot_row][col]
        work[pivot_row] = [entry / divisor for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][col]:
                scale = work[row][col]
                work[row] = [a - scale * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def show_matrix(values):
    return [[str(entry) for entry in row] for row in values]


def check(document):
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    attestations = document.get("attestations")
    required = (
        "evaluations_are_actual_restrictions_to_the_stated_thickenings",
        "quotient_maps_are_the_stated_consecutive_truncations",
        "one_common_section_space_and_bases_are_fixed",
        "geometric_hypotheses_for_the_source_lifting_argument_are_supplied",
    )
    if not isinstance(attestations, dict) or any(attestations.get(key) is not True for key in required):
        raise InputError("missing jet-truncation lifting attestations")

    powers = document.get("ideal_powers")
    if not isinstance(powers, list) or len(powers) < 2:
        raise InputError("ideal_powers must list at least two consecutive positive powers")
    powers = [positive_integer(value, "ideal_powers") for value in powers]
    if any(next_power != power + 1 for power, next_power in zip(powers, powers[1:])):
        raise InputError("ideal_powers must be consecutive")

    evaluations_raw = document.get("evaluations")
    if not isinstance(evaluations_raw, list) or len(evaluations_raw) != len(powers):
        raise InputError("evaluations must have one matrix for each ideal power")
    source_dimension = positive_integer(document.get("source_dimension"), "source_dimension")
    evaluations = [matrix(value, f"evaluations[{i}]", source_dimension)
                   for i, value in enumerate(evaluations_raw)]
    maps_raw = document.get("truncation_maps")
    if not isinstance(maps_raw, list) or len(maps_raw) != len(powers) - 1:
        raise InputError("truncation_maps must have one map between consecutive powers")
    maps = []
    for i, value in enumerate(maps_raw):
        target_dimension = len(evaluations[i])
        source_quotient_dimension = len(evaluations[i + 1])
        current = matrix(value, f"truncation_maps[{i}]", source_quotient_dimension)
        if len(current) != target_dimension:
            raise InputError(f"truncation_maps[{i}] has wrong row count")
        maps.append(current)

    section = vector(document.get("claimed_section"), "claimed_section")
    if len(section) != source_dimension:
        raise InputError("claimed_section has wrong source dimension")
    claimed_power = positive_integer(document.get("claimed_ideal_power"), "claimed_ideal_power")
    if claimed_power not in powers:
        raise InputError("claimed_ideal_power is not represented by an evaluation")

    errors = []
    transitions = []
    for i, current in enumerate(maps):
        composite = product(current, evaluations[i + 1])
        compatible = composite == evaluations[i]
        map_rank = rank(current)
        surjective = map_rank == len(current)
        if not compatible:
            errors.append(f"transition {powers[i + 1]}->{powers[i]} does not commute with evaluations")
        if not surjective:
            errors.append(f"transition {powers[i + 1]}->{powers[i]} is not surjective")
        transitions.append({
            "from_ideal_power": powers[i + 1], "to_ideal_power": powers[i],
            "rank": map_rank, "target_dimension": len(current),
            "commutes": compatible, "surjective": surjective,
        })
    target_index = powers.index(claimed_power)
    target_value = apply(evaluations[target_index], section)
    membership = not any(target_value)
    if not membership:
        errors.append(f"claimed_section does not vanish modulo I^{claimed_power}")
    kernels = [{"ideal_power": power, "quotient_dimension": len(evaluation),
                "evaluation_rank": rank(evaluation),
                "kernel_dimension": source_dimension - rank(evaluation)}
               for power, evaluation in zip(powers, evaluations)]
    result = {
        "valid": not errors,
        "source_dimension": source_dimension,
        "powers": powers,
        "truncations": transitions,
        "kernel_ledger": kernels,
        "claimed_ideal_power": claimed_power,
        "claimed_section_image": [str(value) for value in target_value],
        "claimed_ideal_power_membership": membership,
        "scope": ("Exact rational linear algebra for supplied finite restriction and truncation matrices. "
                  "It does not establish that a matrix is a jet/reduced-support restriction, dlt/SNC "
                  "geometry, residue or mixed-Hodge input, semiampleness, or any ambient lifting theorem."),
    }
    if errors:
        result["errors"] = errors
    return result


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
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
