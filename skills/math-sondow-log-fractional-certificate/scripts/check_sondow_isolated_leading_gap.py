#!/usr/bin/env python3
"""Finite conditional divisibility certificate for an isolated Sondow column."""
import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path

from sondow_dense_kernel import denominator, integer_row


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def integer(x, label):
    if isinstance(x, bool) or not isinstance(x, int):
        raise ValueError(label + " must be an integer")
    return x


def minor(n):
    ps = [p for p in range(n + 1, 3 * n // 2 + 1) if prime(p)]
    if len(ps) < 2:
        return {"available": False, "reason": "fewer than two primes in (N,3N/2]"}
    p, q = ps[:2]
    a, b = p - n - 1, q - n - 1
    h = [Fraction()]
    for k in range(1, n + 1):
        h.append(h[-1] + Fraction(1, k))
    def uv(m):
        u = sum(comb(n, r) ** 2 for r in range(m + 1))
        v = sum((comb(n, r) ** 2 * (h[r] + h[n] - h[n-r]) for r in range(m + 1)), Fraction())
        return u, v
    u1, v1 = uv(a)
    u2, v2 = uv(b)
    t = factorial(b) * prod(range(n - b + 1, n + 1))
    d = t * (u1 * v2 - u2 * v1)
    if d.denominator != 1 or d <= 0:
        raise ArithmeticError("non-positive/non-integral leading minor")
    d = d.numerator
    row = integer_row(n)
    identity = t * (u2 * row[p] - u1 * row[q]) == 2 * denominator(n) * d
    if not identity:
        raise ArithmeticError("leading minor disagrees with actual Sondow rows")
    return {"available": True, "primes": [p, q], "T": t, "D": d,
            "leading_row_entries": [row[p], row[q]], "identity_checked": True}


def check(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("top-level JSON must be an object")
    n, gap = integer(data.get("N"), "N"), integer(data.get("gap"), "gap")
    if n < 2 or gap < 1 or gap > n:
        raise ValueError("require N >= 2 and 1 <= gap <= N")
    supplied = data.get("tail_indices")
    if supplied is not None and not isinstance(supplied, list):
        raise ValueError("tail_indices must be an array")
    tail = (list(range(n + gap, 2*n + 1)) if supplied is None
            else sorted(integer(x, "tail index") for x in supplied))
    if len(tail) != len(set(tail)) or any(j < n + gap or j > 2*n for j in tail):
        raise ValueError("tail_indices must be distinct members of [N+gap,2N]")
    L_primes = [p for p in range(2*n + 1, 2*(n + gap) + 1) if prime(p)]
    L = prod(L_primes)
    rows = {j: integer_row(j) for j in tail}
    failures = [{"j": j, "prime": p, "remainder": e % L}
                for j, row in rows.items() for p, e in row.items() if e % L]
    m = minor(n)
    forced = L // gcd(L, m["D"]) if m["available"] and not failures else None
    relation = None
    if "vector" in data:
        vector = data["vector"]
        if not isinstance(vector, dict) or not isinstance(vector.get("tail", {}), dict):
            raise ValueError("vector must have leading and object tail")
        v = integer(vector.get("leading"), "vector.leading")
        if v == 0:
            raise ValueError("the isolated leading coefficient must be nonzero")
        coefficients = {j: 0 for j in tail}
        for key, value in vector.get("tail", {}).items():
            j = int(key)
            if str(j) != str(key) or j not in coefficients:
                raise ValueError("vector tail index outside tail_indices")
            coefficients[j] = integer(value, "vector tail coefficient")
        residual = Counter({p: v*e for p, e in integer_row(n).items()})
        for j, w in coefficients.items():
            for p, e in rows[j].items():
                residual[p] += w*e
        residual = {str(p): e for p, e in sorted(residual.items()) if e}
        relation = {"leading": v, "exact_prime_row_relation": not residual,
                    "nonzero_residual_by_prime": residual,
                    "leading_divisible_by_forced_divisor": None if forced is None else v % forced == 0}
    return {"input": {"N": n, "gap": gap, "tail_indices": tail}, "L": L,
            "L_prime_factors": L_primes, "tail_rows_checked": len(rows),
            "tail_exponents_all_divisible_by_L": not failures, "tail_divisibility_failures": failures[:20],
            "leading_two_row_minor": m, "forced_divisor_L_over_gcd_L_D": forced,
            "supplied_vector": relation,
            "scope": "Finite necessary condition only: if tail divisibility and the checked minor hold, every separately verified exact prime-row relation has forced_divisor dividing its leading coefficient. No relation, infinite family, or irrationality claim is made."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate_json", type=Path)
    parser.add_argument("--require-structural-certificate", action="store_true")
    parser.add_argument("--require-valid-vector", action="store_true")
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    try:
        result = check(args.certificate_json)
    except (ValueError, OSError, ArithmeticError) as error:
        print("error:", error, file=sys.stderr)
        raise SystemExit(2) from error
    print(json.dumps(result, indent=2, sort_keys=True))
    structural = result["forced_divisor_L_over_gcd_L_D"] is not None
    valid = result["supplied_vector"] is not None and result["supplied_vector"]["exact_prime_row_relation"]
    raise SystemExit(1 if (args.require_structural_certificate and not structural) or (args.require_valid_vector and not valid) else 0)
