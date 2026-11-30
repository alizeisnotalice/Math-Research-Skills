#!/usr/bin/env python3
"""Evaluate the finite coefficient ledger in the toroidal volume correction."""

from __future__ import annotations

import argparse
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
    required = ("normal_integral_equidimensional_toroidal_model", "jacobian_orders_exact",
                "pullback_multiplicities_exact", "exceptionalness_over_source_exact")
    flags = document.get("attestations")
    if not isinstance(flags, dict) or any(flags.get(name) is not True for name in required):
        raise InputError("missing source-specific toroidal-model attestations")
    primes = document.get("base_primes")
    if not isinstance(primes, list) or not primes:
        raise InputError("base_primes must be a nonempty list")
    seen, rows = set(), []
    for index, entry in enumerate(primes):
        if not isinstance(entry, dict):
            raise InputError(f"base_primes[{index}] must be an object")
        identifier = entry.get("id")
        if not isinstance(identifier, str) or not identifier or identifier in seen:
            raise InputError("base prime ids must be unique nonempty strings")
        seen.add(identifier)
        divisors = entry.get("divisors")
        if not isinstance(divisors, list) or not divisors:
            raise InputError(f"base prime {identifier} needs a nonempty divisor list")
        candidates, positive_rows = [], []
        for divisor_index, divisor in enumerate(divisors):
            if not isinstance(divisor, dict):
                raise InputError(f"divisors[{divisor_index}] for {identifier} must be an object")
            multiplicity = integer(divisor.get("pullback_multiplicity"), "pullback_multiplicity")
            jacobian = integer(divisor.get("jacobian_order"), "jacobian_order")
            if multiplicity <= 0:
                raise InputError("pullback_multiplicity must be positive")
            candidates.append(Fraction(1 + jacobian, multiplicity) - 1)
            positive_rows.append(divisor.get("exceptional_over_source") is True)
        correction = max(Fraction(), min(candidates))
        reported = rational(entry.get("reported_correction"), f"reported_correction for {identifier}")
        if reported != correction:
            raise InputError(f"reported_correction for {identifier} is {reported}, but the formula gives {correction}")
        if correction > 0 and not all(positive_rows):
            raise InputError(f"positive correction at {identifier} requires every supplied pullback prime to be exceptional")
        rows.append({"base_prime": identifier, "correction": str(correction),
                     "candidate_values": [str(value) for value in candidates],
                     "pullback_support_is_exceptional": correction == 0 or all(positive_rows)})
    return {"valid": True, "correction_coefficients": rows,
            "scope": "Finite coefficient calculation for an already-attested toroidal model only."}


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
