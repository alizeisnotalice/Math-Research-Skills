#!/usr/bin/env python3
"""Check exact squared Sondow kernels and their uniform normalized gap."""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys

from certify_minimum_denominator_interval import parse_rational
from log_cancelled_em_linear_form import factor_positive

skills = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(skills / "math-l03-rational-and-interval-certificates/scripts"))
from rational_log_bounds import integer_log_bounds, log_unit_bounds


def read_factors(payload):
    if isinstance(payload, dict):
        supplied = payload.get("polynomials")
    else:
        supplied = None
    if not isinstance(supplied, list) or not supplied:
        raise ValueError("polynomials must be a nonempty list of coefficient rows")
    if not all(isinstance(row, list) and row for row in supplied):
        raise ValueError("each polynomial needs a nonempty coefficient row")
    size = max(map(len, supplied))
    rows = []
    for row in supplied:
        coefficients = [parse_rational(item, "coefficient") for item in row]
        if sum(coefficients):
            raise ValueError("every polynomial must vanish at 1")
        rows.append(coefficients + [Fraction()] * (size - len(coefficients)))
    return rows


def prime_log_coefficients(residues):
    logs = defaultdict(Fraction)
    partial = Fraction()
    for index in range(len(residues) - 1, 1, -1):
        partial += residues[index]
        if partial:
            for prime, exponent in factor_positive(index).items():
                logs[prime] += exponent * partial
    return {prime: value for prime, value in sorted(logs.items()) if value}


def check(payload):
    rows = read_factors(payload)
    columns = list(zip(*rows))
    diagonal = [sum(coefficient**2 for coefficient in column) for column in columns]
    trace = sum(diagonal)
    if not trace:
        raise ValueError("the squared kernel must be nonzero")
    harmonic = Fraction()
    rational_term = Fraction()
    for index, coefficient in enumerate(diagonal[1:], start=1):
        harmonic += Fraction(1, index)
        rational_term += coefficient * harmonic
    residues = [Fraction() for _ in columns]
    for j, right in enumerate(columns):
        for i, left in enumerate(columns[:j]):
            residue = 2 * sum(a * b for a, b in zip(left, right)) / (j - i)
            residues[i] += residue
            residues[j] -= residue
    if sum(residues) or sum((i + 1) * value for i, value in enumerate(residues)) != trace:
        raise ArithmeticError("residue decay checks failed")
    logs = prime_log_coefficients(residues)
    terms = payload.get("log_terms", 24)
    if type(terms) is not int or terms < 1:
        raise ValueError("log_terms must be a positive integer")
    log_two = log_unit_bounds(Fraction(2), terms)
    logs_lower = logs_upper = Fraction()
    for prime, coefficient in logs.items():
        lo, hi = integer_log_bounds(prime, terms, log_two)
        if coefficient < 0:
            lo, hi = hi, lo
        logs_lower += coefficient * lo
        logs_upper += coefficient * hi
    gate = trace / 256
    if logs_upper <= gate:
        status = "certified"
    elif logs_lower > gate:
        status = "above-threshold"
    else:
        status = "unresolved-at-supplied-precision"
    return {
        "B": str(trace),
        "A": str(rational_term),
        "prime_log_coefficients": {str(prime): str(value) for prime, value in logs.items()},
        "L_interval": [str(logs_lower), str(logs_upper)],
        "required_L_upper": str(gate),
        "half_line_integrand_nonnegative": True,
        "positive_integral": True,
        "exact_log_cancellation": not logs,
        "gap_status": status,
        "strict_I_over_B_lower": "1/2430" if status == "certified" else None,
        "strict_gamma_minus_A_over_B_lower": "1/2430" if not logs else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON polynomial coefficient rows in ascending degree")
    parser.add_argument("--require-gap", action="store_true")
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text()))
    except (OSError, ValueError, ArithmeticError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return int(args.require_gap and result["gap_status"] != "certified")


if __name__ == "__main__":
    raise SystemExit(main())
