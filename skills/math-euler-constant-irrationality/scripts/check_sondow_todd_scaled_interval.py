#!/usr/bin/env python3
"""Exact finite R77 Todd-scaled Gregory interval certificates.

The checker constructs the R77 translated log-free telescope itself.  It does
not accept a floating approximation, an asserted error estimate, or a claimed
multiplier from its input: all three are reconstructed using integers and
``fractions.Fraction``.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import comb, factorial, floor, gcd, isqrt, prod
from pathlib import Path
import sys
from typing import Any


Q = Fraction
sys.set_int_max_str_digits(0)
MODE = "sondow_todd_scaled_interval"
METHOD = "r77_todd_scaled_gregory_v1"


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def factor(n: int) -> dict[int, int]:
    answer: dict[int, int] = {}
    for p in primes_through(isqrt(n)):
        while n % p == 0:
            answer[p] = answer.get(p, 0) + 1
            n //= p
    if n > 1:
        answer[n] = answer.get(n, 0) + 1
    return answer


def harmonic(n: int) -> Q:
    return sum((Q(1, j) for j in range(1, n + 1)), Q())


def anchor_root(center: int) -> int:
    return (1 + isqrt(4 * center)) // 2


def centered_weights(center: int) -> dict[int, int]:
    """The signed, logarithm-free R74 telescope used by R77."""
    m = anchor_root(center)
    if m < 2:
        raise ArithmeticError("translated centre is too small")
    h = (m - 1).bit_length()
    weights: Counter[int] = Counter({m * m: 1})
    for k in range(m, 2 * m):
        t = (4 * center + 2 * k + 1) // (4 * k + 2)
        coefficient = -2 * h + 2 * (k < 2**h)
        weights[(k + 1) * t] += coefficient
        weights[k * t] -= coefficient
    answer = {n: w for n, w in sorted(weights.items()) if w}
    if sum(answer.values()) != 1:
        raise ArithmeticError("the telescope endpoint coefficient is not one")
    rows: Counter[int] = Counter()
    for n, w in answer.items():
        for p, exponent in factor(n).items():
            rows[p] += w * exponent
    if any(rows.values()):
        raise ArithmeticError("a prime logarithm row did not cancel")
    return answer


def grid_start(index: int, weight: int, first: int) -> int:
    return first if (weight > 0) == ((index - first) % 2 == 0) else first + 1


def gregory(degree: int) -> list[Q]:
    coefficients = [Q(1)]
    for j in range(1, degree + 1):
        coefficients.append(-sum((Q((-1) ** i, i + 1) * coefficients[j - i]
                                  for i in range(1, j + 1)), Q()))
    return coefficients


def interpolant(degree: int, weights: dict[int, int], first: int) -> Q:
    coefficients = gregory(degree)
    common = 1
    for coefficient in coefficients:
        common = common * coefficient.denominator // gcd(common, coefficient.denominator)
    numerators = [int(common * coefficient) for coefficient in coefficients]
    total = Q()
    for start in (first, first + 1):
        group = [(n - start, w) for n, w in weights.items()
                 if grid_start(n, w, first) == start]
        if not group:
            continue
        if any(shift < 0 or shift >= degree for shift, _ in group):
            raise ArithmeticError("a selected cell lies outside its translated grid")
        total += sum(w for _, w in group) * harmonic(start - 1)
        shifts = [sum(w * comb(shift, order) for shift, w in group if shift >= order)
                  for order in range(1 + max(shift for shift, _ in group))]
        for order in range(1, degree + 1):
            moment = sum(shifts[i] * numerators[order - i]
                         for i in range(min(order + 1, len(shifts))))
            total += Q((-1) ** (order - 1) * moment,
                       common * order * comb(start + order - 1, order))
    return total


def positive_bounds(degree: int, weights: dict[int, int], first: int) -> tuple[Q, Q]:
    lower = upper = Q()
    for n, weight in weights.items():
        start = grid_start(n, weight, first)
        left, right = n - start, start + degree - n - 1
        if min(left, right) < 0:
            raise ArithmeticError("a selected cell has no full interpolation interval")
        scale = Q(abs(weight) * factorial(left) * factorial(right),
                  6 * prod(range(start, start + degree + 1)))
        lower += scale * min(left + 1, right + 1) / (n + 1)
        upper += scale * 3 * max(left + 1, right + 1) / n * Q(start + degree, degree)
    if not Q() < lower < upper:
        raise ArithmeticError("positive error bounds are not strictly ordered")
    return lower, upper


def todd(degree: int) -> tuple[int, dict[str, str]]:
    powers = {str(p): str(degree // (p - 1)) for p in primes_through(degree + 1)}
    value = prod(int(p) ** int(exponent) for p, exponent in powers.items())
    if value % factorial(degree):
        raise ArithmeticError("the Todd multiplier did not clear L!")
    return value, powers


def floor_log2(value: Q) -> int:
    if value <= 0:
        raise ValueError("a positive value is required")
    numerator, denominator = value.numerator, value.denominator
    candidate = numerator.bit_length() - denominator.bit_length()
    if candidate >= 0:
        return candidate if numerator >= denominator << candidate else candidate - 1
    return candidate if (numerator << -candidate) >= denominator else candidate - 1


def interval_integers(lower: Q, upper: Q) -> list[int]:
    first = -((-lower.numerator) // lower.denominator)
    last = upper.numerator // upper.denominator
    return list(range(first, last + 1))


def rounded(value: Q) -> int:
    return floor(value + Q(1, 2))


def one(degree: int) -> dict[str, Any]:
    start = 3 * degree * degree // 20
    weights = centered_weights(start + degree // 2)
    approximation = interpolant(degree, weights, start)
    lower, upper = positive_bounds(degree, weights, start)
    multiplier, prime_exponents = todd(degree)
    scaled_approximation = multiplier * approximation
    left = scaled_approximation + multiplier * lower
    right = scaled_approximation + multiplier * upper
    hits = interval_integers(left, right)
    if right - left >= 1:
        raise ArithmeticError("finite target interval is too wide for this checker")
    return {
        "degree_L": degree,
        "grid_start_b": start,
        "telescope_center": start + degree // 2,
        "weight_count": len(weights),
        "weight_norm": str(sum(abs(w) for w in weights.values())),
        "support": [min(weights), max(weights)],
        "approximant_A": qtext(approximation),
        "strict_remainder": {
            "object": "gamma-A_L",
            "strict_lower": qtext(lower),
            "strict_upper": qtext(upper),
            "log2_floors": [floor_log2(lower), floor_log2(upper)],
        },
        "todd_multiplier_T_L": {
            "value": str(multiplier),
            "bit_length": multiplier.bit_length(),
            "prime_exponents": prime_exponents,
            "factorial_L_divides_T_L": True,
        },
        "scaled_error": {
            "object": "T_L*(gamma-A_L)",
            "strict_lower": qtext(multiplier * lower),
            "strict_upper": qtext(multiplier * upper),
            "log2_floors": [floor_log2(multiplier * lower), floor_log2(multiplier * upper)],
        },
        "closed_target_interval_J_L": {
            "object": "[T_L*(A_L+l_L), T_L*(A_L+u_L)]",
            "lower": qtext(left),
            "upper": qtext(right),
            "width_log2_floor": floor_log2(right - left),
            "integer_occupancy": {"count": len(hits), "integers": [str(z) for z in hits]},
            "strict_containment": "T_L*gamma lies strictly between these rational endpoints",
        },
        "nearest_integer_Z_L": str(rounded(scaled_approximation)),
    }


def require_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    allowed = {
        "scaled_error_log2_floors": result["scaled_error"]["log2_floors"],
        "integer_count": result["closed_target_interval_J_L"]["integer_occupancy"]["count"],
    }
    if "adjacent_rounding_difference" in result:
        allowed["adjacent_rounding_difference"] = result["adjacent_rounding_difference"]["difference"]
        allowed["adjacent_multiplier"] = result["adjacent_rounding_difference"]["multiplier"]
    if set(expected) - set(allowed):
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if allowed[key] != value:
            raise AssertionError(f"expected {key}={value!r}, observed {allowed[key]!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "method", "degree", "start", "previous_degree", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input may contain only mode, method, degree, start, previous_degree, and expected")
    if raw.get("mode") != MODE or raw.get("method") != METHOD:
        raise ValueError(f"mode must be {MODE} and method must be {METHOD}")
    degree, start = raw.get("degree"), raw.get("start")
    if type(degree) is not int or not 40 <= degree <= 512:
        raise ValueError("degree must be an integer in 40..512")
    intended_start = 3 * degree * degree // 20
    if type(start) is not int or start != intended_start:
        raise ValueError("start is required and must equal floor(3*degree^2/20)")
    result = one(degree)
    previous = raw.get("previous_degree")
    if previous is not None:
        if type(previous) is not int or previous != degree - 1 or previous < 40:
            raise ValueError("previous_degree, when supplied, must equal degree-1 and be at least 40")
        prior = one(previous)
        current_multiplier = int(result["todd_multiplier_T_L"]["value"])
        prior_multiplier = int(prior["todd_multiplier_T_L"]["value"])
        ratio = current_multiplier // prior_multiplier
        if ratio * prior_multiplier != current_multiplier:
            raise ArithmeticError("adjacent Todd multipliers are not nested")
        predicted = prod(p for p in primes_through(degree + 1) if degree % (p - 1) == 0)
        if ratio != predicted:
            raise ArithmeticError("adjacent Todd multiplier does not match its divisor formula")
        difference = int(result["nearest_integer_Z_L"]) - ratio * int(prior["nearest_integer_Z_L"])
        result["adjacent_rounding_difference"] = {
            "previous_degree": previous,
            "multiplier": str(ratio),
            "formula": "product_{p-1 divides L} p",
            "previous_Z": prior["nearest_integer_Z_L"],
            "current_Z": result["nearest_integer_Z_L"],
            "difference": str(difference),
            "finite_scope": "One nonzero (or zero) difference is evidence only; irrationality requires infinitely many nonzero differences.",
        }
    result.update({
        "status": "finite_todd_scaled_interval_certified",
        "claim_scope": (
            "Exact finite R77 certificate.  An empty closed J_L excludes only rational denominators dividing this finite T_L.  "
            "The equivalence with gamma irrationality requires infinitely many empty intervals (equivalently, infinitely many nonzero adjacent rounding differences)."
        ),
        "construction": "b=floor(3*L^2/20), signed R74 telescope, two Gregory grids b and b+1",
        "source_assumption": "The R77 eventual e^{-L/6} theorem is not asserted at this finite L; only the displayed exact rational bounds are certified.",
    })
    require_expected(raw.get("expected"), result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(certificate(json.loads(args.input.read_text(encoding="utf-8"))), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError, ValueError) as error:
        print(f"certificate rejected: {error}", file=sys.stderr)
        raise SystemExit(2)
