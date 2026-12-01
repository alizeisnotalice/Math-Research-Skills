#!/usr/bin/env python3
"""Certify finite log-cancelled Euler--Maclaurin linear forms in gamma.

Each input term supplies a positive integer ``n``, an integer coefficient
``c``, and its own finite Euler--Maclaurin truncation order.  This program
first factors every n exactly and accepts a log cancellation only when

    sum_i c_i v_p(n_i) = 0

for every prime p occurring in the input.  Thus it does not replace an exact
logarithmic identity by a floating-point comparison.  It then combines strict
rational enclosures for gamma + log(n_i), with signs handled by interval
arithmetic, and isolates gamma if C = sum_i c_i is nonzero.

By default the output rational p/q is the reduced weighted sum of the exact
selected-order truncation values.  This is deliberately separate from the
signed endpoint used to enclose gamma.  Explicit interval-endpoint candidates
are also available.  The resulting intervals for p/q-gamma and q*gamma-p are
exact finite certificates only.  They are not an asymptotic estimate or an
irrationality proof.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

from harmonic_scale_euler_maclaurin import gamma_plus_log_truncation, harmonic_log_gamma_enclosure


def show(value: Fraction) -> str:
    """Render an exact rational in the compact form used by JSON receipts."""

    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def factor_positive(value: int) -> dict[int, int]:
    """Return the exact prime-valuation map of a positive integer."""

    if value < 1:
        raise ValueError("scale n must be a positive integer")
    remaining = value
    divisor = 2
    factors: dict[int, int] = {}
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            remaining //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if remaining > 1:
        factors[remaining] = factors.get(remaining, 0) + 1
    return factors


def parsed_terms(document: dict[str, Any]) -> list[tuple[int, int, int]]:
    raw_terms = document.get("terms")
    if not isinstance(raw_terms, list) or not raw_terms:
        raise ValueError("input requires a non-empty terms list")
    result: list[tuple[int, int, int]] = []
    for index, raw in enumerate(raw_terms):
        if not isinstance(raw, dict):
            raise ValueError(f"terms[{index}] must be an object")
        if set(raw) != {"n", "c", "order"}:
            raise ValueError(f"terms[{index}] must have exactly n, c, order")
        n, c, order = raw["n"], raw["c"], raw["order"]
        if not all(isinstance(item, int) and not isinstance(item, bool) for item in (n, c, order)):
            raise ValueError(f"terms[{index}] fields n, c, order must be integers")
        if n < 1 or order < 0:
            raise ValueError(f"terms[{index}] requires n >= 1 and order >= 0")
        result.append((n, c, order))
    return result


def valuation_balance(terms: list[tuple[int, int, int]]) -> dict[int, int]:
    balance: dict[int, int] = {}
    for n, coefficient, _ in terms:
        for prime, exponent in factor_positive(n).items():
            balance[prime] = balance.get(prime, 0) + coefficient * exponent
    return {prime: exponent for prime, exponent in balance.items() if exponent}


def gamma_interval_from_terms(
    terms: list[tuple[int, int, int]],
) -> tuple[Fraction, Fraction, Fraction, list[dict[str, Any]], int]:
    """Return strict rational bounds for gamma after exact log cancellation."""

    imbalance = valuation_balance(terms)
    if imbalance:
        rendered = ", ".join(f"v_{prime}={exponent}" for prime, exponent in sorted(imbalance.items()))
        raise ValueError(f"log cancellation failed: {rendered}")
    coefficient_sum = sum(coefficient for _, coefficient, _ in terms)
    if coefficient_sum == 0:
        raise ValueError("sum of coefficients is zero, so the finite combination does not isolate gamma")

    lower_sum = Fraction()
    upper_sum = Fraction()
    truncation_sum = Fraction()
    audit: list[dict[str, Any]] = []
    for n, coefficient, order in terms:
        enclosed = harmonic_log_gamma_enclosure(n, order)
        if not isinstance(enclosed, dict):
            raise RuntimeError("Euler--Maclaurin enclosure API must return a dictionary")
        lower, upper = enclosed.get("lower"), enclosed.get("upper")
        if not isinstance(lower, Fraction) or not isinstance(upper, Fraction) or lower >= upper:
            raise RuntimeError("Euler--Maclaurin API returned an invalid strict rational interval")
        finite_value = gamma_plus_log_truncation(n, order)
        if not isinstance(finite_value, Fraction) or not lower <= finite_value <= upper:
            raise RuntimeError("Euler--Maclaurin API returned a truncation outside its enclosure")
        if coefficient >= 0:
            lower_sum += coefficient * lower
            upper_sum += coefficient * upper
        else:
            lower_sum += coefficient * upper
            upper_sum += coefficient * lower
        truncation_sum += coefficient * finite_value
        audit.append({
            "n": n,
            "c": coefficient,
            "order": order,
            "gamma_plus_log_lower": show(lower),
            "gamma_plus_log_upper": show(upper),
            "selected_truncation": show(finite_value),
        })

    if coefficient_sum > 0:
        lower, upper = lower_sum / coefficient_sum, upper_sum / coefficient_sum
    else:
        lower, upper = upper_sum / coefficient_sum, lower_sum / coefficient_sum
    if lower >= upper:
        raise RuntimeError("internal interval ordering failure")
    return lower, upper, truncation_sum / coefficient_sum, audit, coefficient_sum


def certificate(document: dict[str, Any]) -> dict[str, Any]:
    terms = parsed_terms(document)
    candidate = document.get("candidate", "truncations")
    if candidate not in {"truncations", "interval-lower", "interval-upper"}:
        raise ValueError("candidate must be truncations, interval-lower, or interval-upper")
    lower, upper, truncation_value, audit, coefficient_sum = gamma_interval_from_terms(terms)
    rational = {"truncations": truncation_value, "interval-lower": lower, "interval-upper": upper}[candidate]
    # Fraction guarantees that these are the actual reduced p and q, rather
    # than a denominator inherited from a common, nonminimal calculation.
    p, q = rational.numerator, rational.denominator
    delta_lower, delta_upper = rational - upper, rational - lower
    form_lower, form_upper = q * lower - p, q * upper - p
    return {
        "schema": "wave33-log-cancelled-em-linear-form-v1",
        "terms": audit,
        "log_cancellation": {
            "method": "exact-prime-valuations",
            "prime_valuation_sums": {str(prime): 0 for prime in sorted({p for n, _, _ in terms for p in factor_positive(n)})},
            "verified": True,
        },
        "coefficient_sum": coefficient_sum,
        "gamma_interval": {"lower": show(lower), "upper": show(upper), "strict": True},
        "rational_candidate": {
            "selection": candidate,
            "p": p,
            "q": q,
            "value": show(rational),
            "reduced": True,
            "meaning": (
                "weighted selected-order truncations" if candidate == "truncations"
                else "signed interval endpoint; not the weighted selected-order truncation"
            ),
        },
        "p_over_q_minus_gamma": {"lower": show(delta_lower), "upper": show(delta_upper), "strict": True},
        "q_gamma_minus_p": {"lower": show(form_lower), "upper": show(form_upper), "strict": True},
        "scope": (
            "finite exact prime-valuation log cancellation plus finite Euler--Maclaurin enclosures; "
            "not an asymptotic assertion and not a proof of irrationality or nonvanishing"
        ),
    }


def self_test() -> None:
    # The scales have 2 log(2)-log(4)=0, with deliberately mixed orders.
    good = certificate({"terms": [{"n": 2, "c": 2, "order": 0}, {"n": 4, "c": -1, "order": 2}]})
    if good["coefficient_sum"] != 1 or not good["log_cancellation"]["verified"]:
        raise AssertionError("mixed-order exact log-cancellation example was not accepted")
    if good["rational_candidate"]["selection"] != "truncations":
        raise AssertionError("truncations must be the default rational candidate")
    if Fraction(good["rational_candidate"]["p"], good["rational_candidate"]["q"]) != Fraction(good["rational_candidate"]["value"]):
        raise AssertionError("reported p/q is not the reduced endpoint")
    negative_sum = certificate({"terms": [{"n": 2, "c": -2, "order": 1}, {"n": 4, "c": 1, "order": 0}]})
    if negative_sum["coefficient_sum"] != -1:
        raise AssertionError("negative coefficient sum was not normalized safely")
    if Fraction(negative_sum["gamma_interval"]["lower"]) >= Fraction(negative_sum["gamma_interval"]["upper"]):
        raise AssertionError("negative coefficient-sum interval was not reversed correctly")
    endpoint = certificate({
        "candidate": "interval-upper",
        "terms": [{"n": 2, "c": 2, "order": 0}, {"n": 4, "c": -1, "order": 2}],
    })
    if endpoint["rational_candidate"]["selection"] != "interval-upper":
        raise AssertionError("explicit interval endpoint candidate was not retained")
    try:
        gamma_interval_from_terms([(2, 1, 0), (3, -1, 1)])
    except ValueError as error:
        if "log cancellation failed" not in str(error):
            raise
    else:
        raise AssertionError("nonzero prime valuation balance must be rejected")
    try:
        gamma_interval_from_terms([(2, 1, 0), (2, -1, 1)])
    except ValueError as error:
        if "sum of coefficients is zero" not in str(error):
            raise
    else:
        raise AssertionError("zero coefficient sum must be rejected")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="JSON input with terms and optional candidate")
    parser.add_argument("--self-test", action="store_true", help="run exact positive and rejection checks")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print(json.dumps({"self_test": "passed", "arithmetic": "exact Fraction and prime valuations"}, sort_keys=True))
    if args.input is not None:
        try:
            document = json.loads(args.input.read_text(encoding="utf-8"))
            if not isinstance(document, dict):
                raise ValueError("top-level JSON must be an object")
            print(json.dumps(certificate(document), ensure_ascii=False, sort_keys=True))
        except (OSError, json.JSONDecodeError, ValueError, RuntimeError) as error:
            parser.error(str(error))
    elif not args.self_test:
        parser.error("provide --input or --self-test")


if __name__ == "__main__":
    main()
