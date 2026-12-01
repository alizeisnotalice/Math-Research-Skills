#!/usr/bin/env python3
"""Certify finite denominator exclusions from two log-free G--S forms.

Each displayed polynomial is enclosed with the signed Gregory routine.  Its
log-free Guillera--Sondow identity is then independently cleared to a
primitive form A*gamma+B.  A nonzero primitive form excludes denominators q
with q*|A*gamma+B|<1; two forms with nonzero determinant guarantee that at
least one of them is nonzero.  This is a finite-candidate certificate only.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd, lcm
import json
from pathlib import Path
import sys
from typing import Any

from compile_guillera_sondow_log_kernel import decompile_power, gamma_form, log_coefficients
from brent_mcmillan_interval import gamma_interval
from guillera_sondow_positive_kernel import original_linear_form
from guillera_sondow_signed_gregory import certificate as signed_certificate


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: str) -> Q:
    return Q(value)


def floor_fraction(value: Q) -> int:
    if value < 0:
        raise ArithmeticError("a denominator bound cannot be negative")
    return value.numerator // value.denominator


def parse_form(raw: Any, index: int) -> dict[str, Any]:
    if not isinstance(raw, dict) or set(raw) != {"basis", "coefficients", "gregory_terms"}:
        raise ValueError(f"forms[{index}] must have exactly basis, coefficients, and gregory_terms")
    # The signed routine performs the type/rational checks.  Keeping a narrow
    # wrapper schema avoids silently ignoring a proposed scale or assertion.
    return dict(raw)


def primitive_clear(c: Q, h: Q) -> tuple[int, int, Q, int]:
    """Return primitive A,B, positive scale s, and independent clearing D."""
    if not c and not h:
        return 0, 0, Q(1), 1
    denominator = lcm(c.denominator, h.denominator)
    a, b = int(denominator * c), int(denominator * h)
    common = gcd(abs(a), abs(b))
    if common == 0:
        raise ArithmeticError("nonzero rational form cleared to the zero integer pair")
    return a // common, b // common, Q(denominator, common), denominator


def primitive_record(raw: dict[str, Any], index: int,
                     brent_interval: tuple[Q, Q] | None) -> dict[str, Any]:
    signed_raw = dict(parse_form(raw, index))
    signed_raw["require_original_log_cancellation"] = True
    signed = signed_certificate(signed_raw)
    if signed["status"] == "zero-polynomial":
        return {
            "index": index,
            "classification": "zero-polynomial",
            "source_checks": {"original_log_terms_cancel": True},
            "primitive_form": {"A": "0", "B": "0"},
            "denominator_exclusion_available": False,
            "diagnostic": "the zero polynomial supplies no affine form",
        }
    if not signed.get("original_log_cancellation_requirement_met"):
        raise ArithmeticError(f"forms[{index}] retained a logarithm")

    power = [rational(value) for value in signed["power_coefficients"]]
    residual = log_coefficients(power)
    coordinates, reconstruction = decompile_power(power)
    if residual or reconstruction != power:
        raise ArithmeticError(f"forms[{index}] failed independent finite log-kernel replay")
    c, h, logs = original_linear_form(power)
    if logs or text(c) != signed["gamma_coefficient"] or text(h) != signed["harmonic_rational_shift"]:
        raise ArithmeticError(f"forms[{index}] disagrees with the original linear-form replay")
    compiler_form = gamma_form(power)
    if Q(compiler_form["gamma_coefficient"]) != c or Q(compiler_form["harmonic_rational_shift"]) != h:
        raise ArithmeticError(f"forms[{index}] disagrees with the log-kernel compiler replay")

    a, b, scale, denominator = primitive_clear(c, h)
    lower, upper = (rational(value) for value in signed["strict_integral_interval"])
    primitive_lower, primitive_upper = scale * lower, scale * upper
    if primitive_lower >= primitive_upper:
        raise ArithmeticError("positive primitive scale reversed a strict interval")

    base: dict[str, Any] = {
        "index": index,
        "input_basis": signed["basis"],
        "input_coefficients": signed["input_coefficients"],
        "power_coefficients": signed["power_coefficients"],
        "gregory_terms": signed["gregory_terms"],
        "strict_integral_interval": signed["strict_integral_interval"],
        "gamma_coefficient": text(c),
        "harmonic_rational_shift": text(h),
        "independent_clearing_denominator": str(denominator),
        "primitive_scale": text(scale),
        "primitive_form": {"A": str(a), "B": str(b), "expression": f"{a}*gamma {'+' if b >= 0 else '-'} {abs(b)}"},
        "signed_gregory_strict_primitive_form_interval": [text(primitive_lower), text(primitive_upper)],
        "source_checks": {
            "original_log_terms_cancel": True,
            "triangular_log_kernel_reconstruction_matches": True,
            "kernel_coordinates": {str(key): text(value) for key, value in sorted(coordinates.items())},
            "independent_original_linear_form_matches": True,
        },
    }
    # gamma_interval returns a closed exact enclosure.  Widen its affine image
    # by one enclosure width before intersecting, thereby retaining the strict
    # inequalities required by the integer-zero argument without accepting an
    # arbitrary caller-supplied interval.
    if a and brent_interval is not None:
        gamma_lower, gamma_upper = brent_interval
        affine_endpoints = (a * gamma_lower + b, a * gamma_upper + b)
        affine_lower, affine_upper = min(affine_endpoints), max(affine_endpoints)
        strict_margin = abs(a) * (gamma_upper - gamma_lower)
        if strict_margin <= 0:
            raise ArithmeticError("Brent--McMillan enclosure did not have positive width")
        brent_lower, brent_upper = affine_lower - strict_margin, affine_upper + strict_margin
        primitive_lower, primitive_upper = max(primitive_lower, brent_lower), min(primitive_upper, brent_upper)
        if primitive_lower >= primitive_upper:
            raise ArithmeticError("the signed and Brent--McMillan enclosures have empty intersection")
        base["brent_mcmillan_intersection"] = {
            "gamma_closed_interval": [text(gamma_lower), text(gamma_upper)],
            "strictified_affine_interval": [text(brent_lower), text(brent_upper)],
            "strict_margin": text(strict_margin),
        }
    absolute_upper = max(abs(primitive_lower), abs(primitive_upper))
    if not absolute_upper:
        raise ArithmeticError("a nonzero polynomial had a degenerate strict absolute bound")
    base["strict_primitive_form_interval"] = [text(primitive_lower), text(primitive_upper)]
    base["strict_absolute_upper"] = text(absolute_upper)

    if not a and not b:
        base.update({
            "classification": "zero-affine-form",
            "denominator_exclusion_available": False,
            "diagnostic": "the exact integral is zero, so this form cannot exclude rational denominators",
        })
    elif not a:
        if not (primitive_lower < b < primitive_upper):
            raise ArithmeticError("constant affine identity is outside its strict Gregory enclosure")
        base.update({
            "classification": "nonzero-constant-form",
            "denominator_exclusion_available": False,
            "diagnostic": "a nonzero constant validates the enclosure but contains no gamma denominator information",
        })
    else:
        certified_nonzero = primitive_lower >= 0 or primitive_upper <= 0
        base.update({
            "classification": "primitive-gamma-form",
            "integer_form_nonzero_certified": certified_nonzero,
            "denominator_exclusion_available": certified_nonzero,
        })
        if certified_nonzero:
            base["individual_excluded_denominator_Q"] = str(floor_fraction(Q(1, 1) / absolute_upper))
        else:
            base["diagnostic"] = "the individual strict interval contains zero; use a nonzero determinant pair or improve its enclosure"
    return base


def joint_certificate(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict) or set(raw) not in ({"forms"}, {"forms", "brent_mcmillan_n"}):
        raise ValueError("input must have exactly forms, with optional brent_mcmillan_n")
    forms = raw["forms"]
    if not isinstance(forms, list) or len(forms) != 2:
        raise ValueError("forms must be a list of exactly two polynomials")
    brent_n = raw.get("brent_mcmillan_n")
    if brent_n is not None and (type(brent_n) is not int or brent_n < 138):
        raise ValueError("brent_mcmillan_n must be an integer at least 138")
    brent_interval = gamma_interval(brent_n) if brent_n is not None else None
    records = [primitive_record(value, index + 1, brent_interval) for index, value in enumerate(forms)]
    gamma_forms = [record for record in records if record["classification"] == "primitive-gamma-form"]
    exclusions: list[dict[str, str]] = []
    for record in gamma_forms:
        if record["integer_form_nonzero_certified"]:
            exclusions.append({"method": f"form-{record['index']}-sign", "Q": record["individual_excluded_denominator_Q"]})

    pair: dict[str, Any] = {"gamma_affine_rank": 0 if not gamma_forms else 1}
    if len(gamma_forms) == 2:
        first, second = gamma_forms
        a1, b1 = int(first["primitive_form"]["A"]), int(first["primitive_form"]["B"])
        a2, b2 = int(second["primitive_form"]["A"]), int(second["primitive_form"]["B"])
        determinant = a1 * b2 - a2 * b1
        pair["determinant"] = str(determinant)
        if determinant:
            pair["gamma_affine_rank"] = 2
            e1, e2 = rational(first["strict_absolute_upper"]), rational(second["strict_absolute_upper"])
            joint_q = floor_fraction(min(Q(1, 1) / e1, Q(1, 1) / e2))
            pair.update({
                "classification": "rank-two",
                "both_forms_cannot_vanish": True,
                "joint_excluded_denominator_Q": str(joint_q),
                "argument": "if q<=Q then q(A_i*gamma+B_i) are integers of absolute value <1, hence both vanish, contradicting the nonzero determinant",
            })
            exclusions.append({"method": "rank-two-pair", "Q": str(joint_q)})
        else:
            pair.update({
                "classification": "rank-one",
                "both_forms_may_vanish_at_the_same_rational_value": True,
                "diagnostic": "the determinant is zero, so the pair alone supplies no nonvanishing gate",
            })
    else:
        pair.update({
            "classification": "rank-at-most-one",
            "diagnostic": "fewer than two gamma-affine forms survived; zero and constant forms never create a pair exclusion",
        })

    largest = max((int(item["Q"]) for item in exclusions), default=0)
    result = {
        "status": "finite-joint-denominator-certificate",
        "forms": records,
        "pair": pair,
        "largest_provably_excluded_denominator_Q": str(largest),
        "excluded_denominator_claim": "Under the hypothesis gamma=u/q in lowest terms with q>0, every q<=Q is excluded by the listed finite strict bounds.",
        "exclusion_witnesses": exclusions,
        "claim_scope": "exact finite Guillera--Sondow/Gregory calculation only; it neither proves gamma irrational nor supplies an infinite nonzero shrinking family",
    }
    if brent_n is not None:
        result["certified_gamma_enclosure"] = {
            "method": "Brent--McMillan B3 exact-rational enclosure",
            "n": brent_n,
            "closed_interval": [text(brent_interval[0]), text(brent_interval[1])],
            "use": "intersected only after each form passed the exact log-free replay",
        }
    return result


def self_test() -> dict[str, Any]:
    # Both are combinations of b_1=1 and b_4=t^3-2t.  Their determinant is
    # -3, so no simultaneous zero is possible; the B3 enclosure makes the
    # finite denominator cutoff nontrivial without changing either identity.
    result = joint_certificate({"forms": [
        {"basis": "power", "coefficients": ["-64", "180", "0", "-90"], "gregory_terms": 24},
        {"basis": "power", "coefficients": ["-973", "2736", "0", "-1368"], "gregory_terms": 24},
    ], "brent_mcmillan_n": 138})
    return {
        "status": "self-test",
        "rank_two": result["pair"]["classification"] == "rank-two",
        "determinant": result["pair"].get("determinant"),
        "joint_Q": result["pair"].get("joint_excluded_denominator_Q"),
        "largest_Q": result["largest_provably_excluded_denominator_Q"],
        "all_checks_passed": result["pair"]["classification"] == "rank-two"
                             and result["pair"].get("joint_excluded_denominator_Q") == "131"
                             and int(result["largest_provably_excluded_denominator_Q"]) >= 5329,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        raw = json.loads(args.input.read_text(encoding="utf-8")) if args.input else None
        result = self_test() if args.self_test else joint_certificate(raw)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result.get("all_checks_passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
