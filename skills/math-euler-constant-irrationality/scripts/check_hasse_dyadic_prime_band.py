#!/usr/bin/env python3
"""Check every prime row and the endpoint prime band for a finite Hasse block."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import re
import sys

from brent_mcmillan_b1 import rigorous_interval
from check_hasse_dyadic_laurent_block import factors, harmonic, shift_weight


Q = Fraction
harmonic = cache(harmonic)


def integer(raw, label):
    if not isinstance(raw, str) or re.fullmatch(r"(0|-?[1-9][0-9]*)", raw) is None:
        raise ValueError(f"{label} must be a canonical integer string")
    return int(raw)


def read_case(raw):
    required = {"start", "order", "coefficients"}
    optional = {"certificate", "source", "coefficient_sha256", "gamma_precision_bits", "expected"}
    if not isinstance(raw, dict) or not required <= raw.keys() <= required | optional:
        raise ValueError("supply start, order, and sparse coefficients; optional replay data are documented")
    start, order = raw["start"], raw["order"]
    if type(start) is not int or type(order) is not int or order < 1 or start <= 10 * (order + 1):
        raise ValueError("require integer order >= 1 and start > 10*(order+1)")
    if raw.get("certificate", "hasse-dyadic-prime-band-r49") != "hasse-dyadic-prime-band-r49":
        raise ValueError("unrecognized certificate type")
    bits = raw.get("gamma_precision_bits")
    if bits is not None and (type(bits) is not int or bits < 16):
        raise ValueError("gamma_precision_bits must be an integer at least 16")
    if "source" in raw and (
        not isinstance(raw["source"], dict) or any(
            not isinstance(v, str) or re.fullmatch(r"[0-9a-f]{64}", v) is None
            for v in raw["source"].values()
        )
    ):
        raise ValueError("source values must be SHA-256 hex strings")
    rows = raw["coefficients"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("coefficients must be a nonempty ordered list")
    coefficients = {}
    previous = start - 1
    for row in rows:
        if not isinstance(row, list) or len(row) != 2:
            raise ValueError("each coefficient must be [ordinary index, canonical integer string]")
        n = row[0]
        if type(n) is not int or not previous < n < 2*start:
            raise ValueError("ordinary indices must strictly increase in [start,2*start)")
        value = integer(row[1], f"coefficient at {n}")
        if not value:
            raise ValueError("zero coefficients are omitted from the raw sparse vector")
        coefficients[n] = value
        previous = n
    digest = sha256("".join(f"{n} {u}\n" for n, u in coefficients.items()).encode()).hexdigest()
    if "coefficient_sha256" in raw and raw["coefficient_sha256"] != digest:
        raise ValueError("raw coefficient SHA-256 does not match")
    return start, order, coefficients, digest, bits


def analytic_interval(B, A, bits):
    if not B:
        return -A, -A
    n = max(8, (bits + 3)//4)
    gamma = rigorous_interval(n, 6*n, 8*n, bits//3 + 6)
    return tuple(sorted(B*Q(gamma[key])-A for key in ("lower", "upper")))


def abs_decimal_bounds(lower, upper):
    if lower <= 0 <= upper:
        return None
    a, b = sorted((abs(lower), abs(upper)))
    lo, hi = a*10**12, b*10**12
    return [str(lo.__floor__()), str(hi.__ceil__())]


def certificate(raw):
    start, order, coefficients, digest, bits = read_case(raw)
    if any(sum(u*n**i for n,u in coefficients.items()) for i in range(order)):
        raise ValueError("the required ordinary moments do not vanish")
    blocks = []
    for shift in range(order + 1):
        logs = Counter()
        endpoint, harmonic_sum = 0, Q()
        for n, coefficient in coefficients.items():
            weight = shift_weight(n, order, shift) * coefficient
            endpoint += weight
            harmonic_sum += weight * harmonic(n + shift - 1)
            for prime, exponent in factors(n + shift).items():
                logs[prime] += weight * exponent
        if any(logs.values()):
            raise ValueError(f"shift {shift} has a nonzero raw prime-log row")
        if harmonic_sum.denominator != 1:
            raise ValueError(f"shift {shift} harmonic form is not an integer")
        blocks.append((endpoint, int(harmonic_sum), len(logs)))
    B, A, _ = blocks[0]
    if any(endpoint != (-4)**shift*B for shift,(endpoint,_,_) in enumerate(blocks)):
        raise ArithmeticError("the endpoint shift identity failed")
    adjacent = all(value == (-4)**shift*A for shift,(_,value,_) in enumerate(blocks))
    primes = [p for p in range(start - (order+1)//2, start + 2*order + 1)
              if factors(p) == {p: 1}]
    if any(B % p for p in primes):
        raise ArithmeticError("the computed endpoint violates the prime-band divisibility")
    residues = {str(p): str(A % p) for p in primes if A % p}
    common = gcd(B, A)
    result = {
        "status": "verified_finite_witness",
        "start": start,
        "order": order,
        "raw_coefficient_sha256": digest,
        "support_size": len(coefficients),
        "B": str(B),
        "A": str(A),
        "common_factor": str(common),
        "blocks": [{"shift": shift, "A": str(value), "B": str(endpoint),
                    "prime_log_rows_checked": count}
                   for shift,(endpoint,value,count) in enumerate(blocks)],
        "prime_band": [str(p) for p in primes],
        "B_divisible_by_every_band_prime": True,
        "A_nonzero_mod_prime": residues,
        "adjacent_harmonic_identity": adjacent,
    }
    if bits is not None:
        lo, hi = analytic_interval(B, A, bits)
        result["raw_Bgamma_minus_A_interval"] = list(map(str,(lo,hi)))
        result["raw_nonzero_certified_by_interval"] = lo > 0 or hi < 0
        result["decimal_absolute_bounds_times_10pow12"] = abs_decimal_bounds(lo, hi)
        if B:
            slope = Q(A,B)
            scale = Q(slope.denominator,B)
            result["primitive_slope"] = str(slope)
            result["primitive_qgamma_minus_p_interval"] = list(map(str,sorted((lo*scale,hi*scale))))
    if "expected" in raw:
        expected = raw["expected"]
        fields = ("B", "A", "common_factor", "prime_band")
        if not isinstance(expected, dict) or not all(result[field] == expected.get(field) for field in fields):
            raise ValueError("the arithmetic does not reproduce the pinned output fields")
        selected = expected.get("A_nonzero_mod_prime")
        if not isinstance(selected, list) or any(not isinstance(p,str) or p not in residues for p in selected):
            raise ValueError("a pinned nonzero prime residue failed")
        if result.get("decimal_absolute_bounds_times_10pow12") != expected.get("nonzero_abs_times_10pow12"):
            raise ValueError("the pinned directed decimal error bounds do not match")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
