#!/usr/bin/env python3
"""Exact length and multiplicity ledger for diagonal parameter ideals.

The input is a declared formal-power-series model R=k[[x_1,...,x_h]] and
Q=(x_1^a_1,...,x_h^a_h).  The program verifies only the integer identities
for this declared model; it never recognizes a general local ring or checks
flatness, normalized-length axioms, or Koszul acyclicity.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


class InputError(ValueError):
    """The supplied finite ledger is outside this narrow exact interface."""


REQUIRED_ATTESTATIONS = (
    "formal_power_series_ring_over_a_field",
    "diagonal_coordinate_power_parameter_ideal",
)


def positive_int(value, label):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise InputError(f"{label} must be a positive integer")
    return value


def require_attestations(item):
    flags = item.get("attestations")
    if not isinstance(flags, dict):
        raise InputError("attestations must be an object")
    absent = [name for name in REQUIRED_ATTESTATIONS if flags.get(name) is not True]
    if absent:
        raise InputError("missing caller-supplied algebraic attestations: " + ", ".join(absent))


def diagonal_parameter_ideal(item):
    require_attestations(item)
    powers = item.get("coordinate_powers")
    if not isinstance(powers, list) or not powers:
        raise InputError("coordinate_powers must be a nonempty list of positive integers")
    powers = [positive_int(power, f"coordinate_powers[{index}]")
              for index, power in enumerate(powers)]
    ordinary_power = positive_int(item.get("ordinary_ideal_power", 1), "ordinary_ideal_power")
    uniform_parameter_power = positive_int(
        item.get("uniform_parameter_power", 1), "uniform_parameter_power")

    dimension = len(powers)
    multiplicity = math.prod(powers)
    ordinary_quotient = multiplicity * math.comb(ordinary_power + dimension - 1, dimension)
    graded_piece = multiplicity * math.comb(ordinary_power + dimension - 2, dimension - 1)
    uniform_quotient = (uniform_parameter_power ** dimension) * multiplicity

    # Direct stars-and-bars count for the Q-adic quotient: a residue monomial
    # is classified by its coordinate remainders modulo a_i and a nonnegative
    # exponent vector with total < n.  This independently checks the binomial
    # factor without using any floating point arithmetic.
    simplex_count = sum(math.comb(total + dimension - 1, dimension - 1)
                        for total in range(ordinary_power))
    if simplex_count != math.comb(ordinary_power + dimension - 1, dimension):
        raise AssertionError("integer simplex count disagrees with stars-and-bars identity")

    return {
        "kind": "diagonal_parameter_ideal",
        "valid": True,
        "dimension": dimension,
        "coordinate_powers": powers,
        "parameter_colength": multiplicity,
        "hilbert_samuel_multiplicity": multiplicity,
        "uniform_parameter_power": uniform_parameter_power,
        "uniform_parameter_quotient_colength": uniform_quotient,
        "ordinary_ideal_power": ordinary_power,
        "ordinary_ideal_power_quotient_colength": ordinary_quotient,
        "ordinary_graded_piece_colength": graded_piece,
        "checks": {
            "remainder_classes": multiplicity,
            "simplex_classes_below_ordinary_power": simplex_count,
            "integer_arithmetic_only": True,
        },
        "scope": (
            "For the caller-attested R=k[[x_1,...,x_h]] and "
            "Q=(x_1^a_1,...,x_h^a_h), this is the exact finite monomial count. "
            "It does not establish the attestations or transfer to an arbitrary local ring."
        ),
    }


def check(document):
    items = document.get("tasks") if isinstance(document, dict) else None
    if not isinstance(items, list) or not items:
        return {"valid": False, "errors": ["input must be an object with a nonempty tasks list"]}
    results = []
    for index, item in enumerate(items):
        try:
            if not isinstance(item, dict):
                raise InputError("task must be an object")
            if item.get("kind") != "diagonal_parameter_ideal":
                raise InputError("only kind 'diagonal_parameter_ideal' is supported")
            result = diagonal_parameter_ideal(item)
        except InputError as exc:
            result = {"kind": item.get("kind") if isinstance(item, dict) else None,
                      "valid": False, "errors": [str(exc)]}
        result["index"] = index
        results.append(result)
    return {
        "valid": all(result["valid"] for result in results),
        "results": results,
        "scope": "Finite integer formulas for caller-attested diagonal parameter ideals only.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON finite parameter-ideal ledger")
    parser.add_argument("-o", "--output", type=Path, help="result JSON path (default stdout)")
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"cannot read JSON: {exc}")
    answer = check(document)
    text = json.dumps(answer, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    raise SystemExit(0 if answer["valid"] else 1)


if __name__ == "__main__":
    main()
