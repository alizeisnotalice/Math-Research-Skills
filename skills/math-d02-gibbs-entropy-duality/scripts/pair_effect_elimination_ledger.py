#!/usr/bin/env python3
"""Certify the finite error ledger in PEPS Lemma 5.1.

The input uses exact rational strings.  The sample count must be a perfect
square, so the source bound r * sum(|c_xi|) / sqrt(m) is reported exactly.
This program checks only that numerical ledger; it does not construct a PEPS,
prepare pair states, or verify that supplied maps are contractions.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


def rational(value: object, field: str) -> Fraction:
    if not isinstance(value, (str, int)):
        raise ValueError(f"{field} entries must be exact rational strings or integers")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational in {field}: {value!r}") from exc


def ledger(payload: dict[str, object]) -> dict[str, object]:
    coefficients = payload.get("coefficients")
    if not isinstance(coefficients, list) or not coefficients:
        raise ValueError("coefficients must be a nonempty list")
    effects = payload.get("pair_effects_per_monomial")
    sample_count = payload.get("sample_count")
    monomials = payload.get("original_monomial_count")
    if not isinstance(effects, int) or effects < 0:
        raise ValueError("pair_effects_per_monomial must be a nonnegative integer")
    if not isinstance(sample_count, int) or sample_count < 1:
        raise ValueError("sample_count must be a positive integer")
    if not isinstance(monomials, int) or monomials < 1:
        raise ValueError("original_monomial_count must be a positive integer")
    root = isqrt(sample_count)
    if root * root != sample_count:
        raise ValueError("sample_count must be a perfect square for an exact rational certificate")
    l1 = sum(abs(rational(value, "coefficients")) for value in coefficients)
    error_bound = Fraction(effects, root) * l1
    result: dict[str, object] = {
        "claim_scope": "finite Lemma 5.1 ledger only; contraction, normalized-pair, and common-garbage premises are caller obligations; no PEPS or area-law conclusion",
        "coefficient_l1": str(l1),
        "pair_effects_per_monomial": effects,
        "sample_count_m": sample_count,
        "sqrt_m": root,
        "operator_norm_error_upper_bound": str(error_bound),
        "expanded_monomials_upper_bound": monomials * sample_count**effects,
        "coefficient_l1_unchanged_by_permutation_average": str(l1),
        "source_formula": "||G_tilde_m - G tensor |Gamma_m>|| <= r/sqrt(m) * sum_xi |c_xi|",
    }
    target = payload.get("target_error")
    if target is not None:
        target_fraction = rational(target, "target_error")
        if target_fraction < 0:
            raise ValueError("target_error must be nonnegative")
        result["target_error"] = str(target_fraction)
        result["target_met"] = error_bound <= target_fraction
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="JSON exact finite-gate ledger")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("top-level JSON value must be an object")
        print(json.dumps(ledger(payload), ensure_ascii=False, indent=2))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
