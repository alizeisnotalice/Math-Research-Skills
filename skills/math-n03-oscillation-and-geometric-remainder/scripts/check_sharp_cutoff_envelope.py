#!/usr/bin/env python3
"""Check a finite endpoint-error ledger for a logarithmic sharp cutoff."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def positive_integer(value, name):
    if type(value) is not int or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def endpoint_weight(index, scale, height, order):
    return sum(
        (Fraction(1, 1) / (1 + Fraction(height * abs(index - endpoint), scale)) ** order
         for endpoint in (scale, 2 * scale)),
        Fraction(),
    )


def check(document):
    if not isinstance(document, dict):
        raise ValueError("input must be a JSON object")
    allowed = {"scale", "height", "order", "coefficient_bound", "terms", "claimed_total"}
    if set(document) != allowed:
        raise ValueError(f"expected exactly {sorted(allowed)}")
    scale = positive_integer(document["scale"], "scale")
    height = positive_integer(document["height"], "height")
    order = positive_integer(document["order"], "order")
    if height > scale:
        raise ValueError("height must not exceed scale")
    coefficient_bound = rational(document["coefficient_bound"], "coefficient_bound")
    if coefficient_bound < 0:
        raise ValueError("coefficient_bound must be nonnegative")
    terms = document["terms"]
    if not isinstance(terms, list) or not terms:
        raise ValueError("terms must be a nonempty list")
    seen = set()
    verified = []
    total = Fraction()
    for position, raw in enumerate(terms):
        if not isinstance(raw, dict) or set(raw) != {"n", "coefficient_abs", "error_abs"}:
            raise ValueError(f"terms[{position}] must have n, coefficient_abs, error_abs")
        n = positive_integer(raw["n"], f"terms[{position}].n")
        if not Fraction(scale, 2) < n < 4 * scale:
            raise ValueError(f"terms[{position}].n is outside the cutoff support window")
        if n in seen:
            raise ValueError("each integer norm may occur once")
        seen.add(n)
        coefficient = rational(raw["coefficient_abs"], f"terms[{position}].coefficient_abs")
        error = rational(raw["error_abs"], f"terms[{position}].error_abs")
        if coefficient < 0 or error < 0:
            raise ValueError("absolute values must be nonnegative")
        if coefficient > coefficient_bound:
            raise ValueError(f"terms[{position}] exceeds coefficient_bound")
        envelope = coefficient * endpoint_weight(n, scale, height, order)
        if error > envelope:
            raise ValueError(f"terms[{position}] exceeds its endpoint envelope")
        total += error
        verified.append({"n": n, "envelope": str(envelope), "error": str(error)})
    lattice_sum = sum(
        (endpoint_weight(n, scale, height, order)
         for n in range(scale // 2 + 1, 4 * scale)),
        Fraction(),
    )
    finite_budget = coefficient_bound * lattice_sum
    if total > finite_budget:
        raise AssertionError("termwise endpoint envelopes did not sum to their finite budget")
    claimed = rational(document["claimed_total"], "claimed_total")
    if total > claimed:
        raise ValueError(f"actual total {total} exceeds claimed_total {claimed}")
    return {
        "status": "accepted",
        "scale": scale,
        "height": height,
        "order": order,
        "terms_checked": len(verified),
        "total_error": str(total),
        "claimed_total": str(claimed),
        "finite_endpoint_budget": str(finite_budget),
        "lattice_weight_sum": str(lattice_sum),
        "term_ledgers": verified,
        "scope": "Finite error-envelope aggregation only. The caller supplies a valid smooth cutoff and its termwise endpoint bounds.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.certificate.read_text())), sort_keys=True))
    except (OSError, json.JSONDecodeError, ValueError, AssertionError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
