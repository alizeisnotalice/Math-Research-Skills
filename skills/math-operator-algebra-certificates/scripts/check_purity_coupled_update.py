#!/usr/bin/env python3
"""Certify one exact finite coupled-purity update from Haldane-gap Lemma 4.2."""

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


def squaring_defect(defect):
    return defect * defect / (2 * (1 - defect) ** 2)


def check(data):
    required = {"p", "q", "p_plus", "q_plus"}
    if set(data) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    p, q, p_plus, q_plus = (fraction(data[name], name) for name in ("p", "q", "p_plus", "q_plus"))
    if any(value < 0 or value >= 1 for value in (p, q, p_plus, q_plus)):
        raise ValueError("all defects must lie in [0,1)")
    first_input = 1 - (1 - p) ** 2 * (1 - q)
    first_required = squaring_defect(first_input)
    if p_plus < first_required:
        raise ValueError(f"p_plus={p_plus} is below the first required defect {first_required}")
    second_input = 1 - (1 - q) ** 2 * (1 - p_plus)
    second_required = squaring_defect(second_input)
    if q_plus < second_required:
        raise ValueError(f"q_plus={q_plus} is below the second required defect {second_required}")
    return {
        "status": "accepted",
        "first_squaring_input": str(first_input),
        "first_required_defect": str(first_required),
        "second_squaring_input": str(second_input),
        "second_required_defect": str(second_required),
        "provided_next_defects": [str(p_plus), str(q_plus)],
        "boundary": "Checks the finite scalar inequalities of Lemma 4.2 only.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.certificate.read_text())
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
