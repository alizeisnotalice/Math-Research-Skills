#!/usr/bin/env python3
"""Certify a finite rational product-of-powers identity exactly.

The program uses formal prime-log coefficient vectors.  It does not evaluate
transcendental logarithms numerically.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(raw: object, label: str) -> Q:
    if type(raw) is int:
        return Q(raw)
    if isinstance(raw, str):
        try:
            return Q(raw)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"{label} must be an integer or rational string") from exc
    raise ValueError(f"{label} must be an integer or rational string")


def factor_integer(number: int) -> dict[int, int]:
    if number < 1:
        raise ValueError("factorization expects a positive integer")
    answer: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            answer[divisor] = answer.get(divisor, 0) + 1
            number //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if number > 1:
        answer[number] = answer.get(number, 0) + 1
    return answer


def log_rational(value: Q) -> dict[int, int]:
    if value <= 0:
        raise ValueError("formal logarithms require positive rationals")
    answer = factor_integer(value.numerator)
    for prime, exponent in factor_integer(value.denominator).items():
        answer[prime] = answer.get(prime, 0) - exponent
        if answer[prime] == 0:
            del answer[prime]
    return answer


def add_term(form: defaultdict[int, Q], coefficient: Q, value: Q) -> None:
    for prime, exponent in log_rational(value).items():
        form[prime] += coefficient * exponent
        if not form[prime]:
            del form[prime]


def serialise(form: dict[int, Q]) -> list[dict[str, str]]:
    return [{"prime": str(prime), "coefficient": text(coefficient)}
            for prime, coefficient in sorted(form.items())]


def entropy(distribution: list[Q]) -> dict[int, Q]:
    answer: defaultdict[int, Q] = defaultdict(Q)
    for mass in distribution:
        add_term(answer, -mass, mass)
    return dict(answer)


def divergence(left: list[Q], right: list[Q]) -> dict[int, Q]:
    answer: defaultdict[int, Q] = defaultdict(Q)
    for mass, base in zip(left, right, strict=True):
        add_term(answer, mass, mass)
        add_term(answer, -mass, base)
    return dict(answer)


def linear_combine(*terms: tuple[Q, dict[int, Q]]) -> dict[int, Q]:
    answer: defaultdict[int, Q] = defaultdict(Q)
    for multiplier, form in terms:
        for prime, coefficient in form.items():
            answer[prime] += multiplier * coefficient
            if not answer[prime]:
                del answer[prime]
    return dict(answer)


def probability_vector(raw: object, label: str) -> list[Q]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{label} must be a nonempty list")
    result = [rational(value, f"{label}[{index}]") for index, value in enumerate(raw)]
    if any(value <= 0 for value in result):
        raise ValueError(f"{label} must be strictly positive for integer powers and exact logs")
    if sum(result, Q()) != 1:
        raise ValueError(f"{label} must sum exactly to 1")
    return result


def certificate(payload: dict[str, Any]) -> dict[str, object]:
    if not isinstance(payload, dict) or set(payload) != {"priors", "exponents", "candidate"}:
        raise ValueError("input needs exactly priors, exponents and candidate")
    raw_priors = payload["priors"]
    raw_exponents = payload["exponents"]
    if not isinstance(raw_priors, list) or not raw_priors:
        raise ValueError("priors must be a nonempty list of probability vectors")
    if not isinstance(raw_exponents, list) or len(raw_exponents) != len(raw_priors):
        raise ValueError("exponents must have the same length as priors")
    if any(type(value) is not int for value in raw_exponents):
        raise ValueError("exponents must be integers")
    priors = [probability_vector(row, f"priors[{index}]") for index, row in enumerate(raw_priors)]
    size = len(priors[0])
    if any(len(row) != size for row in priors):
        raise ValueError("all priors must have the same support size")
    candidate = probability_vector(payload["candidate"], "candidate")
    if len(candidate) != size:
        raise ValueError("candidate must have the same support size as priors")
    exponents: list[int] = list(raw_exponents)

    raw_weights = [Q(1) for _ in range(size)]
    for prior, exponent in zip(priors, exponents, strict=True):
        for index, value in enumerate(prior):
            raw_weights[index] *= value ** exponent
    normalizer = sum(raw_weights, Q())
    if normalizer <= 0:
        raise AssertionError("strict positivity makes the exact normalizer positive")
    pooled = [value / normalizer for value in raw_weights]

    minus_log_z: defaultdict[int, Q] = defaultdict(Q)
    add_term(minus_log_z, -Q(1), normalizer)
    candidate_to_pool = divergence(candidate, pooled)
    left = linear_combine((Q(1), dict(minus_log_z)), (Q(1), candidate_to_pool))
    right_terms: list[tuple[Q, dict[int, Q]]] = [
        (Q(exponent), divergence(candidate, prior))
        for exponent, prior in zip(exponents, priors, strict=True)
    ]
    right_terms.append((Q(sum(exponents) - 1), entropy(candidate)))
    right = linear_combine(*right_terms)
    if left != right:
        raise AssertionError("formal logarithm coefficient identity failed")

    simplex = sum(exponents) == 1 and all(exponent >= 0 for exponent in exponents)
    coincidence = all(exponent >= 0 for exponent in exponents)
    sum_exponents = sum(exponents)
    normalized_weights = None
    normalized_reason = None
    if sum_exponents > 0 and coincidence:
        normalized_weights = [text(Q(exponent, sum_exponents)) for exponent in exponents]
        if not simplex:
            normalized_reason = ("The source's normalized weights are rational, but their product-of-fractional-powers "
                                 "pool need not be rational. This integer-exponent certificate does not claim it.")
    else:
        normalized_reason = "Normalization as barycenter weights needs nonnegative exponents with positive total."

    return {
        "status": "verified-finite-log-linear-pool",
        "claim_scope": "finite strictly positive rational priors, a strictly positive rational candidate, and integer exponents only",
        "support_size": size,
        "exponents": exponents,
        "sum_exponents": sum_exponents,
        "raw_product_weights": [text(value) for value in raw_weights],
        "normalizer": text(normalizer),
        "pooled_distribution": [text(value) for value in pooled],
        "normalizer_is_exact_coincidence_probability": coincidence,
        "coincidence_gate_reason": ("all exponents are nonnegative integer multiplicities" if coincidence
                                    else "negative exponent prevents a coincidence-count interpretation"),
        "simplex_kl_barycenter_gate": simplex,
        "simplex_kl_barycenter_reason": ("integer exponents already form probability weights" if simplex
                                          else "the exact raw pool is not the source's simplex KL barycenter"),
        "normalized_exponent_weights": normalized_weights,
        "normalized_pool_not_executed_reason": normalized_reason,
        "minus_log_normalizer_prime_log_form": serialise(dict(minus_log_z)),
        "candidate_kl_to_pool_prime_log_form": serialise(candidate_to_pool),
        "left_prime_log_form": serialise(left),
        "right_prime_log_form": serialise(right),
        "identity": "-log Z + D(p||p_star) = sum_i alpha_i D(p||pi_i) + (sum_i alpha_i-1) H(p)",
        "identity_verified_by_exact_prime_log_coefficients": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(certificate(raw), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
