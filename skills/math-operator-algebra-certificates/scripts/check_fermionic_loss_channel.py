#!/usr/bin/env python3
"""Verify the exact one-mode loss-channel identities used in Laughlin descent."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def fraction(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(2)] for i in range(2)]


def transpose(matrix):
    return [[matrix[j][i] for j in range(2)] for i in range(2)]


def scale(value, matrix):
    return [[value * entry for entry in row] for row in matrix]


def dual(kraus, observable):
    answer = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for operator in kraus:
        answer = add(answer, multiply(multiply(transpose(operator), observable), operator))
    return answer


def check(data):
    if set(data) != {"survival", "loss_amplitude"}:
        raise ValueError("expected survival and loss_amplitude")
    survival = fraction(data["survival"], "survival")
    loss = fraction(data["loss_amplitude"], "loss_amplitude")
    if not 0 <= survival <= 1 or loss < 0:
        raise ValueError("survival must be in [0,1] and loss_amplitude nonnegative")
    if survival * survival + loss * loss != 1:
        raise ValueError("loss_amplitude^2 + survival^2 must equal one")
    zero = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    identity = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    annihilation = [[Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]]
    creation = transpose(annihilation)
    number = multiply(creation, annihilation)
    no_loss = [[Fraction(1), Fraction(0)], [Fraction(0), survival]]
    lose = scale(loss, annihilation)
    kraus = [no_loss, lose]
    trace_preserving = dual(kraus, identity) == identity
    return {
        "status": "accepted" if trace_preserving and dual(kraus, annihilation) == scale(survival, annihilation)
                  and dual(kraus, creation) == scale(survival, creation) and dual(kraus, number) == scale(survival * survival, number)
                  else "rejected",
        "trace_preserving": trace_preserving,
        "dual_annihilation_multiplier": str(survival),
        "dual_creation_multiplier": str(survival),
        "dual_number_multiplier": str(survival * survival),
        "boundary": "Checks a supplied one-mode finite CAR representation, not a many-body loss descent or gap theorem.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.certificate.read_text())
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        result = check(payload)
        print(json.dumps(result, sort_keys=True))
        return 0 if result["status"] == "accepted" else 1
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
