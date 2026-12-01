#!/usr/bin/env python3
"""Compare reduced gamma linear forms on a specified finite EM order grid."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

from brent_mcmillan_b1 import rigorous_interval
from harmonic_scale_euler_maclaurin import harmonic_log_gamma_enclosure
from log_cancelled_em_linear_form import valuation_balance


Q = Fraction


def absolute_interval(lower: Q, upper: Q) -> tuple[Q, Q]:
    absolute_lower = Q() if lower <= 0 <= upper else min(abs(lower), abs(upper))
    return absolute_lower, max(abs(lower), abs(upper))


def bounds(data: dict) -> dict:
    terms = data.get("terms") if isinstance(data, dict) else None
    if not isinstance(terms, list) or not terms:
        raise ValueError("input requires a nonempty terms list")
    scales, coefficients, grids = [], [], []
    for term in terms:
        if not isinstance(term, dict) or set(term) != {"n", "c", "orders"}:
            raise ValueError("each term requires n, c and orders")
        n, c, orders = term["n"], term["c"], term["orders"]
        if type(n) is not int or n < 1 or type(c) is not int:
            raise ValueError("n must be a positive integer and c must be an integer")
        if (not isinstance(orders, list) or not orders or
                any(type(order) is not int or order < 0 for order in orders)):
            raise ValueError("orders must be a nonempty list of nonnegative integers")
        if len(set(orders)) != len(orders):
            raise ValueError("orders must be distinct at each scale")
        scales.append(n)
        coefficients.append(c)
        grids.append(sorted(orders))
    if valuation_balance(list(zip(scales, coefficients, [0]*len(scales), strict=True))):
        raise ValueError("the prime valuations do not cancel")
    total = sum(coefficients)
    if total == 0:
        raise ValueError("sum of the coefficients must be nonzero")
    weights = [Q(c, total) for c in coefficients]

    cache = {(n, order): harmonic_log_gamma_enclosure(n, order)
             for n, order in sorted({(n,d) for n,orders in zip(scales,grids,strict=True) for d in orders})}
    gamma_lower = gamma_upper = Q()
    for n, weight, orders in zip(scales, weights, grids, strict=True):
        lo = max(cache[n,d]["lower"] for d in orders)
        hi = min(cache[n,d]["upper"] for d in orders)
        if lo >= hi:
            raise ArithmeticError("the same-scale strict intervals do not intersect")
        a, b = sorted((weight * lo, weight * hi))
        gamma_lower += a
        gamma_upper += b

    b1 = data.get("brent_mcmillan_b1_index")
    if b1 is not None:
        if type(b1) is not int or b1 < 1:
            raise ValueError("brent_mcmillan_b1_index must be a positive integer")
        independent = rigorous_interval(b1, max(12, 4*b1), max(80,8*b1), max(40,2*b1))
        gamma_lower = max(gamma_lower, Q(independent["lower"]))
        gamma_upper = min(gamma_upper, Q(independent["upper"]))
        if gamma_lower >= gamma_upper:
            raise ArithmeticError("the strict Euler--Maclaurin and B1 enclosures do not intersect")

    forms = {}
    grid_size = 0
    for orders in product(*grids):
        value = sum((w * cache[n,d]["truncation"] for n,w,d in zip(scales,weights,orders,strict=True)), Q())
        if value not in forms:
            q, p = value.denominator, value.numerator
            lo, hi = absolute_interval(q * gamma_lower - p, q * gamma_upper - p)
            forms[value] = {"orders": list(orders), "count": 0, "lo": lo, "hi": hi}
        forms[value]["count"] += 1
        grid_size += 1
    rational, chosen = min(forms.items(), key=lambda row: (row[1]["hi"],row[0]))
    other_lower = min((row["lo"] for value,row in forms.items() if rational != value), default=None)
    unique = other_lower is None or chosen["hi"] < other_lower
    return {
        "grid_size": grid_size,
        "distinct_reduced_forms": len(forms),
        "brent_mcmillan_b1_index": b1,
        "strict_common_gamma_interval": [str(gamma_lower),str(gamma_upper)],
        "minimum_absolute_integer_form_interval": [
            str(min(row["lo"] for row in forms.values())),str(chosen["hi"]),
        ],
        "candidate": {
            "orders": chosen["orders"], "equivalent_order_tuples": chosen["count"],
            "p": str(rational.numerator), "q": str(rational.denominator),
            "absolute_integer_form_interval": [str(chosen["lo"]),str(chosen["hi"])],
        },
        "unique_minimizing_reduced_form_certified": unique,
        "unique_order_tuple_certified": unique and chosen["count"] == 1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(bounds(raw), indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
