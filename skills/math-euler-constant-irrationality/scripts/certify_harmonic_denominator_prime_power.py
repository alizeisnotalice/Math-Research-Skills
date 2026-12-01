#!/usr/bin/env python3
"""Detect the leading p-power denominator of a finite harmonic shift exactly.

For integer coefficients c_k of P(t)=sum c_k t^k, this program studies
B=-sum c_k H_k.  Its default path is a modular-only leading-residue test at the
largest p-power not exceeding deg(P), without constructing B as a Fraction.
Use higher modular precision to resolve cancellations of the leading layer.
Exact Fraction diagnostics are opt-in.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

from guillera_sondow_positive_kernel import original_linear_form, stringify
from compile_guillera_sondow_log_kernel import log_coefficients


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def integer(value: Any, label: str) -> int:
    if type(value) is int:
        return value
    if isinstance(value, str):
        try:
            parsed = int(value)
        except ValueError as error:
            raise ValueError(f"{label} must be an integer or an integer string") from error
        if str(parsed) != value:
            raise ValueError(f"{label} must be a canonical integer string")
        return parsed
    raise ValueError(f"{label} must be an integer or an integer string")


def prime(value: Any) -> int:
    result = integer(value, "prime")
    if result < 2:
        raise ValueError("prime must be at least 2")
    divisor = 2
    while divisor * divisor <= result:
        if result % divisor == 0:
            raise ValueError("prime must be prime")
        divisor += 1 if divisor == 2 else 2
    return result


def parse_coefficients(raw: Any) -> list[int]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("coefficients must be a nonempty list of integers")
    result = [integer(value, f"coefficients[{index}]") for index, value in enumerate(raw)]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    if len(result) == 1:
        raise ValueError("the effective polynomial degree must be at least 1")
    return result


def p_adic_valuation(value: Q, p: int) -> int | None:
    """Return v_p(value), or None for zero."""
    if value == 0:
        return None
    numerator, denominator = abs(value.numerator), value.denominator
    exponent = 0
    while numerator % p == 0:
        numerator //= p
        exponent += 1
    while denominator % p == 0:
        denominator //= p
        exponent -= 1
    return exponent


def prime_power_exponent(degree: int, p: int) -> int:
    exponent = 0
    power = 1
    while power * p <= degree:
        power *= p
        exponent += 1
    return exponent


def leading_residue(coefficients: list[int], p: int) -> tuple[int, int, list[dict[str, int]]]:
    """Compute p^e B mod p by the displayed tail formula."""
    degree = len(coefficients) - 1
    exponent = prime_power_exponent(degree, p)
    power = p ** exponent
    reverse_rows: list[dict[str, int]] = []
    residue = 0
    tail = 0
    for index in range(degree, 0, -1):
        tail += coefficients[index]
        if index % power == 0:
            j = index // power
            inverse = pow(j, -1, p)
            contribution = (-inverse * tail) % p
            residue = (residue + contribution) % p
            reverse_rows.append({"j": j, "tail_sum": tail, "j_inverse_mod_prime": inverse,
                                 "contribution_mod_prime": contribution})
    return exponent, residue, list(reversed(reverse_rows))


def unit_part(number: int, p: int) -> tuple[int, int]:
    """Split a positive integer into its p-exponent and p-coprime part."""
    exponent = 0
    while number % p == 0:
        number //= p
        exponent += 1
    return exponent, number


def lifted_residue(coefficients: list[int], p: int, exponent: int, digits: int) -> int:
    """Compute p^e B modulo p^digits using only p-coprime denominators."""
    modulus = p ** digits
    stride = p ** max(0, exponent - digits + 1)
    factors = [p ** k for k in range(min(exponent + 1, digits))]
    residue = 0
    tail = 0
    for index in range(len(coefficients) - 1, 0, -1):
        tail = (tail + coefficients[index]) % modulus
        if index % stride == 0:
            depth, unit = unit_part(index, p)
            residue = (residue - tail * factors[exponent - depth] * pow(unit, -1, modulus)) % modulus
    return residue


def precision_record(residue: int, p: int, exponent: int, digits: int) -> dict[str, int | None]:
    valuation = unit_part(residue, p)[0] - exponent if residue else None
    lower_bound = valuation if valuation is not None else digits - exponent
    denominator_bound = max(0, -lower_bound)
    return {
        "precision_digits": digits,
        "modulus": p ** digits,
        "scaled_residue": residue,
        "valuation": valuation,
        "valuation_lower_bound": lower_bound,
        "denominator_exponent_upper_bound": denominator_bound,
        "denominator_exponent_exact": denominator_bound if valuation is not None or denominator_bound == 0 else None,
    }


def exact_harmonic_shift(coefficients: list[int]) -> Q:
    """Compute B in O(d) exact recurrence steps, only on the opt-in path."""
    harmonic_number = Q()
    shift = Q()
    for index, coefficient in enumerate(coefficients):
        shift -= coefficient * harmonic_number
        if index + 1 < len(coefficients):
            harmonic_number += Q(1, index + 1)
    return shift


def direct_scaled_residue(value: Q, p: int, exponent: int, digits: int = 1) -> int:
    scaled = (p ** exponent) * value
    modulus = p ** digits
    if scaled.denominator % p == 0:
        raise ArithmeticError("scaled harmonic shift still has p in its denominator")
    return (scaled.numerator % modulus) * pow(scaled.denominator, -1, modulus) % modulus


def original_log_check(coefficients: list[int], require: bool) -> tuple[dict[str, Any], Q | None]:
    if not require:
        return {"checked": False}, None
    finite_logs = log_coefficients([Q(value) for value in coefficients])
    endpoint, shift, source_logs = original_linear_form(coefficients)
    if endpoint != sum(coefficients):
        raise ArithmeticError("independent original linear-form computation disagrees")
    if finite_logs != source_logs:
        raise ArithmeticError("finite and original logarithm maps disagree")
    return ({"checked": True, "original_log_terms_cancel": not source_logs,
             "log_prime_coefficients": stringify(source_logs),
             "gamma_coefficient": str(endpoint), "harmonic_shift": text(shift)}, shift)


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    allowed = {
        "coefficients", "prime", "require_original_log_cancellation",
        "include_exact_diagnostic", "precision_digits",
    }
    if set(raw) - allowed or not {"coefficients", "prime"} <= set(raw):
        raise ValueError("input requires coefficients and prime and accepts no unknown fields")
    require = raw.get("require_original_log_cancellation", False)
    if type(require) is not bool:
        raise ValueError("require_original_log_cancellation must be Boolean")
    include_exact = raw.get("include_exact_diagnostic", False)
    if type(include_exact) is not bool:
        raise ValueError("include_exact_diagnostic must be Boolean")
    digits = integer(raw.get("precision_digits", 1), "precision_digits")
    if digits < 1:
        raise ValueError("precision_digits must be positive")
    coefficients = parse_coefficients(raw["coefficients"])
    p = prime(raw["prime"])
    degree = len(coefficients) - 1
    exponent, formula_residue, tail_rows = leading_residue(coefficients, p)
    certified = formula_residue != 0
    log_check, checked_shift = original_log_check(coefficients, require)
    exact_shift = exact_harmonic_shift(coefficients) if include_exact else checked_shift
    if include_exact and checked_shift is not None and exact_shift != checked_shift:
        raise ArithmeticError("recurrence and original linear-form harmonic shifts disagree")
    if exact_shift is not None:
        direct_residue = direct_scaled_residue(exact_shift, p, exponent)
        if formula_residue != direct_residue:
            raise ArithmeticError("tail formula and independent reduced-fraction residue disagree")
        exact_valuation = p_adic_valuation(exact_shift, p)
        if certified and exact_valuation != -exponent:
            raise ArithmeticError("nonzero leading residue did not force the claimed valuation")
    result: dict[str, Any] = {
        "status": "certified-leading-prime-power-pole" if certified else "inconclusive-leading-residue",
        "coefficients": [str(value) for value in coefficients], "degree": degree,
        "prime": p, "largest_prime_power_exponent": exponent,
        "largest_prime_power_at_most_degree": p ** exponent,
        "tail_formula": "p^e*B mod p = -sum_{1<=j<=d/p^e} j^(-1)*sum_{k>=j*p^e} c_k mod p",
        "tail_rows": tail_rows, "leading_residue_mod_prime": formula_residue,
        "leading_pole_certified": certified,
        "certified_p_adic_valuation": -exponent if certified else None,
        "include_exact_diagnostic": include_exact,
        "original_log_cancellation": log_check,
    }
    if "precision_digits" in raw:
        residue = lifted_residue(coefficients, p, exponent, digits) if digits > 1 else formula_residue
        if residue % p != formula_residue:
            raise ArithmeticError("lifted and leading residues disagree")
        if exact_shift is not None and residue != direct_scaled_residue(exact_shift, p, exponent, digits):
            raise ArithmeticError("lifted and reduced-fraction residues disagree")
        result["precision_certificate"] = precision_record(residue, p, exponent, digits)
    if include_exact:
        assert exact_shift is not None
        result.update({"harmonic_shift_B": text(exact_shift),
                       "independent_reduced_fraction_residue_mod_prime": direct_residue,
                       "exact_reduced_fraction_p_adic_valuation_diagnostic": exact_valuation})
    result["claim_scope"] = (
        "A nonzero displayed residue rigorously certifies v_p(B)=-e. A zero residue is only inconclusive "
        "for that leading test. By default the calculation is modular-only; an exact reduced-fraction valuation is "
        "shown only when include_exact_diagnostic is true."
    )
    return result


def main() -> int:
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        result = certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
