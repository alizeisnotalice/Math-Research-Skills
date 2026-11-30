#!/usr/bin/env python3
"""Certify a finite signed beta-model enclosure for a Sondow block.

This program is deliberately a finite test.  A strict interval separated from
the explicit error proves the sign of the particular integral combination;
an interval meeting the error band is reported as inconclusive.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from functools import cache
from itertools import accumulate
from math import comb, factorial, lcm
from pathlib import Path
from typing import Any

Q = Fraction


def as_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    return value


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


@cache
def d_2j(j: int) -> int:
    return lcm(*range(1, 2 * j + 1))


@cache
def beta(j: int) -> Q:
    return Q(1, ((2 * j + 1) * comb(2 * j, j)) ** 2)


@cache
def even_moment(j: int, a: int) -> Q:
    answer = Q(1)
    for i in range(1, a + 1):
        answer *= Q(2 * i - 1, 2 * j + 2 * i + 1)
    return answer


@cache
def geometric_moment(m: int) -> Q:
    """Moment of P(G=k)=3/(4^(k+1)), k>=0."""
    if m == 0:
        return Q(1)
    return sum((Q(comb(m, h)) * geometric_moment(h) for h in range(m)), Q()) / 3


@cache
def binomial_monomials(degree: int) -> tuple[Q, ...]:
    """Monomial coefficients of binom(t, degree), in increasing order."""
    coefficients = [Q(1)]
    for r in range(degree):
        next_coefficients = [Q()] * (len(coefficients) + 1)
        for power, coefficient in enumerate(coefficients):
            next_coefficients[power] -= Q(r, r + 1) * coefficient
            next_coefficients[power + 1] += coefficient / (r + 1)
        coefficients = next_coefficients
    return tuple(coefficients)


def mul_poly(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    answer = [Q()] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i + j] += x * y
    return tuple(answer)


def error_bound(n: int, order: int) -> Q:
    if order == 0:
        return Q(2, 2 * n + 3)
    result = Q(15, 19 * 21)
    for r in range(order + 1):
        result *= Q(19 + 2 * r, 2 * n + 3 + 2 * r)
    return result


def log4_interval(bits: int) -> tuple[Q, Q, int]:
    """A rational enclosure from 4*atanh(1/3), with a positive tail."""
    terms = 1
    while True:
        lower = sum((Q(4, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(terms)), Q())
        upper = lower + Q(9, 2 * (2 * terms + 1) * 3 ** (2 * terms + 1))
        if upper - lower <= Q(1, 2 ** bits):
            return lower, upper, terms
        terms += 1


def interval_poly(coefficients: list[Q], bits: int) -> tuple[Q, Q, dict[str, int]]:
    log_lower, log_upper, terms = log4_interval(bits)
    x_lower, x_upper = Q(1, log_upper), Q(1, log_lower)
    lower = upper = Q()
    for coefficient in reversed(coefficients):
        products = (lower * x_lower, lower * x_upper, upper * x_lower, upper * x_upper)
        lower, upper = coefficient + min(products), coefficient + max(products)
    return lower, upper, {"log4_atanh_terms": terms, "requested_bits": bits}


def parse(path: Path) -> tuple[int, list[int], int, int]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON value must be an object")
    n = as_int(payload.get("N"), "N")
    q = as_int(payload.get("q"), "q")
    bits = as_int(payload.get("bits", 96), "bits")
    raw = payload.get("weights")
    if not isinstance(raw, list):
        raise ValueError("weights must be a dense integer list indexed from N")
    raw_weights = [as_int(value, f"weights[{i}]") for i, value in enumerate(raw)]
    if n < 8:
        raise ValueError("require N >= 8")
    range_payload = payload.get("range", {})
    if range_payload is None:
        range_payload = {}
    if not isinstance(range_payload, dict):
        raise ValueError("range must be an object when supplied")
    start = as_int(range_payload.get("start", n), "range.start")
    end = as_int(range_payload.get("end", start + len(raw_weights) - 1), "range.end")
    if start < n or end < start or end > 2 * n or len(raw_weights) != end - start + 1:
        raise ValueError("weights must cover a nonempty range within N,...,2N")
    weights = [0] * (start - n) + raw_weights
    if not any(weights):
        raise ValueError("weights must be nonzero")
    if q < 0 or q > n:
        raise ValueError("require 0 <= q <= N")
    if bits < 24:
        raise ValueError("require bits >= 24")
    return n, weights, q, bits


def binomial_basis_model(n: int, weights: list[int], q: int) -> tuple[list[Q], list[Q], list[Q], Q, list[Q]]:
    """Return monomial, binomial-basis, W matrix, H, and Abel prefixes.

    The product identity binom(t,r)binom(t,s)=sum_k (r+s-k)!/
    (k!(r-k)!(s-k)!) binom(t,r+s-k) avoids forming one kernel polynomial
    for every (a,b) pair.  Its main path is cubic in q after W is assembled.
    """
    indices = list(range(n, n + len(weights)))
    scaled = [weight * d_2j(j) for j, weight in zip(indices, weights)]
    prefixes = list(accumulate(Q(value, 16 ** (j - n)) for j, value in zip(indices, scaled)))
    height = max(abs(value) for value in prefixes)

    moments = [[even_moment(j, a) for a in range(q + 1)] for j in indices]
    w = [[Q() for _ in range(q + 1)] for _ in range(q + 1)]
    for j_position, j in enumerate(indices):
        factor = Q(scaled[j_position]) * beta(j) / beta(n)
        for a in range(q + 1):
            for b in range(q + 1 - a):
                w[a][b] += factor * moments[j_position][a] * moments[j_position][b]

    basis = [Q()] * (2 * q + 1)
    for a in range(q + 1):
        for b in range(q + 1 - a):
            r, s = 2 * a, 2 * b
            for overlap in range(min(r, s) + 1):
                degree = r + s - overlap
                coefficient = Q(factorial(degree), factorial(overlap) * factorial(r - overlap) * factorial(s - overlap))
                basis[degree] += w[a][b] * coefficient

    monomial = [Q()] * (2 * q + 1)
    for degree, coefficient in enumerate(basis):
        for power, value in enumerate(binomial_monomials(degree)):
            monomial[power] += coefficient * value

    inverse_log = [Q()] * (len(monomial))
    for h in range(len(monomial)):
        inverse_log[h] = factorial(h) * sum(
            (monomial[m] * comb(m, h) * geometric_moment(m - h) for m in range(h, len(monomial))),
            Q(),
        )
    return inverse_log, basis, [entry for row in w for entry in row], height, prefixes


def direct_inverse_log(n: int, weights: list[int], q: int) -> list[Q]:
    """Slower independent expansion, retained for fixture cross-checks."""
    indices = list(range(n, n + len(weights)))
    scaled = [weight * d_2j(j) for j, weight in zip(indices, weights)]
    monomial = [Q()] * (2 * q + 1)
    for a in range(q + 1):
        for b in range(q + 1 - a):
            coefficient = sum(
                (Q(scaled[position]) * beta(j) / beta(n) * even_moment(j, a) * even_moment(j, b)
                 for position, j in enumerate(indices)), Q()
            )
            product = mul_poly(binomial_monomials(2 * a), binomial_monomials(2 * b))
            for power, value in enumerate(product):
                monomial[power] += coefficient * value
    return [
        factorial(h) * sum((monomial[m] * comb(m, h) * geometric_moment(m - h)
                            for m in range(h, len(monomial))), Q())
        for h in range(len(monomial))
    ]


def arithmetic_data(n: int, weights: list[int]) -> dict[str, Any]:
    """Invoke the existing exact dense-row implementation, when requested."""
    from sondow_dense_kernel import integer_linear_form, integer_row, independent_integer_row

    index_weights = {n + offset: value for offset, value in enumerate(weights)}
    rows = {j: integer_row(j) for j in index_weights}
    if not all(rows[j] == independent_integer_row(j) for j in rows):
        raise ArithmeticError("existing dense checker disagreed with its independent row evaluation")
    residual: dict[int, int] = {}
    for j, coefficient in index_weights.items():
        for prime, exponent in rows[j].items():
            residual[prime] = residual.get(prime, 0) + coefficient * exponent
    residual = {prime: exponent for prime, exponent in residual.items() if exponent}
    a, b = integer_linear_form(index_weights)
    return {
        "used_existing_dense_checker": True,
        "prime_rows_recomputed_independently": True,
        "exact_log_cancellation": not residual,
        "nonzero_log_residual_by_prime": {str(p): residual[p] for p in sorted(residual)},
        "integer_form_a": a,
        "integer_form_b": b,
        "effective_form": "R = B*gamma - A" if not residual else "logarithmic residual remains; no B*gamma-A form certified",
    }


def certificate(path: Path, cross_check: bool, include_arithmetic: bool) -> dict[str, Any]:
    n, weights, q, bits = parse(path)
    coefficients, basis, _flat_w, height, prefixes = binomial_basis_model(n, weights, q)
    if cross_check and direct_inverse_log(n, weights, q) != coefficients:
        raise ArithmeticError("independent direct beta-polynomial expansion disagreed")
    lower, upper, precision = interval_poly(coefficients, bits)
    normalized_lower, normalized_upper = lower / height, upper / height
    epsilon = error_bound(n, q)
    if normalized_lower > epsilon:
        certified_sign = 1
        status = "strict_positive_sign_certified"
    elif normalized_upper < -epsilon:
        certified_sign = -1
        status = "strict_negative_sign_certified"
    else:
        certified_sign = None
        status = "within_error_band_inconclusive"
    result: dict[str, Any] = {
        "source": "Sondow signed beta-model finite Taylor enclosure; see references/signed-beta-certificate.md",
        "input": {"N": n, "J": n + len(weights) - 1, "q": q, "weights": weights, "bits": bits},
        "normalization": "R / ((4/(3 log(4))) * beta_N * H)",
        "effective_integral_form": "R = sum_j v_j d_(2j) I_j",
        "abel_prefixes_s_j": [text(value) for value in prefixes],
        "H": text(height),
        "model_interval_div_H": {"lower": text(normalized_lower), "upper": text(normalized_upper)},
        "explicit_error_epsilon": text(epsilon),
        "enclosure_of_normalized_R": {
            "lower": text(normalized_lower - epsilon),
            "upper": text(normalized_upper + epsilon),
        },
        "certified_sign_of_R": certified_sign,
        "sign_status": status,
        "nonzero_integral_certified": certified_sign is not None,
        "independent_polynomial_cross_check": cross_check,
        "precision": precision,
        "binomial_basis_degree": len(basis) - 1,
        "scope": (
            "This is a finite enclosure for one supplied signed block. A strict sign gives a nonzero R for that block. "
            "It does not provide an infinite family, prove gamma irrational, or produce an integral B*gamma-A form unless "
            "the optional exact logarithm-cancellation check passes."
        ),
    }
    if include_arithmetic:
        arithmetic = arithmetic_data(n, weights)
        cancelled = arithmetic["exact_log_cancellation"]
        nonzero_pair = any(arithmetic[field] for field in ("integer_form_a", "integer_form_b"))
        if cancelled and not nonzero_pair and certified_sign is not None:
            raise ArithmeticError("strict beta sign contradicts the exact zero integer form")
        arithmetic["effective_integer_pair"] = cancelled and nonzero_pair
        arithmetic["certified_nonzero_integer_linear_form"] = cancelled and nonzero_pair and certified_sign is not None
        result["arithmetic"] = arithmetic
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate_json", type=Path)
    parser.add_argument("--cross-check", action="store_true", help="compare with a slower direct polynomial expansion")
    parser.add_argument("--arithmetic", action="store_true", help="also run the existing exact dense log-row checker")
    parser.add_argument("--require-strict-sign", action="store_true")
    parser.add_argument("--require-inconclusive", action="store_true")
    arguments = parser.parse_args()
    try:
        result = certificate(arguments.certificate_json, arguments.cross_check, arguments.arithmetic)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    if arguments.require_strict_sign and result["certified_sign_of_R"] is None:
        return 1
    if arguments.require_inconclusive and result["certified_sign_of_R"] is not None:
        return 1
    return 0


if __name__ == "__main__":
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    raise SystemExit(main())
