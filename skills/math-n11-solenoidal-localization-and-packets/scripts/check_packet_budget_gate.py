#!/usr/bin/env python3
"""Exact finite scale-ledgers for three OpenAI N11 source interfaces.

The program checks only the displayed finite arithmetic.  It deliberately
does not manufacture a curl field, prove local finiteness of an infinite sum,
or infer a Navier--Stokes conclusion.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def q(value: Any, label: str) -> Fraction:
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} must be a rational number") from exc


def integer(value: Any, label: str, lower: int = 0) -> int:
    if not isinstance(value, int) or value < lower:
        raise ValueError(f"{label} must be an integer at least {lower}")
    return value


def require_claim(document: dict[str, Any], key: str, actual: Fraction) -> None:
    if key not in document:
        raise ValueError(f"missing claimed {key}")
    if q(document[key], key) != actual:
        raise ValueError(f"claimed {key} does not equal the displayed formula")


def bump_diffusion(document: dict[str, Any]) -> dict[str, Any]:
    """Check (10), (11), and the finite inequality used in (18)."""
    C = q(document.get("C"), "C")
    L = q(document.get("L"), "L")
    R = q(document.get("R"), "R")
    n = integer(document.get("n"), "n", 1)
    if C < 1 or L < 0 or R < 1:
        raise ValueError("need C >= 1, L >= 0, and R >= 1")
    b = Fraction(1, 10**6) * (2 * R) ** (-n)
    D = 2 * C * b ** (-2) * (1 + n * L) * R ** (3 * n)
    delta = Fraction(1, 100) / (1 + D)
    require_claim(document, "b", b)
    require_claim(document, "D", D)
    require_claim(document, "delta", delta)
    grad = C / b
    hessian = C / b**2
    transported_trace_budget = 2 * (C * b ** (-2) * R ** (2 * n) + C * b ** (-1) * n * L * R ** (3 * n))
    if transported_trace_budget > D:
        raise ValueError("the stated D does not dominate the displayed finite Hessian budget")
    error = 2 * delta * D
    if not error < Fraction(1, 16):
        raise ValueError("2 delta D must be strictly less than 1/16")
    if not 2 * b < 1:
        raise ValueError("periodized square copies would not have disjoint supports")
    return {
        "status": "accepted",
        "mode": "bump_diffusion",
        "b": str(b),
        "D": str(D),
        "delta": str(delta),
        "gradient_bound": str(grad),
        "hessian_bound": str(hessian),
        "trace_budget": str(transported_trace_budget),
        "diffusion_error": str(error),
        "boundary": "Checks formula (10), derivative scaling, periodized support width, and (18) only; it does not solve the transport-diffusion or Navier--Stokes system.",
    }


def L_value(r_a: int, r_q: int, input_length: int, n: int) -> int:
    return r_q + n + 2 + r_a * (2 * n + input_length + 1)


def s_value(C: int, n: int) -> int:
    return C * 2 ** ((n + 2) ** 2)


def addressed_packets(document: dict[str, Any]) -> dict[str, Any]:
    """Check (7), (8), and (12)--(15) in exponent form, exactly."""
    r_a = integer(document.get("r_a"), "r_a", 1)
    r_q = integer(document.get("r_q"), "r_q", 1)
    input_length = integer(document.get("input_length"), "input_length", 0)
    C = integer(document.get("C"), "C", 1)
    n = integer(document.get("n"), "n", 0)
    L0 = L_value(r_a, r_q, input_length, 0)
    if C < max(1, L0, 1 + 2 * r_a):
        raise ValueError("C does not meet the source lower bound")
    s_n = s_value(C, n)
    s_next = s_value(C, n + 1)
    L_next = L_value(r_a, r_q, input_length, n + 1)
    # b_n = 2^(-s_(n+1)+L_(n+1)); delta_n = 2^(-s_n).
    b_exponent = -s_next + L_next
    if not b_exponent < -s_n - 3:
        raise ValueError("b_n < delta_n/8 fails")
    previous = []
    for j in range(n):
        quotient_exponent = s_n - s_value(C, j) - L_value(r_a, r_q, input_length, n)
        if quotient_exponent < 0:
            raise ValueError(f"delta_{j}/delta_{n} is not an integer multiple of M_{n}")
        previous.append({"j": j, "quotient_power_of_two": quotient_exponent})
    orders = document.get("spatial_orders", [0])
    if not isinstance(orders, list) or not orders:
        raise ValueError("spatial_orders must be a nonempty list")
    derivative_ledgers = []
    for order in orders:
        order = integer(order, "spatial order", 0)
        if n < order:
            raise ValueError("the cited sufficient tail cutoff requires n >= each spatial order")
        # The source's force terms are b delta^(-|alpha|-2) and b^2 delta^(-|alpha|-1).
        first_exponent = b_exponent + (order + 2) * s_n
        second_exponent = 2 * b_exponent + (order + 1) * s_n
        first_target = -(n + 8 - order) * s_n
        second_target = -(2 * n + 19 - order) * s_n
        if first_exponent > first_target or second_exponent > second_target:
            raise ValueError(f"rapid-tail exponent check fails at derivative order {order}")
        derivative_ledgers.append({
            "order": order,
            "first_term_binary_exponent": first_exponent,
            "first_target_exponent": first_target,
            "second_term_binary_exponent": second_exponent,
            "second_target_exponent": second_target,
        })
    return {
        "status": "accepted",
        "mode": "addressed_packets",
        "L0": L0,
        "s_n": s_n,
        "s_next": s_next,
        "b_n_binary_exponent": b_exponent,
        "neighbor_support_gap_in_delta_units": "1/2",
        "previous_scale_divisibility": previous,
        "derivative_ledgers": derivative_ledgers,
        "boundary": "Checks scale arithmetic, adjacent-strip separation, and displayed derivative exponents only; it does not construct curls, sum an infinite field, or establish a particle/PDE conclusion.",
    }


def run(document: dict[str, Any]) -> dict[str, Any]:
    mode = document.get("mode")
    if mode == "bump_diffusion":
        return bump_diffusion(document)
    if mode == "addressed_packets":
        return addressed_packets(document)
    raise ValueError("mode must be bump_diffusion or addressed_packets")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {argv[0]} INPUT.json", file=sys.stderr)
        return 2
    try:
        print(json.dumps(run(json.loads(Path(argv[1]).read_text(encoding="utf-8"))), indent=2, sort_keys=True))
    except (OSError, json.JSONDecodeError, ValueError, TypeError, ZeroDivisionError) as exc:
        print(f"rejected: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
