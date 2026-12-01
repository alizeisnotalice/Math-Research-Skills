#!/usr/bin/env python3
"""Certify an exact P¹ contact transfer for one supplied rational point.

The input is a JSON object.  ``mobius`` is ``[alpha,beta,gamma,delta]``
for z=(alpha*t+beta)/(gamma*t+delta).  Each ``old_contacts`` entry is a
rational string or ``"infinity"``.  The checker constructs homogeneous
integer rows, so it never treats an affine denominator as a harmless unit.
It is a finite certificate checker, not a search procedure or a proof of any
global Diophantine assertion.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def rational(value: object, name: str) -> Fraction:
    if not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not a rational number") from exc


def prime(n: int) -> bool:
    """Exact, deliberately uncapped primality test for finite JSON integers."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def valuation(n: int, p: int) -> int | None:
    if n == 0:
        return None
    n = abs(n)
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def fraction_valuation(x: Fraction, p: int) -> int | None:
    a = valuation(x.numerator, p)
    b = valuation(x.denominator, p)
    return None if a is None else a - b


def normalize_row(a: int, b: int) -> tuple[tuple[int, int], int]:
    content = math.gcd(abs(a), abs(b))
    if content == 0:
        raise ValueError("a contact row is identically zero")
    a //= content
    b //= content
    if a < 0 or (a == 0 and b < 0):
        a, b = -a, -b
    return (a, b), content


def remove_exception_factors(value: int, exceptions: list[int]) -> tuple[int, dict[str, int]]:
    """Divide every declared-prime factor exactly, without factoring a residue."""
    residue = abs(value)
    exponents: dict[str, int] = {}
    for p in exceptions:
        exponent = 0
        while residue and residue % p == 0:
            residue //= p
            exponent += 1
        if exponent:
            exponents[str(p)] = exponent
    return residue, exponents


def contact_pair(value: object, name: str) -> tuple[int, int] | None:
    if value == "infinity":
        return None
    x = rational(value, name)
    return x.numerator, x.denominator


def json_valuation(v: int | None) -> int | str:
    return "infinity" if v is None else v


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data: Any = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("input must be a JSON object")
        required = {"mobius", "old_contacts", "exception_primes", "t", "prime"}
        missing = required - set(data)
        if missing:
            raise ValueError(f"missing keys: {', '.join(sorted(missing))}")
        matrix = data["mobius"]
        if not isinstance(matrix, list) or len(matrix) != 4 or not all(isinstance(x, int) for x in matrix):
            raise ValueError("mobius must be four integer coefficients [alpha,beta,gamma,delta]")
        alpha, beta, gamma, delta = matrix
        determinant = alpha * delta - beta * gamma
        if determinant == 0:
            raise ValueError("mobius determinant is zero")
        if not isinstance(data["old_contacts"], list) or not data["old_contacts"]:
            raise ValueError("old_contacts must be a nonempty list")
        exceptions = data["exception_primes"]
        if not isinstance(exceptions, list) or not all(isinstance(p, int) and prime(p) for p in exceptions):
            raise ValueError("exception_primes must be a list of rational primes")
        if len(set(exceptions)) != len(exceptions):
            raise ValueError("exception_primes has a duplicate")
        exceptions = sorted(exceptions)
        p = data["prime"]
        if not isinstance(p, int) or not prime(p):
            raise ValueError("prime must be a rational prime")
        if p in exceptions:
            raise ValueError(f"prime {p} is declared exceptional, not a good prime")
        t = rational(data["t"], "t")
        m, n = t.numerator, t.denominator
        reflected = bool(data.get("include_reflections", True))

        records: list[dict[str, Any]] = []
        for index, raw_contact in enumerate(data["old_contacts"]):
            pair = contact_pair(raw_contact, f"old_contacts[{index}]")
            if pair is None:
                raw = (gamma, delta)
                kind = "infinity"
            else:
                old_num, old_den = pair
                raw = (old_den * alpha - old_num * gamma, old_den * beta - old_num * delta)
                kind = "finite"
            row, content = normalize_row(*raw)
            records.append({"label": f"old[{index}]", "old_contact": raw_contact, "kind": kind,
                            "raw_row": list(raw), "row": list(row), "content": content})
        original_records = list(records)
        if reflected:
            for item in original_records:
                a, b = item["row"]
                row, _ = normalize_row(-a, b)
                records.append({"label": item["label"] + ".reflected", "old_contact": item["old_contact"],
                                "kind": "reflected", "raw_row": [-a, b], "row": list(row), "content": 1})

        duplicate_rows: list[dict[str, str]] = []
        for i, left in enumerate(records):
            for right in records[i + 1:]:
                if left["row"] == right["row"]:
                    duplicate_rows.append({"left": left["label"], "right": right["label"]})
        if duplicate_rows:
            raise ValueError("actual projective contact collision: " + json.dumps(duplicate_rows, sort_keys=True))

        determinant_residue, determinant_factors = remove_exception_factors(determinant, exceptions)
        contents: list[dict[str, Any]] = []
        missing_factors: list[dict[str, Any]] = []
        for item in records:
            residue, factors = remove_exception_factors(item["content"], exceptions)
            contents.append({"label": item["label"], "content": item["content"],
                             "exception_factorization": factors, "residue": residue})
            if residue != 1:
                missing_factors.append({"kind": "row-content", "label": item["label"], "residue": residue})
        if determinant_residue != 1:
            missing_factors.append({"kind": "mobius-determinant", "residue": determinant_residue})
        resultants: list[dict[str, Any]] = []
        for i, left in enumerate(records):
            a, b = left["row"]
            for right in records[i + 1:]:
                c, d = right["row"]
                resultant = a * d - b * c
                if resultant == 0:
                    raise ValueError(f"actual projective contact collision: {left['label']} and {right['label']}")
                residue, factors = remove_exception_factors(resultant, exceptions)
                resultants.append({"left": left["label"], "right": right["label"], "determinant": resultant,
                                   "exception_factorization": factors, "residue": residue})
                if residue != 1:
                    missing_factors.append({"kind": "pairwise-resultant", "left": left["label"],
                                            "right": right["label"], "residue": residue})
        if missing_factors:
            raise ValueError("omitted exceptional factor: " + json.dumps(missing_factors, sort_keys=True))

        numerator = alpha * m + beta * n
        denominator = gamma * m + delta * n
        evaluations: list[dict[str, Any]] = []
        odd_positive: list[str] = []
        for item in records:
            a, b = item["row"]
            value = a * m + b * n
            primitive_v = valuation(value, p)
            if primitive_v is None:
                raise ValueError(f"t is an actual contact: {item['label']} has zero primitive form")
            entry: dict[str, Any] = {"label": item["label"], "row": item["row"], "value": value,
                                     "primitive_row_valuation": primitive_v}
            if item["kind"] == "finite":
                old = rational(item["old_contact"], item["label"])
                if denominator == 0:
                    entry["transported_affine_valuation"] = "map-pole"
                else:
                    transported = Fraction(numerator, denominator) - old
                    entry["transported_affine_valuation"] = json_valuation(fraction_valuation(transported, p))
            elif item["kind"] == "infinity":
                if numerator == 0:
                    entry["transported_projective_valuation"] = "z-is-zero"
                else:
                    entry["transported_projective_valuation"] = json_valuation(
                        fraction_valuation(Fraction(denominator, numerator), p))
            if primitive_v > 0 and primitive_v % 2:
                odd_positive.append(item["label"])
            evaluations.append(entry)

        v22_weight: dict[str, Any] | None = None
        if data.get("v22_contact_weight", False):
            r = Fraction(32 * m, n) ** 2
            a_values = (77, 23, 21, 75, 51)
            polynomial = math.prod(r - a * a for a in a_values)
            if polynomial == 0:
                raise ValueError("V22 contact weight has a pole at an actual contact")
            q = r ** 5 / polynomial - 1
            v22_weight = {"r": str(r), "P_of_r": str(polynomial), "q": str(q),
                          "q_valuation": json_valuation(fraction_valuation(q, p))}
        output = {
            "status": "certified",
            "scope": "Exact P1 contact separation and one supplied-good-prime valuation report only; no global height or Diophantine conclusion.",
            "t": str(t), "t_valuation": json_valuation(fraction_valuation(t, p)), "prime": p,
            "mobius": matrix, "mobius_determinant": determinant,
            "determinant_exception_factorization": determinant_factors,
            "rows": records, "row_contents": contents, "pairwise_resultants": resultants,
            "lattice_scope": "For every rational prime outside exception_primes, the integer matrix is invertible over Z_p, each displayed row is primitive up to a Z_p unit, and all displayed projective contacts are pairwise distinct modulo p.",
            "evaluations": evaluations, "positive_odd_contact_forms": odd_positive,
            "v22_contact_weight": v22_weight,
        }
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps(output, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
