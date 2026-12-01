#!/usr/bin/env python3
"""Exact finite audit for a Wolfs--Van Assche prime-power local translate.

For n = a*p**h + r this program recomputes the published type-I x=1 finite
sum, separates its k<T tail from the r+1 term head, and reports p-adic data
for the fixed-r local-translate experiment.  It is not an asymptotic proof.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import cache
import json
from math import comb, factorial
from pathlib import Path
import sys

from check_wolfs_prime_digits import harmonic, is_prime, mixed_pair, valuation


def display(value: Fraction | int) -> str:
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def order(value: Fraction | int, prime: int) -> int:
    """Return the p-adic order of a nonzero rational number."""
    value = Fraction(value)
    if not value:
        raise ValueError("zero has no finite p-adic order")
    return valuation(value.numerator, prime) - valuation(value.denominator, prime)


@cache
def harmonic2(index: int) -> Fraction:
    if index < 0:
        raise ValueError("harmonic index must be nonnegative")
    return sum((Fraction(1, term * term) for term in range(1, index + 1)), Fraction())


def weights(index: int) -> tuple[int, ...]:
    """Integer coefficients of the finite mixed type-I sum, indexed by k."""
    result: list[int] = []
    weight = factorial(index)
    for degree in range(index + 1):
        result.append(weight)
        if degree < index:
            weight, remainder = divmod(
                weight * (index - degree) ** 2 * (index + degree + 1),
                (degree + 1) ** 4,
            )
            if remainder:
                raise ArithmeticError("mixed-Laguerre weight recurrence lost integrality")
    return tuple(result)


def coefficient(index: int, degree: int) -> Fraction:
    """The harmonic factor multiplying the degree-th finite-sum weight."""
    return 4 * harmonic(degree) - 2 * harmonic(index - degree) - harmonic(index + degree)


def lambda_value(index: int) -> Fraction:
    return 4 * harmonic(index) - harmonic(2 * index)


def slope(offset: int) -> Fraction:
    """Exact rho_r from the first-order fixed-offset head expansion."""
    v, u = mixed_pair(offset)
    base = v / u
    result = Fraction()
    for degree in range(offset + 1):
        weight = (factorial(offset) // factorial(degree)) * comb(offset, degree) ** 2 * comb(offset + degree, degree)
        g_value = coefficient(offset, degree)
        logarithmic_derivative = 2 * harmonic(offset) - 4 * harmonic(degree) + 2 * harmonic(offset + degree)
        g_derivative = -4 * harmonic2(degree) + 2 * harmonic2(offset + degree)
        result += weight * (g_derivative + logarithmic_derivative * (g_value - base))
    return result / u


def standard_prediction(prime: int, lead: int, height: int) -> int | None:
    """R104's stated a=1 eventual denominator formula, never a finite theorem."""
    if lead != 1:
        return None
    if prime == 2:
        return height + 1
    if prime == 5:
        return height - 1
    if prime >= 7:
        return height
    return None


def parse(raw: object) -> tuple[int, int, int, int, dict[str, object]]:
    permitted = {"p", "a", "r", "h", "expected"}
    required = {"p", "a", "r", "h"}
    if not isinstance(raw, dict) or not required <= raw.keys() <= permitted:
        raise ValueError("input fields are p, a, r, h, and optional expected")
    prime, lead, offset, height = (raw[key] for key in ("p", "a", "r", "h"))
    for name, value in (("p", prime), ("a", lead), ("r", offset), ("h", height)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name} must be an integer")
    if not is_prime(prime):
        raise ValueError("p must be prime")
    if not 1 <= lead < prime:
        raise ValueError("a must satisfy 1 <= a < p")
    if offset < 0:
        raise ValueError("r must be nonnegative")
    if height < 1:
        raise ValueError("h must be at least one")
    if lead * prime**height + offset > 512:
        raise ValueError("finite audit cap exceeded: a*p**h + r must be at most 512")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return prime, lead, offset, height, expected


def certificate(raw: object) -> dict[str, object]:
    prime, lead, offset, height, expected = parse(raw)
    translate = lead * prime**height
    index = translate + offset
    finite_weights = weights(index)
    v, u = mixed_pair(index)
    if u != sum(finite_weights):
        raise ArithmeticError("finite denominator sum disagrees with mixed_pair")
    head_u = sum(finite_weights[translate:])
    tail_u = sum(finite_weights[:translate])
    head_v = sum(
        (finite_weights[degree] * coefficient(index, degree) for degree in range(translate, index + 1)),
        Fraction(),
    )
    tail_v = v - head_v
    if head_u + tail_u != u or head_v + tail_v != v:
        raise ArithmeticError("head-tail decomposition disagrees with finite sum")
    current = v / u
    rho = slope(offset)
    constant_error = current - lambda_value(translate) - Fraction(*mixed_pair(offset))
    linear_error = constant_error - translate * rho
    predicted = standard_prediction(prime, lead, height)
    actual_denominator_order = valuation(current.denominator, prime)
    result: dict[str, object] = {
        "status": "accepted",
        "scope": (
            "Exact finite fixed-r check for a Wolfs--Van Assche type-I x=1 local translate. "
            "It certifies the displayed finite sums only; it does not prove a uniform tail bound, "
            "an eventual threshold, or a claim about gamma."
        ),
        "p": prime,
        "a": lead,
        "r": offset,
        "h": height,
        "T": translate,
        "n": index,
        "head_terms": offset + 1,
        "tail_terms": translate,
        "tail_U_min_term_valuation": min(valuation(value, prime) for value in finite_weights[:translate]),
        "head_U_over_binomial_2T_T": display(Fraction(head_u, comb(2 * translate, translate))),
        "head_shifted_V_over_binomial_2T_T": display(
            Fraction(head_v - lambda_value(translate) * head_u, comb(2 * translate, translate))
        ),
        "reduced_denominator_valuation": actual_denominator_order,
        "rho_r": display(rho),
        "constant_error_order": order(constant_error, prime),
        "linear_error_order": order(linear_error, prime),
        "standard_eventual_formula_at_h": predicted,
        "matches_standard_formula_at_sample": None if predicted is None else actual_denominator_order == predicted,
        "finite_status": (
            "outside_stated_standard_family" if predicted is None else
            "matches_at_sample" if actual_denominator_order == predicted else
            "early_exception_before_unspecified_threshold"
        ),
        "asymptotic_prerequisites": (
            "For fixed r, the R104 local statement additionally needs the p-adic tail estimate. "
            "The denominator formula also needs a nonzero p-adic limit L_(p,a) and a sufficiently-large "
            "height depending on r. This finite run establishes none of those prerequisites."
        ),
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, object]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    names = ("wolfs-local-translate-late-p2.json", "wolfs-local-translate-early-p2-r3.json", "wolfs-local-translate-p5.json")
    cases = [certificate(json.loads((examples / name).read_text(encoding="utf-8"))) for name in names]
    rejected = 0
    try:
        certificate(json.loads((examples / "wolfs-local-translate-rejected.json").read_text(encoding="utf-8")))
    except ValueError:
        rejected += 1
    return {
        "status": "self-test",
        "finite_statuses": [case["finite_status"] for case in cases],
        "rejected_inputs": rejected,
        "all_checks_passed": rejected == 1 and [case["finite_status"] for case in cases] == [
            "matches_at_sample", "early_exception_before_unspecified_threshold", "matches_at_sample"
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        result = self_test() if arguments.self_test else certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0 if not arguments.self_test or result["all_checks_passed"] else 1
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
