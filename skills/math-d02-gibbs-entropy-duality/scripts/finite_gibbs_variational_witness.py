#!/usr/bin/env python3
"""Evaluate a finite Gibbs variational identity with decimal arithmetic.

This is a numerical witness, not an interval certificate: logarithms and
exponentials are evaluated by ``decimal`` at the requested precision.
"""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, InvalidOperation, getcontext
from pathlib import Path


def as_probability_vector(raw: object, name: str) -> list[Decimal]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{name} must be a nonempty JSON list")
    try:
        values = [Decimal(str(item)) for item in raw]
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{name} must contain decimal numbers") from exc
    if any(value < 0 for value in values) or sum(values) != Decimal(1):
        raise ValueError(f"{name} must be nonnegative and sum exactly to 1")
    return values


def entropy(p: list[Decimal], q: list[Decimal]) -> Decimal:
    total = Decimal(0)
    for p_i, q_i in zip(p, q, strict=True):
        if p_i:
            total += p_i * (p_i.ln() - q_i.ln())
    return total


def witness(payload: dict[str, object], digits: int) -> dict[str, object]:
    getcontext().prec = digits
    q = as_probability_vector(payload.get("reference"), "reference")
    r = as_probability_vector(payload.get("candidate"), "candidate")
    raw_energy = payload.get("energy")
    if not isinstance(raw_energy, list) or len(raw_energy) != len(q):
        raise ValueError("energy must have the same nonzero length as reference")
    try:
        energy = [Decimal(str(item)) for item in raw_energy]
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("energy must contain decimal numbers") from exc
    if len(r) != len(q) or any(q_i <= 0 for q_i in q):
        raise ValueError("candidate must match reference length and reference entries must be positive")

    unnormalized = [q_i * value.exp() for q_i, value in zip(q, energy, strict=True)]
    partition = sum(unnormalized)
    log_partition = partition.ln()
    gibbs = [value / partition for value in unnormalized]
    expected_energy = sum(p_i * value for p_i, value in zip(r, energy, strict=True))
    kl_reference = entropy(r, q)
    kl_gibbs = entropy(r, gibbs)
    objective = expected_energy - kl_reference
    gap = log_partition - objective
    residual = gap - kl_gibbs

    return {
        "claim_scope": "finite-state numerical witness only; no thermodynamic-limit conclusion",
        "precision_decimal_digits": digits,
        "reference": [str(value) for value in q],
        "energy": [str(value) for value in energy],
        "candidate": [str(value) for value in r],
        "partition": str(partition),
        "log_partition": str(log_partition),
        "gibbs": [str(value) for value in gibbs],
        "candidate_expected_energy": str(expected_energy),
        "candidate_kl_to_reference": str(kl_reference),
        "candidate_dual_objective": str(objective),
        "candidate_dual_gap": str(gap),
        "candidate_kl_to_gibbs": str(kl_gibbs),
        "identity_residual_gap_minus_kl": str(residual),
        "checked_identity": "log Z - (E_R[H] - D(R||Q)) = D(R||Q_H)",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="JSON finite-state instance")
    parser.add_argument("--digits", type=int, default=70, help="decimal working precision (>= 30)")
    args = parser.parse_args()
    if args.digits < 30:
        parser.error("--digits must be at least 30")
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("top-level JSON value must be an object")
        print(json.dumps(witness(payload, args.digits), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
