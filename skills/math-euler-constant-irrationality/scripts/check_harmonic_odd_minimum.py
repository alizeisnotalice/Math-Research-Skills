#!/usr/bin/env python3
"""Certify an R61 odd-multiplier minimum or an R62 plateau comparison.

Input is one JSON object.  ``odd-minimum`` accepts exact rational ``A`` and
``E`` and a positive power-of-two ``S`` and returns

    min_{q odd, k integer} |q| E + |q A - S k|.

``plateau`` compares two oriented R62 primitive candidates.  It only decides
whether the two recovered rational numbers agree; it does not assert that
either candidate is shortest, nor that gamma is rational or irrational.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd, lcm
from pathlib import Path
import sys
from typing import Any

Q = Fraction


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an exact integer or p/q string")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def integer(value: Any, name: str) -> int:
    result = rational(value, name)
    if result.denominator != 1:
        raise ValueError(f"{name} must be an integer")
    return result.numerator


def power_of_two(value: Any, name: str) -> int:
    result = integer(value, name)
    if result <= 0 or result & (result - 1):
        raise ValueError(f"{name} must be a positive power of two")
    return result


def add(u: tuple[int, int, int, int], multiple: int, v: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return tuple(x + multiple * y for x, y in zip(u, v))  # type: ignore[return-value]


def dot(u: tuple[int, int, int, int], v: tuple[int, int, int, int]) -> int:
    return u[2] * v[2] + u[3] * v[3]


def floor_q(value: Q) -> int:
    return value.numerator // value.denominator


def exact_odd_minimum(A: Q, E: Q, S: int) -> tuple[Q, int, int, Q, int]:
    """Return (minimum, positive odd q, k, residual, common denominator).

    This is the R61 Gauss-reduced lattice argument, expressed wholly in
    integers.  A reduced basis has angle at least pi/3.  A one-norm minimizer
    therefore has coefficient n in {0, 1} after symmetry.  For n=1, both
    coordinate zeros bracket every piecewise-linear minimum, so the finite
    candidates below are global rather than a bounded search heuristic.
    """
    den = lcm(A.denominator, E.denominator)
    u = (1, 0, int(E * den), int(A * den))
    v = (0, 1, 0, -S * den)
    while True:
        if dot(v, v) < dot(u, u):
            u, v = v, u
        uv, uu = dot(u, v), dot(u, u)
        if 2 * abs(uv) <= uu:
            break
        nearest = (2 * uv + uu) // (2 * uu)
        v = add(v, -nearest, u)
    if abs(u[0] * v[1] - u[1] * v[0]) != 1:
        raise ArithmeticError("Gauss reduction lost unimodularity")

    candidates: list[tuple[int, int, int, int]] = [u] if u[0] % 2 else []
    step = 2 if u[0] % 2 else 1
    phase = (1 - v[0]) % step
    for coordinate in (2, 3):
        if not u[coordinate]:
            continue
        root = Q(-v[coordinate], u[coordinate])
        lower = floor_q((root - phase) / step)
        for index in (lower, lower + 1):
            candidates.append(add(v, phase + step * index, u))

    records: list[tuple[Q, int, int, Q]] = []
    for q, k, horizontal, vertical in candidates:
        if q % 2 == 0 or Q(vertical, den) != q * A - S * k:
            raise ArithmeticError("candidate did not preserve the odd lattice")
        if q < 0:
            q, k, horizontal, vertical = -q, -k, -horizontal, -vertical
        records.append((Q(abs(horizontal) + abs(vertical), den), q, k, Q(vertical, den)))
    minimum, q, k, residual = min(records)
    return minimum, q, k, residual, den


def brute_force(A: Q, E: Q, S: int, through: int) -> tuple[Q, int, int]:
    if through < 1:
        raise ValueError("brute_force_through must be at least 1")
    best: tuple[Q, int, int] | None = None
    for q in range(1, through + 1, 2):
        nearest = floor_q(q * A / S)
        for k in (nearest, nearest + 1):
            row = (q * E + abs(q * A - S * k), q, k)
            if best is None or row < best:
                best = row
    if best is None:
        raise ArithmeticError("brute force had no odd candidate")
    return best


def require_keys(raw: dict[str, Any], permitted: set[str]) -> None:
    unexpected = sorted(set(raw).difference(permitted))
    if unexpected:
        raise ValueError("unexpected key(s): " + ", ".join(unexpected))


def check_expected(result: dict[str, Any], expected: Any) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")


def odd_minimum_case(raw: dict[str, Any]) -> dict[str, Any]:
    require_keys(raw, {"mode", "A", "E", "S", "brute_force_through", "expected"})
    A, E, S = rational(raw.get("A"), "A"), rational(raw.get("E"), "E"), power_of_two(raw.get("S"), "S")
    if E <= 0:
        raise ValueError("E must be strictly positive; a zero error bound has a different periodic problem")
    minimum, q, k, residual, den = exact_odd_minimum(A, E, S)
    result: dict[str, Any] = {
        "claim_scope": "exact finite minimum for the supplied rational A, E, S; no assertion about gamma or any infinite sequence",
        "mode": "odd-minimum",
        "A": qtext(A), "E": qtext(E), "S": str(S),
        "minimum": qtext(minimum), "multiplier": str(q), "integer": str(k),
        "residual_qA_minus_Sk": qtext(residual),
        "algorithm": "Gauss-reduced integer lattice; parity-constrained semiconvergent candidates",
        "globality": "proved by reduced-basis angle and the two coordinate-zero brackets, not by a finite multiplier cutoff",
        "common_integer_denominator": str(den),
    }
    if "brute_force_through" in raw:
        through = integer(raw["brute_force_through"], "brute_force_through")
        direct = brute_force(A, E, S, through)
        if q > through or direct != (minimum, q, k):
            raise ValueError("brute_force_through did not independently reach the certified global minimizer")
        result["brute_force_check"] = {"odd_q_through": str(through), "matches_global_minimum": True}
    check_expected(result, raw.get("expected"))
    return result


def plateau_candidate(raw: Any, name: str) -> tuple[int, int, int, int]:
    if not isinstance(raw, dict):
        raise ValueError(f"{name} must be an object")
    require_keys(raw, {"B", "S", "q", "k"})
    B, S = integer(raw.get("B"), f"{name}.B"), power_of_two(raw.get("S"), f"{name}.S")
    q, k = integer(raw.get("q"), f"{name}.q"), integer(raw.get("k"), f"{name}.k")
    if B <= 0 or q <= 0:
        raise ValueError(f"{name}.B and {name}.q must be positive")
    return B, S, q, k


def plateau_case(raw: dict[str, Any]) -> dict[str, Any]:
    require_keys(raw, {"mode", "left", "right", "expected"})
    B0, S0, q0, k0 = plateau_candidate(raw.get("left"), "left")
    B1, S1, q1, k1 = plateau_candidate(raw.get("right"), "right")
    if B0 != B1:
        raise ValueError("R62 adjacent determinant requires one common positive endpoint B")
    if S1 < S0 or S1 % S0:
        raise ValueError("right.S must be a nondecreasing integral multiple of left.S")
    scale_ratio = S1 // S0
    determinant = scale_ratio * k1 * q0 - k0 * q1
    left_value, right_value = Q(S0 * k0, B0 * q0), Q(S1 * k1, B1 * q1)
    if (determinant == 0) != (left_value == right_value):
        raise ArithmeticError("adjacent determinant and rational equality disagree")
    result = {
        "claim_scope": "finite comparison of two supplied R62 candidate fractions; no claim that they are shortest or that gamma is rational or irrational",
        "mode": "plateau",
        "endpoint_B": str(B0),
        "left_candidate": qtext(left_value), "right_candidate": qtext(right_value),
        "scale_ratio": str(scale_ratio), "r62_adjacent_determinant": str(determinant),
        "same_recovered_rational": determinant == 0,
        "criterion": "determinant zero if and only if S*k/(B*q) agrees at the two supplied scales",
    }
    check_expected(result, raw.get("expected"))
    return result


def certify(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("input must be one JSON object")
    mode = raw.get("mode")
    if mode == "odd-minimum":
        return odd_minimum_case(raw)
    if mode == "plateau":
        return plateau_case(raw)
    raise ValueError("mode must be odd-minimum or plateau")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="exact JSON case")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(certify(raw), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
