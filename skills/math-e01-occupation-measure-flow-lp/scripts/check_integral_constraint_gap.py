#!/usr/bin/env python3
"""Check the finite constant-curve gap witnesses from Korda--Rios-Zertuche."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def polynomial(values, name):
    if not isinstance(values, list) or not values:
        raise ValueError(f"{name} must be a nonempty coefficient list")
    result = [number(value, f"{name}[{index}]") for index, value in enumerate(values)]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    if len(result) < 2:
        raise ValueError(f"{name} must have positive degree")
    return result


def evaluate(coefficients, value):
    total = Fraction()
    for coefficient in reversed(coefficients):
        total = total * value + coefficient
    return total


def satisfies(value, relation, target):
    return value <= target if relation == "less_equal" else value == target


def check(document):
    required = {
        "connected_domain",
        "constraint_polynomial",
        "objective_polynomial",
        "integral_constraint_polynomial",
        "relation",
        "target",
        "constant_values",
        "weights",
        "claimed_classical_minimum",
        "claimed_relaxed_feasible_objective",
    }
    if not isinstance(document, dict) or set(document) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    if document["connected_domain"] is not True:
        raise ValueError("this constant-curve certificate needs a connected domain")
    relation = document["relation"]
    if relation not in {"less_equal", "equal"}:
        raise ValueError("relation must be less_equal or equal")
    f = polynomial(document["constraint_polynomial"], "constraint_polynomial")
    objective = polynomial(document["objective_polynomial"], "objective_polynomial")
    integral = polynomial(document["integral_constraint_polynomial"], "integral_constraint_polynomial")
    raw_values = document["constant_values"]
    if not isinstance(raw_values, list) or len(raw_values) != len(f) - 1:
        raise ValueError("constant_values must list every distinct root of the constraint polynomial")
    values = [number(value, f"constant_values[{index}]") for index, value in enumerate(raw_values)]
    if len(set(values)) != len(values) or any(evaluate(f, value) for value in values):
        raise ValueError("constant_values must be distinct roots of the constraint polynomial")
    raw_weights = document["weights"]
    if not isinstance(raw_weights, list) or len(raw_weights) != len(values):
        raise ValueError("one mixture weight is required for every constant value")
    weights = [number(value, f"weights[{index}]") for index, value in enumerate(raw_weights)]
    if any(weight < 0 for weight in weights) or sum(weights, Fraction()) != 1:
        raise ValueError("weights must be nonnegative and sum to one")
    target = number(document["target"], "target")
    objectives = [evaluate(objective, value) for value in values]
    constraints = [evaluate(integral, value) for value in values]
    classical = [index for index, value in enumerate(constraints) if satisfies(value, relation, target)]
    if not classical:
        raise ValueError("no listed constant curve satisfies the integral constraint")
    classical_minimum = min(objectives[index] for index in classical)
    claim = number(document["claimed_classical_minimum"], "claimed_classical_minimum")
    if claim != classical_minimum:
        raise ValueError("claimed_classical_minimum disagrees with the exhaustive constant-curve check")
    relaxed_constraint = sum((weight * value for weight, value in zip(weights, constraints)), Fraction())
    if not satisfies(relaxed_constraint, relation, target):
        raise ValueError("the proposed relaxed mixture fails the integral constraint")
    relaxed_objective = sum((weight * value for weight, value in zip(weights, objectives)), Fraction())
    relaxed_claim = number(document["claimed_relaxed_feasible_objective"], "claimed_relaxed_feasible_objective")
    if relaxed_claim != relaxed_objective:
        raise ValueError("claimed_relaxed_feasible_objective disagrees with the mixture")
    if relaxed_objective >= classical_minimum:
        raise ValueError("this feasible mixture does not certify a strict gap")
    return {
        "status": "strict finite integral-constraint gap witnessed",
        "constant_curve_values": [str(value) for value in values],
        "classical_feasible_values": [str(values[index]) for index in classical],
        "classical_minimum": str(classical_minimum),
        "relaxed_constraint": str(relaxed_constraint),
        "relaxed_feasible_objective": str(relaxed_objective),
        "boundary": "The polynomial root check makes the listed constant values exhaustive on a connected domain. It only certifies this source-specific finite atomic witness.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
