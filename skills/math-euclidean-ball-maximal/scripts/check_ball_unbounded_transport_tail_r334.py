#!/usr/bin/env python3
"""Certify the exact positive-gap gate in the R334 unbounded transport tail.

This checker deliberately accepts a rational value for kappa^2, rather than a
floating approximation to exp(2*tau/n).  All acceptance decisions and the
reported upper bound are rational.  It certifies only the per-transport-pair
tail term; it does not verify a coupling or a weak maximal estimate.
"""
import argparse
import json
import sys
from fractions import Fraction as Q


def rat(value, label):
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} is not a rational literal: {value!r}") from exc


def exp_lower(x, terms):
    """Exact Taylor lower bound for exp(x), for rational x >= 0."""
    if x < 0 or not isinstance(terms, int) or terms < 0:
        raise ValueError("exp_lower_terms must be a nonnegative integer")
    total, power, factorial = Q(1), Q(1), 1
    for k in range(1, terms + 1):
        power *= x
        factorial *= k
        total += power / factorial
    return total


def read_certificate(path):
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or data.get("mode") != "unbounded-transport-tail-r334":
        raise ValueError("mode must be unbounded-transport-tail-r334")
    n = data.get("dimension")
    if type(n) is not int or n < 1:
        raise ValueError("dimension must be a positive integer")
    q = rat(data.get("kappa_squared"), "kappa_squared")
    b = rat(data.get("normalized_displacement"), "normalized_displacement")
    terms = data.get("exp_lower_terms", 16)
    if type(terms) is not int or terms < 0:
        raise ValueError("exp_lower_terms must be a nonnegative integer")
    budget = rat(data["tail_budget"], "tail_budget") if "tail_budget" in data else None
    if budget is not None and budget <= 0:
        raise ValueError("tail_budget must be positive")
    if q <= 1:
        raise ValueError("kappa_squared must be strictly greater than 1")
    if b < 0:
        raise ValueError("normalized_displacement must be nonnegative")
    if b == 0:
        return {
            "status": "accepted",
            "theorem": "R334 unbounded transport tail gate",
            "dimension": n,
            "kappa_squared": str(q),
            "normalized_displacement": "0",
            "tail_bound_exact": "0",
            "tail_upper_rational": "0",
            **({"tail_budget": str(budget), "tail_budget_certified": True} if budget is not None else {}),
            "geometric_contract": "The R334 per-pair error is exactly zero at b=0.",
        }

    # A=n(q-1)/(2b), B=b/2, h=A-B.  The displayed numerator has the
    # sign of h and avoids a floating-point comparison at the sharp boundary.
    gap = n * (q - 1) - b * b
    if gap <= 0:
        raise ValueError(
            "tail gate has no positive gap: n*(kappa_squared-1)-b^2=" + str(gap)
        )
    a = n * (q - 1) / (2 * b)
    h = gap / (2 * b)
    exponent = h * h / 2
    prefactor = 1 + n / (a * h)
    # exp(-exponent) <= 1 / sum_{j=0}^terms exponent^j/j! exactly.
    tail_upper = prefactor / exp_lower(exponent, terms)
    result = {
        "status": "accepted",
        "theorem": "R334 unbounded transport tail gate",
        "dimension": n,
        "kappa_squared": str(q),
        "normalized_displacement": str(b),
        "positive_gap_n_q_minus_1_minus_b_squared": str(gap),
        "A": str(a),
        "h": str(h),
        "exponent_h_squared_over_2": str(exponent),
        "prefactor_one_plus_n_over_Ah": str(prefactor),
        "exp_lower_terms": terms,
        "tail_upper_rational": str(tail_upper),
        "tail_bound_symbol": "g_n <= exp(-h^2/2) * (1+n/(A*h))",
        "tau_exact_symbol": f"({n}/2)*log({q})",
        "geometric_contract": (
            "For one transport pair with b=sqrt(n)|a-c|/l and square dilation "
            "kappa_squared, R334 gives the displayed all-radii r>=l tail bound. "
            "This file checks only the positive-gap hypothesis and a rational upper "
            "bound on that tail; it does not certify a coupling integral or a maximal bound."
        ),
    }
    if budget is not None:
        if tail_upper > budget:
            raise ValueError(
                "rational tail upper bound exceeds tail_budget: "
                f"{tail_upper} > {budget}"
            )
        result["tail_budget"] = str(budget)
        result["tail_budget_certified"] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", help="JSON R334 per-pair tail certificate")
    args = parser.parse_args()
    try:
        result = read_certificate(args.certificate)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())
