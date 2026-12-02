#!/usr/bin/env python3
"""Certify the finite rational numerical gate in the R345 coverage barrier.

This does not construct the Euclidean configuration or a marking system.  It
only evaluates the consequent cap after the whole-construction hypotheses have
been independently established and explicitly attested in the input.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


D = Q(7, 5)
PIECE_BASE = Q(6, 5)
ATTESTATIONS = {
    "whole_finite_atomic_construction",
    "equal_disjoint_observation_pieces",
    "one_marked_r343_row_for_every_touched_piece",
    "r343_envelope_hypotheses_for_selected_rows",
}


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact rational, not a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} must be an exact rational") from error


def render(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def ceil_fraction(value: Q) -> int:
    return -(-value.numerator // value.denominator)


def validate(payload: Any) -> tuple[dict[str, Any], int]:
    if not isinstance(payload, dict):
        raise ValueError("input must be an object")
    required = {
        "mode", "dimension", "eta", "t", "q", "h", "actual_delta",
        "delta_enclosure", "r_star_upper", "attestations",
    }
    if set(payload) != required:
        raise ValueError("input must contain exactly mode, dimension, eta, t, q, h, actual_delta, delta_enclosure, r_star_upper, attestations")
    if payload["mode"] != "shared-source-coverage-barrier-r345":
        raise ValueError("mode must be shared-source-coverage-barrier-r345")
    n = payload["dimension"]
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("dimension must be a positive integer")

    eta = rational(payload["eta"], "eta")
    t = rational(payload["t"], "t")
    q = rational(payload["q"], "q")
    h = rational(payload["h"], "h")
    delta = rational(payload["actual_delta"], "actual_delta")
    enclosure = rational(payload["delta_enclosure"], "delta_enclosure")
    r_star_upper = rational(payload["r_star_upper"], "r_star_upper")
    if not Q(1, 2) < eta <= 1:
        raise ValueError("require 1/2 < eta <= 1")
    if not 1 / eta < t < 2:
        raise ValueError("require 1/eta < t < 2")
    if not 1 / (eta * t) < q < 1:
        raise ValueError("require 1/(eta*t) < q < 1")
    if not Q(0) <= h < 1:
        raise ValueError("require 0 <= h < 1")
    if not Q(0) <= delta < 1:
        raise ValueError("require 0 <= actual_delta < 1")
    # For 0 <= delta < 1, this is exactly delta <= 1 - sqrt(3)/2.
    if (1 - delta) ** 2 < Q(3, 4):
        raise ValueError("actual_delta violates delta <= 1-sqrt(3)/2")
    # The envelope only needs to dominate the supplied, independently checked
    # actual width.  It may be tighter than the universal irrational threshold
    # or, conservatively, much wider; only the latter can lose exponential decay.
    if enclosure < delta:
        raise ValueError("require actual_delta <= delta_enclosure")
    if r_star_upper <= 0 or r_star_upper ** n < 2 / (eta * t):
        raise ValueError("r_star_upper must certify r_star_upper^dimension >= 2/(eta*t)")

    raw_attestations = payload["attestations"]
    if not isinstance(raw_attestations, dict) or set(raw_attestations) != ATTESTATIONS:
        raise ValueError("attestations must contain exactly the four documented whole-construction gates")
    if any(type(value) is not bool for value in raw_attestations.values()):
        raise ValueError("every attestation must be boolean")

    beta = eta * t * q - 1
    base = 1 + 2 * enclosure * r_star_upper / D
    if beta <= 0:
        raise ValueError("require beta=eta*t*q-1>0")
    pieces = ceil_fraction(PIECE_BASE ** n)
    raw_touched_cap = (base ** n + 2 / beta) / beta
    integer_touched_cap = min(pieces, raw_touched_cap.numerator // raw_touched_cap.denominator)
    relative_volume_cap = Q(integer_touched_cap, pieces)
    gates_passed = all(raw_attestations.values())
    return {
        "status": "certified-conditional-coverage-cap" if gates_passed else "rejected",
        "claim_verified": gates_passed,
        "dimension": n,
        "eta": render(eta),
        "t": render(t),
        "q": render(q),
        "h": render(h),
        "beta": render(beta),
        "D": render(D),
        "actual_delta": render(delta),
        "actual_delta_predicate": "(1-delta)^2 >= 3/4, equivalent here to delta <= 1-sqrt(3)/2",
        "delta_enclosure": render(enclosure),
        "r_star_upper": render(r_star_upper),
        "r_star_predicate": "r_star_upper^dimension >= 2/(eta*t)",
        "packing_base": render(base),
        "exponential_decay_gate": base < PIECE_BASE,
        "piece_count": pieces,
        "raw_touched_piece_cap_expression": "((packing_base^dimension) + 2/beta)/beta",
        "integer_touched_piece_cap": integer_touched_cap,
        "relative_volume_cap": render(relative_volume_cap),
        "attestations": raw_attestations,
        "scope": (
            "Conditional R345 construction certificate only. The attestations stand for the actual finite atomic "
            "Euclidean construction, L equal disjoint observation pieces, an R343-compliant marking for every "
            "selected touched piece, and its whole-row envelope hypotheses. This script neither constructs nor "
            "checks those geometric or measure-theoretic facts. If exponential_decay_gate is false, the returned "
            "finite cap remains valid but can be trivial. It proves no unrestricted weak-type estimate, coverage "
            "theorem, or weak-type lower bound from omitted volume."
        ),
    }, 0 if gates_passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text())
        result, exit_code = validate(payload)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"invalid input: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
