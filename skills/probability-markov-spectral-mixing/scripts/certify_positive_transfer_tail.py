#!/usr/bin/env python3
"""Exact sufficient gate for the finite positive-transfer trace-tail route."""

import json
import sys
from fractions import Fraction
from pathlib import Path


def rat(value):
    if type(value) is int or isinstance(value, str):
        return Fraction(value)
    raise ValueError("all eigenvalues must be exact integer or rational strings")


def main(path: str) -> None:
    data = json.loads(Path(path).read_text())
    vals = [rat(x) for x in data["eigenvalues"]]
    n = data["n"]
    if type(n) is not int or n < 1:
        raise ValueError("n must be a positive integer")
    if len(vals) < 2 or vals[0] <= 0:
        raise ValueError("supply lambda_1 and at least one remaining eigenvalue")
    if any(x < 0 for x in vals) or any(vals[i] < vals[i + 1] for i in range(len(vals) - 1)):
        raise ValueError("eigenvalues must be listed nonincreasingly and be nonnegative")
    tail = sum((x / vals[0]) ** n for x in vals[1:])
    result = {
        "input": str(path),
        "n": n,
        "exact_tail_s_n": str(tail),
        "source": "e87f407d Lemma 2.1",
        "exact_stronger_gate": "s_n <= 1/4",
    }
    if tail > Fraction(1, 4):
        result["accepted"] = False
        result["reason"] = "the exact stronger gate fails; no source conclusion is emitted"
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(2)
    result.update(
        accepted=True,
        certified_consequences=[
            "p(n,w) <= 1/4 follows from p=log(1+s_n)<=s_n",
            "(lambda_2/lambda_1)^n <= 2 p(n,w)",
            "p(2n,w) <= 4 p(n,w)^2",
        ],
        derivation="Uses log(1+x)>=x/(1+x) and s_n<=1/4; no floating point or logarithm is evaluated.",
    )
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: certify_positive_transfer_tail.py INPUT.json")
    try:
        main(sys.argv[1])
    except (OSError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        raise SystemExit(f"rejected: {error}") from None
