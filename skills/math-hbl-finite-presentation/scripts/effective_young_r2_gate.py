#!/usr/bin/env python3
"""Exact sufficient gate for one continuous Euclidean Brascamp--Lieb datum.

The datum is H=R^2, maps (x,y)->x, (x,y)->y, (x,y)->x-y, and weights
(2/3,2/3,2/3).  For a rational alpha with 0<alpha and 5 alpha^2<1,
the script proves alpha-perceptivity directly and applies Bénard--He,
Theorem 1.1 (arXiv:2511.11091v2) to return BL(D) <= 3/alpha^2.

This is deliberately not a solver for general Euclidean BL data and is
unrelated to the finite graph-presentation witness checker in this skill.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction


def parse_fraction(value: str) -> Fraction:
    try:
        answer = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise argparse.ArgumentTypeError("alpha must be an exact nonzero rational such as 1/3") from exc
    if answer <= 0:
        raise argparse.ArgumentTypeError("alpha must be positive")
    return answer


def text(q: Fraction) -> str:
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alpha", required=True, type=parse_fraction,
                        help="exact rational common essential-rank threshold")
    args = parser.parse_args()
    alpha = args.alpha
    threshold = 5 * alpha * alpha
    if threshold >= 1:
        result = {
            "valid": False,
            "alpha": text(alpha),
            "error": "This gate requires 5*alpha^2 < 1; equality is not admissible because essential rank uses a strict singular-value threshold.",
            "scope": "No conclusion about BL(D), other alpha values, or any other datum.",
        }
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(1)

    upper = Fraction(3, 1) / (alpha * alpha)
    result = {
        "valid": True,
        "datum": {
            "ambient": "R^2 with its standard Euclidean metric",
            "maps": ["ell_1(x,y)=x", "ell_2(x,y)=y", "ell_3(x,y)=x-y"],
            "weights": ["2/3", "2/3", "2/3"],
        },
        "alpha": text(alpha),
        "exact_checks": {
            "global_criticality": "sum_j q_j dim(H_j) = 3*(2/3)*1 = 2 = dim(H)",
            "threshold_check": f"5*alpha^2 = {text(threshold)} < 1",
            "one_dimensional_subspaces": (
                "For a unit (x,y), if two of |x|, |y|, |x-y| are <= alpha, then respectively "
                "x^2+y^2 <= 2 alpha^2, x^2+y^2 <= alpha^2+(2 alpha)^2, or the symmetric bound; "
                "each is <= 5 alpha^2 < 1. Hence at least two restricted maps have singular value > alpha, "
                "so essential acuity is at least 2*(2/3)=4/3 >= 1."
            ),
            "zero_and_full_subspaces": (
                "W=0 is immediate. For W=R^2, the three map singular values are 1, 1, sqrt(2), "
                "all > alpha because 5*alpha^2 < 1; acuity is 2."
            ),
            "conclusion": "The datum is alpha-perceptive for the common threshold alpha.",
        },
        "theorem_application": {
            "source": "Bénard--He, Effective Brascamp--Lieb inequalities, arXiv:2511.11091v2 (2026-04-09), Theorem 1.1 and proof in §5.2.",
            "E_D": "(2/3)^(-1/3) cubed = 3/2",
            "bound": f"BL(D) <= 2^(2/2) * (3/2) * alpha^(-2) = {text(upper)}",
            "upper_bound": text(upper),
        },
        "scope": (
            "A sufficient, exact-rational certificate only for the displayed continuous Euclidean Young datum. "
            "It does not enumerate all subspaces for arbitrary data, search alpha, compute an optimal BL constant, "
            "or verify a discrete/finite HBL presentation."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
