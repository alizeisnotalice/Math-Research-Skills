#!/usr/bin/env python3
"""Exact finite checks behind two supplied valuation-slice calculations.

This intentionally verifies only finite counting and finite length convolution.
It does not construct valuations, quotient charts, or asymptotic volume limits.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path


class InputError(ValueError):
    """An input does not meet this finite checker's contract."""


def exact(value: object, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise InputError(f"{label} is not an exact rational") from exc


def positive_integer(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise InputError(f"{label} must be a positive integer")
    return value


def require(task: dict, names: tuple[str, ...]) -> None:
    flags = task.get("attestations")
    if not isinstance(flags, dict):
        raise InputError("attestations must be an object")
    missing = [name for name in names if flags.get(name) is not True]
    if missing:
        raise InputError("missing caller-supplied attestations: " + ", ".join(missing))


def cyclic_slice_character_counts(task: dict) -> dict:
    """Enumerate the exact finite simplex/character count from Lemma 3.3."""
    modulus = positive_integer(task.get("modulus"), "modulus")
    cutoff = positive_integer(task.get("cutoff"), "cutoff")
    character = task.get("character")
    if isinstance(character, bool) or not isinstance(character, int):
        raise InputError("character must be an integer")
    weights = task.get("character_weights")
    if (not isinstance(weights, list) or len(weights) != 3 or
            any(isinstance(w, bool) or not isinstance(w, int) for w in weights)):
        raise InputError("character_weights must be a list of three integers")
    if any(w < 0 or w >= modulus for w in weights):
        raise InputError("character_weights must lie in [0, modulus)")
    generated = __import__("math").gcd(modulus, *weights)
    if generated != 1:
        raise InputError("character_weights do not generate the cyclic character group")
    target = character % modulus
    counts: Counter[int] = Counter()
    for x in range(cutoff):
        for y in range(cutoff - x):
            for z in range(cutoff - x - y):
                counts[(weights[0] * x + weights[1] * y + weights[2] * z) % modulus] += 1
    total = sum(counts.values())
    expected_total = cutoff * (cutoff + 1) * (cutoff + 2) // 6
    if total != expected_total:
        raise AssertionError("simplex enumeration total is inconsistent")
    expected = task.get("expected_target_count")
    if expected is not None and expected != counts[target]:
        raise InputError(f"expected_target_count is {expected}, but exact count is {counts[target]}")
    return {
        "kind": "cyclic_slice_character_counts",
        "valid": True,
        "cutoff": cutoff,
        "modulus": modulus,
        "target_character": target,
        "target_count": counts[target],
        "all_character_counts": {str(key): counts[key] for key in range(modulus)},
        "simplex_total": total,
    }


def gauss_cutoff_sum(task: dict) -> dict:
    """Check the finite power-series length decomposition in a supplied table."""
    require(task, ("base_lengths_are_valuation_ideal_colengths",
                   "gauss_extension_uses_the_declared_step",
                   "complete_base_length_table_for_this_cutoff"))
    cutoff = exact(task.get("cutoff"), "cutoff")
    step = exact(task.get("extension_step"), "extension_step")
    if cutoff <= 0 or step <= 0:
        raise InputError("cutoff and extension_step must be strictly positive")
    raw_table = task.get("base_lengths")
    if not isinstance(raw_table, dict):
        raise InputError("base_lengths must map exact cutoff strings to nonnegative integer lengths")
    table: dict[Fraction, int] = {}
    for key, value in raw_table.items():
        level = exact(key, "base_lengths key")
        if (isinstance(value, bool) or not isinstance(value, int) or value < 0):
            raise InputError("every base length must be a nonnegative integer")
        table[level] = value
    levels: list[Fraction] = []
    index = 0
    while cutoff - index * step > 0:
        levels.append(cutoff - index * step)
        index += 1
    absent = [str(level) for level in levels if level not in table]
    if absent:
        raise InputError("base_lengths omits required levels: " + ", ".join(absent))
    convolution = sum(table[level] for level in levels)
    reported = task.get("reported_extension_length")
    if (isinstance(reported, bool) or not isinstance(reported, int) or reported < 0):
        raise InputError("reported_extension_length must be a nonnegative integer")
    if reported != convolution:
        raise InputError(f"reported_extension_length is {reported}, but convolution is {convolution}")
    return {
        "kind": "gauss_cutoff_sum",
        "valid": True,
        "levels": [str(level) for level in levels],
        "base_lengths": [table[level] for level in levels],
        "extension_length": convolution,
    }


def main(path: Path) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    tasks = data.get("tasks") if isinstance(data, dict) else None
    if not isinstance(tasks, list) or not tasks:
        raise InputError("top-level object must contain a nonempty tasks list")
    checks = []
    for task in tasks:
        if not isinstance(task, dict):
            raise InputError("each task must be an object")
        kind = task.get("kind")
        if kind == "cyclic_slice_character_counts":
            checks.append(cyclic_slice_character_counts(task))
        elif kind == "gauss_cutoff_sum":
            checks.append(gauss_cutoff_sum(task))
        else:
            raise InputError(f"unsupported kind {kind!r}")
    print(json.dumps({"valid": True, "checks": checks}, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(Path(sys.argv[1])))
    except (IndexError, InputError, json.JSONDecodeError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, sort_keys=True))
        raise SystemExit(2)
