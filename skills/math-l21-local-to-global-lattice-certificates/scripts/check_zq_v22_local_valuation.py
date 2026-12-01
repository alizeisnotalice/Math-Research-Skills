#!/usr/bin/env python3
"""Exact checker for the soundness half of V22.2.1.

This checks a supplied rational tuple only.  It does not search for a tuple,
establish the converse, or certify any of the manuscript's global claims.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path


FACTOR_LIMIT = 10**12
FIELDS = ("d", "e", "p", "U", "V", "q")


def parse_fraction(value: object, name: str) -> Fraction:
    if not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an integer or a numerator/denominator string")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not a rational number") from exc


def factor_positive(n: int) -> list[tuple[int, int]]:
    """Trial division is deterministic and exact on the deliberately bounded input."""
    if not 0 < n <= FACTOR_LIMIT:
        raise ValueError(
            f"factorization input {n} exceeds the exact bounded limit {FACTOR_LIMIT}"
        )
    factors: list[tuple[int, int]] = []
    exponent = 0
    while n % 2 == 0:
        n //= 2
        exponent += 1
    if exponent:
        factors.append((2, exponent))
    divisor = 3
    while divisor * divisor <= n:
        exponent = 0
        while n % divisor == 0:
            n //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor += 2
    if n > 1:
        factors.append((n, 1))
    return factors


def valuations(d: Fraction) -> list[dict[str, int]]:
    numerator = factor_positive(abs(d.numerator))
    denominator = dict(factor_positive(d.denominator))
    answer: list[dict[str, int]] = []
    for prime, exponent in numerator:
        denominator[prime] = denominator.get(prime, 0) - exponent
    for prime in sorted(denominator):
        valuation = denominator[prime]
        if valuation:
            answer.append({"prime": prime, "valuation": -valuation})
    return answer


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON object with d,e,p,U,V,q")
    parser.add_argument("--denominator-only", action="store_true",
                        help="Check parity through the square reduced denominator without factoring")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or set(raw) != set(FIELDS):
            raise ValueError("input must contain exactly d, e, p, U, V, q")
        values = {name: parse_fraction(raw[name], name) for name in FIELDS}
        if values["d"] == 0:
            raise ValueError("d must be nonzero")
        residuals = {
            "e_squared_plus_d_p_squared_minus_1": values["e"] ** 2
            + values["d"] * values["p"] ** 2
            - 1,
            "U_V_minus_e_1_minus_d": values["U"] * values["V"]
            - values["e"] * (1 - values["d"]),
            "U_squared_minus_V_squared_minus_d_q_squared": values["U"] ** 2
            - values["V"] ** 2
            - values["d"] * values["q"] ** 2,
        }
        all_identities_hold = all(value == 0 for value in residuals.values())
        denominator = values["d"].denominator
        square_denominator = math.isqrt(denominator)**2 == denominator
        d_valuations = None if args.denominator_only else valuations(values["d"])
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True))
        return 2

    negative_odd = None if d_valuations is None else [
        item for item in d_valuations if item["valuation"] < 0 and item["valuation"] % 2
    ]
    output = {
        "all_identities_hold": all_identities_hold,
        "d": str(values["d"]),
        "d_valuations": d_valuations,
        "negative_odd_valuations": negative_odd,
        "residuals": {name: str(value) for name, value in residuals.items()},
        "scope": "V22.2.1 soundness half only; no converse or global Diophantine claim",
        "status": "soundness-certified" if all_identities_hold and square_denominator else "rejected",
    }
    if args.denominator_only:
        output["square_reduced_denominator"] = square_denominator
    print(json.dumps(output, sort_keys=True))
    # A nonzero exit means that this finite supplied tuple cannot be a witness
    # to the stated soundness implication (or its identities fail).
    return 0 if output["status"] == "soundness-certified" else 1


if __name__ == "__main__":
    sys.exit(main())
