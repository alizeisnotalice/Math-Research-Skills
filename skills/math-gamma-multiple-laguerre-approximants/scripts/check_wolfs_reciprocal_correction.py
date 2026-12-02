#!/usr/bin/env python3
"""Exact finite audit of the four-term Wolfs--Van Assche reciprocal correction.

For T=p**h, this recomputes the finite type-I x=1 pair R_n=V_n/U_n and
checks J(T)=4/7*((R_T-R_(T-1))-(R_(2T)-R_(2T-1))).  It is a finite
``Fraction`` calculation, not a proof of the R108 p-adic or real estimates.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd, isqrt
from pathlib import Path
import sys

from check_wolfs_prime_digits import is_prime, mixed_pair, valuation


def display(value: Fraction | int) -> str:
    """Serialize an exact rational without losing its reduced form."""
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def order(value: Fraction | int, prime: int) -> int:
    """The p-adic order of a nonzero exact rational."""
    value = Fraction(value)
    if not value:
        raise ValueError("zero has no finite p-adic order")
    return valuation(value.numerator, prime) - valuation(value.denominator, prime)


def residue(value: Fraction | int, modulus: int) -> int:
    """Exact residue of a rational whose denominator is a unit modulo modulus."""
    value = Fraction(value)
    if gcd(value.denominator, modulus) != 1:
        raise ArithmeticError("requested residue has a non-unit denominator")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def pair(index: int) -> Fraction:
    """The reduced R_index from the existing finite mixed-Laguerre pair."""
    numerator, denominator = mixed_pair(index)
    return numerator / denominator


def parse_terms(raw: object) -> tuple[Fraction, Fraction, Fraction, Fraction] | None:
    """Read optionally supplied reduced R-terms for an independent equality check."""
    if raw is None:
        return None
    names = ("R_T", "R_T_minus_1", "R_2T", "R_2T_minus_1")
    if not isinstance(raw, dict) or set(raw) != set(names):
        raise ValueError("terms must contain exactly R_T, R_T_minus_1, R_2T, and R_2T_minus_1")
    values: list[Fraction] = []
    for name in names:
        if not isinstance(raw[name], str):
            raise ValueError(f"terms.{name} must be a rational string")
        try:
            values.append(Fraction(raw[name]))
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"terms.{name} is not a rational string") from error
    return tuple(values)  # type: ignore[return-value]


def parse(raw: object) -> tuple[int, int, tuple[Fraction, Fraction, Fraction, Fraction] | None, dict[str, object]]:
    allowed = {"p", "h", "index_budget", "terms", "expected"}
    if not isinstance(raw, dict) or not {"p", "h"} <= raw.keys() <= allowed:
        raise ValueError("input fields are p, h, optional index_budget, terms and expected")
    prime, height = raw["p"], raw["h"]
    for name, value in (("p", prime), ("h", height)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name} must be an integer")
    budget = raw.get("index_budget", 8192)
    if type(budget) is not int or budget < 1:
        raise ValueError("index_budget must be a positive integer")
    if prime < 11:
        raise ValueError("this R108 finite-audit family requires p at least 11")
    if height < 2:
        raise ValueError("this R108 finite-audit family requires h at least 2")
    if prime > isqrt(budget // 2) or height > budget.bit_length() or 2 * prime**height > budget:
        raise ValueError("the largest required index 2*p**h exceeds index_budget")
    if not is_prime(prime):
        raise ValueError("p must be prime")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return prime, height, parse_terms(raw.get("terms")), expected


def certificate(raw: object) -> dict[str, object]:
    prime, height, supplied_terms, expected = parse(raw)
    t = prime**height
    r_t, r_t_minus_1, r_2t, r_2t_minus_1 = (pair(index) for index in (t, t - 1, 2 * t, 2 * t - 1))
    if supplied_terms is not None and supplied_terms != (r_t, r_t_minus_1, r_2t, r_2t_minus_1):
        raise ArithmeticError("independently supplied R-terms disagree with the finite pair")
    first_difference = r_t - r_t_minus_1
    second_difference = r_2t - r_2t_minus_1
    correction = Fraction(4, 7) * (first_difference - second_difference)
    if 7 * correction != 4 * (first_difference - second_difference):
        raise ArithmeticError("four-term correction identity failed")
    gap = correction - Fraction(1, t)
    gap_order = order(gap, prime) if gap else None
    corrected = r_t - Fraction(5, 2) * correction
    corrected_denominator_order = valuation(corrected.denominator, prime)
    modulus = prime**3
    scaled_correction = t * correction
    scaled_residue = (
        residue(scaled_correction, modulus)
        if gcd(scaled_correction.denominator, modulus) == 1 else None
    )
    result: dict[str, object] = {
        "status": "accepted",
        "scope": (
            "Exact finite Fraction audit of the four displayed R-indices. It verifies only this supplied "
            "prime-power instance; it does not prove the R108 all-height p-adic theorem, the real-place "
            "estimate, or irrationality of gamma."
        ),
        "p": prime,
        "h": height,
        "T": t,
        "indices": [t - 1, t, 2 * t - 1, 2 * t],
        "independently_supplied_terms_checked": supplied_terms is not None,
        "four_term_identity": "7*J(T)=4*((R_T-R_(T-1))-(R_(2T)-R_(2T-1)))",
        "J": display(correction),
        "corrected_R": display(corrected),
        "J_minus_reciprocal_order": gap_order,
        "J_minus_reciprocal_p_integral": gap_order is None or gap_order >= 0,
        "corrected_denominator_valuation": corrected_denominator_order,
        "corrected_denominator_p_coprime": corrected_denominator_order == 0,
        "T_times_J_mod_p_cubed": scaled_residue,
        "J_numerator_digits": len(str(correction.numerator)),
        "J_denominator_digits": len(str(correction.denominator)),
        "theorem_boundary": (
            "R108 records an all p>=11, h>=2 congruence and a separate real estimate. This finite replay "
            "checks neither derivation beyond the submitted instance."
        ),
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, object]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certificate(json.loads((examples / "wolfs-reciprocal-correction-p11-h2.json").read_text(encoding="utf-8")))
    rejected = 0
    for name in ("wolfs-reciprocal-correction-rejected-composite.json", "wolfs-reciprocal-correction-rejected-height.json"):
        try:
            certificate(json.loads((examples / name).read_text(encoding="utf-8")))
        except ValueError:
            rejected += 1
    return {
        "status": "self-test",
        "accepted_T": accepted["T"],
        "rejected_inputs": rejected,
        "all_checks_passed": rejected == 2 and accepted["J_minus_reciprocal_p_integral"] and accepted["corrected_denominator_p_coprime"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = self_test() if arguments.self_test else certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0 if not arguments.self_test or result["all_checks_passed"] else 1
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
