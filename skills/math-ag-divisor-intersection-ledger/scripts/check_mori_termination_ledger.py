#!/usr/bin/env python3
"""Check the finite witness-and-cycle ledger used in fourfold flip tails."""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path


class InputError(ValueError):
    pass


def integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int):
        raise InputError(f"{label} must be an integer")
    return value


def rational(value, label):
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact rational")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise InputError(f"{label} is not an exact rational") from error


def check(document):
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    required = (
        "fixed_finite_witness_set",
        "witness_targets_are_exact",
        "source_hypotheses_for_witness_coverage",
        "surface_class_ranks_are_exact",
    )
    flags = document.get("attestations")
    if not isinstance(flags, dict) or any(flags.get(name) is not True for name in required):
        raise InputError("missing Mori-tail attestations")
    denominator = integer(document.get("denominator"), "denominator")
    if denominator <= 0:
        raise InputError("denominator must be positive")
    events = document.get("events")
    if not isinstance(events, list) or not events:
        raise InputError("events must be a nonempty list")

    witness_values = defaultdict(list)
    cycle_values = []
    saw_cycle = False
    witnesses, witness_event_count, cycle_step_count = set(), 0, 0
    for index, event in enumerate(events):
        if not isinstance(event, dict):
            raise InputError(f"events[{index}] must be an object")
        kind = event.get("kind")
        if kind == "witness":
            if saw_cycle:
                raise InputError("witness events must precede the post-witness cycle tail")
            witness = event.get("witness")
            if not isinstance(witness, str) or not witness:
                raise InputError(f"events[{index}].witness must be a nonempty string")
            value = rational(event.get("target_discrepancy"), f"events[{index}].target_discrepancy")
            if not (Fraction(1) < value <= Fraction(2)):
                raise InputError(f"witness {witness} has target discrepancy outside (1, 2]")
            if (value * denominator).denominator != 1:
                raise InputError(f"witness {witness} is not in (1/denominator)Z")
            previous = witness_values[witness]
            if previous and value <= previous[-1]:
                raise InputError(f"witness {witness} does not have strictly increasing target discrepancies")
            witness_values[witness].append(value)
            witnesses.add(witness)
            witness_event_count += 1
        elif kind == "cycle":
            saw_cycle = True
            before = integer(event.get("c2_before"), f"events[{index}].c2_before")
            after = integer(event.get("c2_after"), f"events[{index}].c2_after")
            if before < 0 or after < 0:
                raise InputError("surface-class ranks must be nonnegative")
            if before <= after:
                raise InputError("each post-witness cycle event must strictly lower c2")
            if cycle_values and before != cycle_values[-1]:
                raise InputError("cycle c2 values must form one continuous tail")
            cycle_values.extend((before, after) if not cycle_values else (after,))
            cycle_step_count += 1
        else:
            raise InputError(f"events[{index}].kind must be witness or cycle")
    if not witnesses:
        raise InputError("at least one witness event is required")
    if not cycle_values:
        raise InputError("at least one post-witness cycle event is required")
    maximum_witness_events = denominator * len(witnesses)
    if witness_event_count > maximum_witness_events:
        raise InputError("witness count exceeds the discrete-value bound")
    maximum_cycle_steps = cycle_values[0]
    if cycle_step_count > maximum_cycle_steps:
        raise InputError("cycle count exceeds the nonnegative c2 descent bound")
    return {
        "valid": True,
        "witnesses": {key: [str(value) for value in values] for key, values in sorted(witness_values.items())},
        "witness_event_count": witness_event_count,
        "maximum_witness_events": maximum_witness_events,
        "c2_tail": cycle_values,
        "cycle_step_count": cycle_step_count,
        "maximum_cycle_steps": maximum_cycle_steps,
        "maximum_recorded_events": maximum_witness_events + maximum_cycle_steps,
        "scope": "Exact finite ledger only; witness coverage and geometric flip hypotheses are supplied attestations.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        answer = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(answer, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
