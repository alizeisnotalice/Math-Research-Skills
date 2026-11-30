#!/usr/bin/env python3
"""Check a finite section transfer through an exact rational convex divisor relation.

For D=lambda*E1+(1-lambda)*E2, this checks the coefficient identity and,
at one common degree n, the explicitly supplied products
    H^0(n(1-lambda)E2) --times s--> H^0(nD),
where s is an explicitly supplied nonzero section of n*lambda*E1.
It deliberately checks only the finite divisor arithmetic, not the geometric
origin of the divisors, sections, or their full linear systems.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


class InputError(ValueError):
    pass


def exact(value, label):
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise InputError(f"{label} is not an exact rational") from error


def positive_integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise InputError(f"{label} must be a positive integer")
    return value


def divisor(value, label):
    if not isinstance(value, dict):
        raise InputError(f"{label} must be an object mapping prime identifiers to exact coefficients")
    answer = {}
    for prime, coefficient in value.items():
        if not isinstance(prime, str) or not prime:
            raise InputError(f"{label} has an empty or non-string prime identifier")
        coefficient = exact(coefficient, f"{label}[{prime}]")
        if coefficient:
            answer[prime] = coefficient
    return answer


def add(*terms):
    answer = {}
    for scalar, values in terms:
        for prime, coefficient in values.items():
            answer[prime] = answer.get(prime, Fraction()) + scalar * coefficient
    return {prime: coefficient for prime, coefficient in sorted(answer.items()) if coefficient}


def show(values):
    return {prime: str(coefficient) for prime, coefficient in sorted(values.items())}


def nonnegative(values):
    return all(value >= 0 for value in values.values())


def check(document):
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    attestations = document.get("attestations")
    required = (
        "common_function_field_and_nonzero_multiplier",
        "complete_common_prime_support",
        "divisor_relation_is_on_the_stated_model",
        "listed_input_sections_are_in_their_stated_linear_systems",
    )
    if not isinstance(attestations, dict) or any(attestations.get(key) is not True for key in required):
        raise InputError("missing convex-divisor section-transfer attestations")

    degree = positive_integer(document.get("degree"), "degree")
    lam = exact(document.get("lambda"), "lambda")
    if not 0 < lam < 1:
        raise InputError("lambda must lie strictly between zero and one")
    e1_degree, e2_degree = degree * lam, degree * (1 - lam)
    if e1_degree.denominator != 1 or e2_degree.denominator != 1:
        raise InputError("degree*lambda and degree*(1-lambda) must both be integers")

    target = divisor(document.get("target_divisor"), "target_divisor")
    first = divisor(document.get("first_divisor"), "first_divisor")
    second = divisor(document.get("second_divisor"), "second_divisor")
    multiplier_divisor = divisor(document.get("multiplier_section_divisor"), "multiplier_section_divisor")
    relation_residual = add((Fraction(1), target), (-lam, first), (-(1 - lam), second))
    primes = sorted(set(target) | set(first) | set(second) | set(multiplier_divisor))
    multiplier_margin = {
        prime: multiplier_divisor.get(prime, Fraction()) + e1_degree * first.get(prime, Fraction())
        for prime in primes
    }

    rows = document.get("input_sections")
    if not isinstance(rows, list) or not rows:
        raise InputError("input_sections must be a nonempty list")
    checked, errors, seen = [], [], set()
    if relation_residual:
        errors.append("target_divisor is not lambda*first_divisor + (1-lambda)*second_divisor")
    if not nonnegative(multiplier_margin):
        errors.append("multiplier section fails its stated pole inequality")
    for row in rows:
        if not isinstance(row, dict):
            raise InputError("every input_sections row must be an object")
        ident = row.get("id")
        if not isinstance(ident, str) or not ident or ident in seen:
            raise InputError("input section ids must be unique nonempty strings")
        seen.add(ident)
        input_divisor = divisor(row.get("section_divisor"), f"section_divisor for {ident}")
        row_primes = sorted(set(primes) | set(input_divisor))
        input_margin = {
            prime: input_divisor.get(prime, Fraction()) + e2_degree * second.get(prime, Fraction())
            for prime in row_primes
        }
        product_divisor = add((Fraction(1), multiplier_divisor), (Fraction(1), input_divisor))
        output_margin = {
            prime: product_divisor.get(prime, Fraction()) + degree * target.get(prime, Fraction())
            for prime in row_primes
        }
        if not nonnegative(input_margin):
            errors.append(f"{ident}: input section fails its stated pole inequality")
        if not nonnegative(output_margin):
            errors.append(f"{ident}: product fails the target pole inequality")
        checked.append({
            "id": ident,
            "input_margin": show(input_margin),
            "product_divisor": show(product_divisor),
            "target_margin": show(output_margin),
        })
    result = {
        "valid": not errors,
        "lambda": str(lam),
        "degree": degree,
        "first_degree": str(e1_degree),
        "second_degree": str(e2_degree),
        "relation_residual": show(relation_residual),
        "multiplier_margin": show(multiplier_margin),
        "input_sections": checked,
        "scope": (
            "Exact finite divisor arithmetic for listed products only. The divisor relation, "
            "common function field, nonzero multiplier, and geometric section-space maps are caller attestations."
        ),
    }
    if errors:
        result["errors"] = errors
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
