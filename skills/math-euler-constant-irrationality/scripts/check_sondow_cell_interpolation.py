#!/usr/bin/env python3
"""Exact signed-cell interpolation and finite Todd-rounding certificates.

This is a compact replay of the R70--R72 construction.  It accepts only
explicit integer cells.  Its factorial bounds certify the *raw* positive
remainder ``B*gamma-A``; Todd rounding, when requested, is reported
separately as a correction of the rational approximant.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
import json
from math import comb, factorial, isqrt, prod
from pathlib import Path
import re
from typing import Any


Q = Fraction
INTEGER = re.compile(r"0|-?[1-9][0-9]*")
RATIONAL = re.compile(r"(?:0|-?[1-9][0-9]*)(?:/[1-9][0-9]*)?")


def text(value: Q | int) -> str:
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def integer(raw: Any, label: str) -> int:
    if not isinstance(raw, str) or INTEGER.fullmatch(raw) is None:
        raise ValueError(f"{label} must be a canonical integer string")
    return int(raw)


def rational(raw: Any, label: str) -> Q:
    if not isinstance(raw, str) or RATIONAL.fullmatch(raw) is None:
        raise ValueError(f"{label} must be a canonical rational string")
    return Q(raw)


def primes_through(limit: int) -> list[int]:
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def factors(value: int) -> dict[int, int]:
    if value < 1:
        raise ValueError("cell indices must be positive")
    result: dict[int, int] = {}
    remaining = value
    for p in primes_through(isqrt(remaining) + 1):
        if p * p > remaining:
            break
        while remaining % p == 0:
            result[p] = result.get(p, 0) + 1
            remaining //= p
    if remaining > 1:
        result[remaining] = result.get(remaining, 0) + 1
    return result


def valuation(value: int, p: int) -> int:
    """Return v_p(value) for a positive integer and a prime p."""
    if value <= 0 or p < 2:
        raise ValueError("valuation expects a positive value and p>=2")
    exponent = 0
    while value % p == 0:
        exponent += 1
        value //= p
    return exponent


def prime(value: int) -> bool:
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


@cache
def harmonic(n: int) -> Q:
    if n < 0:
        raise ValueError("harmonic index must be nonnegative")
    return sum((Q(1, j) for j in range(1, n + 1)), Q())


@cache
def gregory(degree: int) -> tuple[Q, ...]:
    """Coefficients of z/log(1+z), through the requested degree."""
    if degree < 1:
        raise ValueError("degree must be positive")
    coeff = [Q(1)]
    for j in range(1, degree + 1):
        coeff.append(-sum((Q((-1) ** i, i + 1) * coeff[j - i]
                           for i in range(1, j + 1)), Q()))
    return tuple(coeff)


def grid_start(n: int, weight: int) -> int:
    return 1 if (-1) ** (n - 1) * weight > 0 else 2


def interpolant(degree: int, n: int, start: int) -> Q:
    """Integral of the harmonic-number interpolation polynomial on [n,n+1]."""
    g = gregory(degree)
    shifts = [comb(n - start, i) for i in range(min(degree, n - start) + 1)]
    moments = [sum((value * g[j - i] for i, value in enumerate(shifts[:j + 1])), Q())
               for j in range(degree + 1)]
    return harmonic(start - 1) + sum(((-1) ** (j - 1) * moments[j]
                                       / (j if start == 1 else j * (j + 1))
                                       for j in range(1, degree + 1)), Q())


def factorial_bounds(degree: int, n: int, start: int) -> tuple[Q, Q]:
    """Strict one-cell lower/upper bounds from the positive resolvent tail."""
    left, right = n - start, start + degree - n - 1
    if min(left, right) < 0:
        raise ValueError("every cell must lie strictly inside its interpolation grid")
    denominator = 6 * prod(range(start, start + degree + 1))
    lower = Q(factorial(left) * factorial(right), (n + 1) * denominator)
    upper = Q(factorial(left + 1) * factorial(right + 1), n * denominator) * Q(degree + start, degree)
    return lower, upper


@cache
def todd_denominator(degree: int) -> int:
    if degree < 1:
        raise ValueError("Todd degree must be positive")
    return prod(p ** (degree // (p - 1)) for p in primes_through(degree + 1))


def todd_grid(degree: int) -> tuple[list[Q], list[Q]]:
    """R72 central virtual generators and original-cell generators."""
    row = list(gregory(degree))
    central = [Q()] * (degree + 1)
    actual: list[Q] = []
    for t in range(degree):
        actual.append(abs(row[degree]))
        for j in (2 * t + 1, 2 * t + 2):
            if j <= degree:
                central[j] = abs(row[j])
        row = [row[0]] + [row[j] + row[j - 1] for j in range(1, degree + 1)]
    return central, actual


def mod_prime(value: Q, p: int) -> int:
    if value.denominator % p == 0:
        raise ArithmeticError("CRT stage retained a forbidden prime in its denominator")
    return value.numerator * pow(value.denominator, -1, p) % p


def todd_representation(degree: int, target: Q) -> list[int]:
    """R72 decreasing-level CRT construction of a normalized Todd target."""
    if not Q() <= target < 1 or todd_denominator(degree) % target.denominator:
        raise ValueError("target is outside the normalized Todd grid")
    central, actual = todd_grid(degree)
    remaining = target
    digits = [0] * (degree + 1)
    primes = primes_through(degree + 1)
    for j in range(degree, 0, -1):
        digit, modulus = 0, 1
        for p in primes:
            if j % (p - 1):
                continue
            power = p ** (j // (p - 1))
            residue = (mod_prime(remaining * power, p)
                       * pow(mod_prime(central[j] * power, p), -1, p)) % p
            digit += modulus * ((residue - digit) * pow(modulus, -1, p) % p)
            modulus *= p
        digits[j] = digit
        remaining -= digit * central[j]
    if remaining.denominator != 1 or central[1] != Q(1, 2):
        raise ArithmeticError("Todd CRT did not reach an integral final residual")
    digits[1] += 2 * int(remaining)
    coefficients = [0] * degree
    for j in range(1, degree + 1):
        if digits[j]:
            start = (j - 1) // 2
            for index in range(degree - j + 1):
                coefficients[start + index] += digits[j] * comb(degree - j, index)
    if sum(Q(c) * value for c, value in zip(coefficients, actual)) != target:
        raise ArithmeticError("expanded Todd coefficients do not reconstruct the target")
    return coefficients


def denominator_prime_gate(degree: int, endpoint: int, approximant: Q, p: int) -> dict[str, Any]:
    """Finite R71 dominance gate for the denominator of the reduced A."""
    if type(p) is not int or p < 2:
        raise ValueError("denominator_prime must be an integer at least 2")
    is_prime = prime(p)
    basic = {
        "p_is_prime": is_prime,
        "p_divides_degree": degree % p == 0,
        "p_minus_1_divides_degree": degree % (p - 1) == 0,
        "p_coprime_to_endpoint_B": endpoint % p != 0,
    }
    output: dict[str, Any] = {
        "p": p,
        "conditions": basic,
        "actual_reduced_denominator_v_p": (str(valuation(approximant.denominator, p)) if is_prime else None),
        "scope": "R71 finite Newton-pole dominance test for this already-replayed rational A",
    }
    if not all(basic.values()):
        output.update({
            "status": "not_applicable",
            "reason": "R71 requires prime p|L, p-1|L, and p not dividing B",
        })
        return output
    predicted = degree // (p - 1) + valuation(degree, p)
    competitors = [degree_index // (p - 1) + valuation(degree_index * (degree_index + 1), p)
                   for degree_index in range(1, degree)]
    competing_max = max(competitors, default=-1)
    places = [degree_index for degree_index, value in enumerate(competitors, 1) if value == competing_max]
    output.update({
        "predicted_reduced_denominator_v_p": str(predicted),
        "max_competing_Newton_pole": str(competing_max),
        "max_competing_degrees": places,
    })
    if competing_max >= predicted:
        output.update({
            "status": "tied_or_insufficient_gate",
            "reason": "the strict R71 dominance inequality fails, so no valuation theorem is invoked",
        })
        return output
    actual = valuation(approximant.denominator, p)
    if actual != predicted:
        raise ArithmeticError("strict R71 gate prediction disagrees with the reduced rational denominator")
    output.update({
        "status": "strict_R71_gate_certified",
        "strict_dominance": True,
        "prediction_matches_actual": True,
    })
    return output


def parse_cells(raw: Any, degree: int) -> tuple[list[tuple[int, int, int]], int, dict[str, int]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("cells must be a nonempty list")
    cells: list[tuple[int, int, int]] = []
    log_rows: Counter[int] = Counter()
    total = 0
    seen: set[int] = set()
    for index, row in enumerate(raw):
        if not isinstance(row, dict) or set(row) != {"n", "weight"}:
            raise ValueError(f"cells[{index}] must contain exactly n and weight")
        n, weight = row["n"], integer(row["weight"], f"cells[{index}].weight")
        if type(n) is not int or n < 2 or not weight:
            raise ValueError(f"cells[{index}] has an invalid n or zero weight")
        if n in seen:
            raise ValueError("combine weights at a shared cell before certification")
        seen.add(n)
        start = grid_start(n, weight)
        if not start <= n < start + degree:
            raise ValueError(f"cell {n} is not in the strict interior of its selected grid")
        total += weight
        for p, exponent in factors(n).items():
            log_rows[p] += weight * exponent
        cells.append((n, weight, start))
    if total <= 0:
        raise ValueError("the total endpoint coefficient B must be positive")
    rows = {str(p): exponent for p, exponent in sorted(log_rows.items())}
    if any(rows.values()):
        raise ValueError("prime-log cancellation failed")
    return cells, total, rows


def assert_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    allowed = {"approximant", "raw_remainder_lower", "raw_remainder_upper", "corrected_rational",
               "todd_target", "integer_scaled_residual_lower", "integer_scaled_residual_upper",
               "denominator_prime_actual_v_p"}
    if set(expected) - allowed:
        raise ValueError("expected contains an unsupported assertion")
    observed = {
        "approximant": result["approximant"],
        "raw_remainder_lower": result["raw_remainder"]["strict_lower"],
        "raw_remainder_upper": result["raw_remainder"]["strict_upper"],
    }
    if "todd_rounding" in result:
        rounded = result["todd_rounding"]
        observed.update({
            "corrected_rational": rounded["corrected_rational"],
            "todd_target": rounded["normalized_fractional_target"],
            "integer_scaled_residual_lower": rounded["integer_scaled_residual"]["strict_lower"],
            "integer_scaled_residual_upper": rounded["integer_scaled_residual"]["strict_upper"],
        })
    if "denominator_prime_gate" in result:
        observed["denominator_prime_actual_v_p"] = result["denominator_prime_gate"]["actual_reduced_denominator_v_p"]
    for key, value in expected.items():
        if not isinstance(value, str) or observed.get(key) != value:
            raise AssertionError(f"expected {key}={value!r}, observed {observed.get(key)!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "degree", "cells", "todd_q", "construct_todd", "emit_coefficients",
               "denominator_prime", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed or raw.get("mode") != "signed_cells":
        raise ValueError("mode must be signed_cells and no unrecognized fields are allowed")
    degree = raw.get("degree")
    if type(degree) is not int or not 1 <= degree <= 384:
        raise ValueError("degree must be an integer in 1..384")
    cells, endpoint, logs = parse_cells(raw.get("cells"), degree)
    approximant = sum((weight * interpolant(degree, n, start) for n, weight, start in cells), Q())
    lower, upper = (sum((abs(weight) * factorial_bounds(degree, n, start)[slot]
                        for n, weight, start in cells), Q()) for slot in (0, 1))
    if not Q() < lower < upper:
        raise ArithmeticError("factorial tail bounds are not strictly ordered")
    result: dict[str, Any] = {
        "status": "signed_cell_remainder_certified",
        "claim_scope": ("Exact finite signed-cell interpolation and factorial bounds.  It does not "
                        "prove irrationality or control a reduced denominator beyond the stated Todd divisibility."),
        "degree": degree,
        "endpoint_coefficient_B": str(endpoint),
        "cells": [{"n": n, "weight": str(weight), "grid_start": start} for n, weight, start in cells],
        "prime_log_exponents": logs,
        "prime_log_cancellation": True,
        "approximant": text(approximant),
        "approximant_denominator_bits": approximant.denominator.bit_length(),
        "raw_remainder": {
            "object": f"{endpoint}*gamma - A",
            "strict_lower": text(lower),
            "strict_upper": text(upper),
            "meaning": "positive Mellin/half-line remainder before any denominator correction",
        },
    }
    if "denominator_prime" in raw:
        result["denominator_prime_gate"] = denominator_prime_gate(
            degree, endpoint, approximant, raw["denominator_prime"])
    q = raw.get("todd_q")
    construct = raw.get("construct_todd", False)
    emit = raw.get("emit_coefficients", False)
    if type(construct) is not bool or type(emit) is not bool:
        raise ValueError("construct_todd and emit_coefficients must be booleans")
    if q is not None:
        if type(q) is not int or q < 2 * degree + 1:
            raise ValueError("todd_q must be an integer at least 2*degree+1")
        todd_degree = q - 1
        large_todd = todd_denominator(2 * degree)
        if large_todd % approximant.denominator:
            raise ArithmeticError("the exact raw denominator failed the R72 Todd pole divisibility check")
        normalized = q * approximant
        a = normalized.numerator // normalized.denominator
        target = normalized - a
        todd_value = todd_denominator(todd_degree)
        if todd_value % target.denominator:
            raise ArithmeticError("the normalized fractional part is outside the stated Todd grid")
        correction = target / q
        corrected = approximant - correction
        if corrected != Q(a, q):
            raise ArithmeticError("rounding identity failed")
        rounded_lower, rounded_upper = lower + correction, upper + correction
        scaled_lower, scaled_upper = q * lower + target, q * upper + target
        rounding: dict[str, Any] = {
            "q": q,
            "raw_denominator_pole": {
                "raw_reduced_denominator": str(approximant.denominator),
                "divides_T_2L": True,
                "T_2L": str(large_todd),
                "meaning": "this is a divisibility certificate, not a claim that the raw denominator is small",
            },
            "normalized_fractional_target": text(target),
            "Todd_grid": {"degree_K": todd_degree, "T_K": str(todd_value),
                           "target_in_1_over_TK_Z": True,
                           "positive_common_kernel_available": bool(target),
                           "zero_target_uses_the_original_positive_remainder": not bool(target)},
            "correction_subtracted_from_A": text(correction),
            "corrected_rational": text(corrected),
            "corrected_residual": {
                "object": f"{endpoint}*gamma - {text(corrected)}",
                "strict_lower": text(rounded_lower),
                "strict_upper": text(rounded_upper),
                "meaning": "raw remainder plus the nonnegative rational correction",
            },
            "integer_scaled_residual": {
                "object": f"{q}*{endpoint}*gamma - {a}",
                "strict_lower": text(scaled_lower),
                "strict_upper": text(scaled_upper),
                "separate_from_raw_remainder": True,
            },
        }
        if construct:
            if todd_degree > 384:
                raise ValueError("construct_todd is limited to K<=384; Todd membership above that is still exact")
            coefficients = todd_representation(todd_degree, target)
            payload = "".join(f"{index}:{value}\n" for index, value in enumerate(coefficients))
            construction: dict[str, Any] = {
                "method": "decreasing-level CRT on virtual Todd generators, then binomial expansion",
                "verified_exact_reconstruction": True,
                "coefficient_count": len(coefficients),
                "coefficient_sha256": sha256(payload.encode()).hexdigest(),
                "coefficient_max_abs_bits": max(abs(value).bit_length() for value in coefficients),
                "coefficient_l1_bits": sum(map(abs, coefficients)).bit_length(),
            }
            if emit:
                construction["integer_translate_coefficients"] = coefficients
            rounding["finite_Todd_construction"] = construction
        result["todd_rounding"] = rounding
    elif construct or emit:
        raise ValueError("construct_todd or emit_coefficients requires todd_q")
    assert_expected(raw.get("expected"), result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="signed-cell JSON certificate input")
    args = parser.parse_args()
    raw = json.loads(args.input.read_text(encoding="utf-8"))
    print(json.dumps(certificate(raw), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError, ValueError) as error:
        print(f"certificate rejected: {error}", file=__import__("sys").stderr)
        raise SystemExit(2)
