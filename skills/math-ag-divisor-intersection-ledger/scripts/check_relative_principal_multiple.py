#!/usr/bin/env python3
"""Verify finite divisor arithmetic in a supplied relative principalization."""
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
        raise InputError(f"{label} must map nonempty prime identifiers to exact coefficients")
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
            answer[prime] = answer.get(prime, Fraction(0)) + scalar * coefficient
    return {prime: coefficient for prime, coefficient in sorted(answer.items()) if coefficient}

def show(values):
    return {prime: str(coefficient) for prime, coefficient in values.items()}

def check(document):
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    attestations = document.get("attestations")
    required = ("contraction_and_function_field_inclusion", "actual_relative_pullback_identity", "base_principalization_is_supplied", "complete_common_prime_support")
    if not isinstance(attestations, dict) or any(attestations.get(key) is not True for key in required):
        raise InputError("missing relative-principalization attestations")
    p0 = positive_integer(document.get("p0"), "p0")
    ell = positive_integer(document.get("ell"), "ell")
    r = positive_integer(document.get("r"), "r")
    if r % p0 or r % ell:
        raise InputError("r must be divisible by both p0 and ell")
    adjoint = divisor(document.get("adjoint_divisor"), "adjoint_divisor")
    psi = divisor(document.get("psi_divisor"), "psi_divisor")
    pullback = divisor(document.get("base_divisor_pullback"), "base_divisor_pullback")
    base_principal = divisor(document.get("base_principal_pullback"), "base_principal_pullback")
    relative_residual = add((Fraction(1), adjoint), (Fraction(1, p0), psi), (Fraction(-1), pullback))
    if relative_residual:
        return {"valid": False, "error": "the supplied relative pullback identity fails", "relative_residual": show(relative_residual)}
    base_residual = add((Fraction(ell), pullback), (Fraction(-1), base_principal))
    if base_residual:
        return {"valid": False, "error": "the supplied base principalization fails", "base_residual": show(base_residual)}
    candidate = add((Fraction(r, ell), base_principal), (Fraction(-r, p0), psi))
    target = add((Fraction(r), adjoint))
    residual = add((Fraction(1), target), (Fraction(-1), candidate))
    if residual:
        return {"valid": False, "error": "principal-multiple coefficient identity fails", "residual": show(residual)}
    return {"valid": True, "p0": p0, "ell": ell, "r": r, "base_function_exponent": str(Fraction(r, ell)), "psi_exponent": str(Fraction(-r, p0)), "principal_divisor_coefficients": show(candidate), "scope": "Exact divisor arithmetic only; all contraction, divisor, and principalization facts are caller attestations."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        answer = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(answer, sort_keys=True))
    return 0 if answer["valid"] else 2

if __name__ == "__main__":
    raise SystemExit(main())
