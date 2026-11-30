#!/usr/bin/env python3
"""Verify the finite coprime-power premise and the resulting divisibility."""

import argparse
from math import gcd
import json
from pathlib import Path


def check(payload):
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    delta = payload.get("delta")
    exponent = payload.get("exponent")
    factors = payload.get("factors")
    if type(delta) is not int or delta == 0:
        raise ValueError("delta must be a nonzero integer")
    if type(exponent) is not int or exponent <= 0:
        raise ValueError("exponent must be a positive integer")
    if not isinstance(factors, list) or any(type(f) is not int or f <= 1 for f in factors):
        raise ValueError("factors must be integers greater than 1")
    product = 1
    failed = []
    for f in factors:
        if gcd(product,f) != 1:
            raise ValueError("factors must be pairwise coprime")
        product *= f
        if delta % f**exponent:
            failed.append(f)
    modulus = product**exponent
    answer = {"product_power":modulus,"failed_factors":failed,"verified":not failed}
    if not failed:
        quotient, remainder = divmod(delta,modulus)
        if remainder:
            raise ArithmeticError("coprime divisibility invariant failed")
        answer.update(quotient=quotient, power_bound=abs(delta)>=modulus)
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture",type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.fixture.read_text()))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result,sort_keys=True))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
