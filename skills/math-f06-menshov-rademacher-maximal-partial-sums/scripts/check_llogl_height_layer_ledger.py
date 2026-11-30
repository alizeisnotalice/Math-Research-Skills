#!/usr/bin/env python3
"""Audit a finite height-layer ledger used in the L log L Fourier assembly.

This is deliberately a *finite* accounting tool.  It checks the mass/height
normalization and the two numerical sums that Section 10.3 of the cited
source needs after the good-set estimate is supplied as an external contract.
It does not construct good sets, prove Theorem 10.1, invoke Borel--Cantelli,
or prove pointwise Fourier convergence.
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation, localcontext
from fractions import Fraction
from pathlib import Path


SOURCE_SHA256 = "9a77d41e5b9b9bebd18d958c58bbbd02facb910ede62e549b8887c877b3d6492"


def fraction(value: object, field: str) -> Fraction:
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{field} must be an integer or p/q string") from error
    raise ValueError(f"{field} must be an integer or p/q string")


def decimal_fraction(value: Fraction) -> Decimal:
    return Decimal(value.numerator) / Decimal(value.denominator)


def decimal_text(value: Decimal) -> str:
    return format(value, ".30g")


def positive_decimal(value: object, field: str) -> Decimal:
    try:
        answer = Decimal(str(value))
    except (InvalidOperation, ValueError) as error:
        raise ValueError(f"{field} must be a positive decimal") from error
    if not answer.is_finite() or answer <= 0:
        raise ValueError(f"{field} must be a positive finite decimal")
    return answer


def validate(payload: object) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    if payload.get("source_sha256") != SOURCE_SHA256:
        raise ValueError("source_sha256 must identify the scoped Fourier source")
    if payload.get("model") != "one signed nonnegative component on the unit circle":
        raise ValueError("model must be the stated one-component unit-circle ledger")
    layers = payload.get("layers")
    if not isinstance(layers, list) or not layers:
        raise ValueError("layers must be a nonempty list")
    selection = payload.get("bounded_density_selection")
    if not isinstance(selection, dict):
        raise ValueError("bounded_density_selection is required; this tool cannot supply Theorem 10.1")
    if selection.get("theorem") != "Theorem 10.1" or selection.get("good_set") != "G_rho":
        raise ValueError("bounded_density_selection must explicitly name Theorem 10.1 and G_rho")
    theorem_constant = positive_decimal(selection.get("constant"), "bounded_density_selection.constant")
    d_star = positive_decimal(selection.get("d_star"), "bounded_density_selection.d_star")

    seen: set[int] = set()
    rows: list[dict] = []
    linear_total = Decimal(0)
    entropy_total = Decimal(0)
    entropy_envelope_total = Decimal(0)
    bad_set_total = Decimal(0)
    maximal_total = Decimal(0)
    cap_verified = True
    entropy_verified = True
    all_applicable = True

    # Decimal transcendental functions give reproducible high-precision numerical
    # evidence here, not directed-interval certificates.
    with localcontext() as context:
        context.prec = 80
        for position, item in enumerate(layers):
            if not isinstance(item, dict):
                raise ValueError(f"layers[{position}] must be an object")
            j = item.get("j")
            if type(j) is not int or j < 1 or j in seen:
                raise ValueError("each layer needs a distinct integer j >= 1")
            seen.add(j)
            mass_fraction = fraction(item.get("mass"), f"layers[{position}].mass")
            if mass_fraction <= 0:
                raise ValueError("every layer mass must be positive")
            mass = decimal_fraction(mass_fraction)
            height_log = Decimal(2 * j + 1)
            log_minus_mass = max(Decimal(0), -mass.ln())
            d = height_log + log_minus_mass
            threshold = (-Decimal(2 * j)).exp()
            large_mass_case = mass >= threshold
            entropy = mass * log_minus_mass
            entropy_envelope = (Decimal(2 * j) * mass if large_mass_case else Decimal(2 * j) * threshold)
            entropy_ok = entropy <= entropy_envelope + Decimal("1e-70")
            # q_j <= exp(2j+1), so q_j/m_j <= exp(2j+1)/m_j <= exp(d_j).
            normalized_cap_ratio = (height_log.exp() / mass) / d.exp()
            cap_ok = normalized_cap_ratio <= Decimal(1) + Decimal("1e-70")
            applicable = d >= d_star
            linear = height_log * mass
            bad_set_bound = theorem_constant / (d.ln() ** 4)
            maximal_bound = theorem_constant * mass * d
            rows.append({
                "j": j,
                "mass": str(mass_fraction),
                "d_j": decimal_text(d),
                "case": "m_j >= exp(-2j)" if large_mass_case else "m_j < exp(-2j)",
                "m_j_log_minus_m_j": decimal_text(entropy),
                "source_entropy_envelope": decimal_text(entropy_envelope),
                "source_entropy_envelope_verified": entropy_ok,
                "height_charge_(2j+1)m_j": decimal_text(linear),
                "rho_cap_ratio_(exp(2j+1)/m_j)/exp(d_j)": decimal_text(normalized_cap_ratio),
                "normalized_density_cap_verified": cap_ok,
                "theorem_10_1_applicable_for_declared_d_star": applicable,
                "declared_good_set_complement_upper": decimal_text(bad_set_bound),
                "declared_good_set_maximal_integral_upper": decimal_text(maximal_bound),
            })
            linear_total += linear
            entropy_total += entropy
            entropy_envelope_total += entropy_envelope
            bad_set_total += bad_set_bound
            maximal_total += maximal_bound
            cap_verified = cap_verified and cap_ok
            entropy_verified = entropy_verified and entropy_ok
            all_applicable = all_applicable and applicable

    if not cap_verified:
        raise ValueError("a normalized density cap failed")
    if not entropy_verified:
        raise ValueError("the source two-case entropy envelope failed")
    if not all_applicable:
        raise ValueError("at least one finite layer lies below the declared d_star; omit it as an initial layer or change the contract")
    return {
        "status": "finite-ledger-accepted",
        "source_sha256": SOURCE_SHA256,
        "numerical_method": "Python Decimal, precision 80; numerical evidence only, not a directed-interval proof",
        "layers": rows,
        "finite_totals": {
            "height_charge": decimal_text(linear_total),
            "entropy_charge": decimal_text(entropy_total),
            "source_entropy_envelope": decimal_text(entropy_envelope_total),
            "sum_m_j_d_j": decimal_text(linear_total + entropy_total),
            "source_upper_for_sum_m_j_d_j": decimal_text(linear_total + entropy_envelope_total),
            "declared_good_set_complement_sum": decimal_text(bad_set_total),
            "declared_good_set_maximal_integral_sum": decimal_text(maximal_total),
        },
        "selection_contract": {
            "theorem": "Theorem 10.1",
            "constant": decimal_text(theorem_constant),
            "d_star": decimal_text(d_star),
            "meaning": "For each listed normalized density, the supplied source theorem is used only as G_rho^c <= C(log d)^-4 and integral_G_rho sup_N |S_N q| <= C m d.",
        },
        "global_claim": "not-certified-by-finite-ledger",
        "required_for_the_source_pointwise_step": [
            "an independent infinite-tail proof that the good-set-complement bounds are summable",
            "an independent infinite-tail proof that sum_j m_j d_j is finite",
            "Borel--Cantelli, Tonelli, bounded-layer convergence (Proposition 10.2), and the fixed-N termwise Fourier identity",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = validate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
