#!/usr/bin/env python3
"""Construct and audit the R57 bulk log-free harmonic-output grids.

All calculations use exact integers and ``fractions.Fraction``.  The script
does not approximate Euler's constant.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, lcm
from pathlib import Path
from typing import Any

Q = Fraction


def text(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: text(item) for key, item in value.items()}
    if isinstance(value, list):
        return [text(item) for item in value]
    return value


def exact(value: Any, label: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an exact rational string or integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not an exact rational") from error


def integer(value: Any, label: str) -> int:
    result = exact(value, label)
    if result.denominator != 1:
        raise ValueError(f"{label} must be an integer")
    return result.numerator


def harmonics(limit: int) -> list[Q]:
    result = [Q()]
    for index in range(1, limit + 1):
        result.append(result[-1] + Q(1, index))
    return result


def valuation(value: int, prime: int) -> int:
    total = 0
    while value % prime == 0:
        total += 1
        value //= prime
    return total


def primes(limit: int) -> list[int]:
    result: list[int] = []
    for candidate in range(2, limit + 1):
        if all(candidate % divisor for divisor in range(2, int(candidate ** 0.5) + 1)):
            result.append(candidate)
    return result


def verify_log_rows(weights: dict[int, int]) -> int:
    """Raise unless every coefficient of log(p) is exactly zero."""
    largest = max(weights, default=1)
    checked = 0
    for p in primes(largest):
        checked += 1
        row = sum(coefficient * valuation(index, p) for index, coefficient in weights.items())
        if row:
            raise ArithmeticError(f"prime-log row at {p} is {row}, not zero")
    return checked


def packet(t: int) -> Counter[int]:
    """V_t = e_(2t)-e_t-e_(2t+2)+e_(t+1)."""
    return Counter({2 * t: 1, t: -1, 2 * t + 2: -1, t + 1: 1})


def add_scaled(destination: Counter[int], source: dict[int, int], scale: int) -> None:
    for index, coefficient in source.items():
        destination[index] += scale * coefficient


def extended_gcd(left: int, right: int) -> tuple[int, int, int]:
    if right == 0:
        return abs(left), 1 if left > 0 else -1, 0
    divisor, x, y = extended_gcd(right, left % right)
    return divisor, y, x - (left // right) * y


def bezout_unit(values: list[int]) -> list[int]:
    if not values:
        raise ValueError("at least one four-term packet is required")
    coefficients = [1]
    current = values[0]
    for value in values[1:]:
        divisor, left, right = extended_gcd(current, value)
        coefficients = [left * item for item in coefficients] + [right]
        current = divisor
    if current != 1:
        raise ArithmeticError("packet denominators did not generate the claimed lcm grid")
    return coefficients


def compact(weights: Counter[int]) -> dict[int, int]:
    return {index: coefficient for index, coefficient in weights.items() if coefficient}


def audit(weights: dict[int, int], lower: int, upper: int, endpoint: int, target: Q) -> dict[str, Any]:
    if not weights or min(weights) < lower or max(weights) > upper:
        raise ArithmeticError(f"constructed support is outside [{lower}, {upper}]")
    table = harmonics(upper - 1)
    actual_endpoint = sum(weights.values())
    actual_output = sum(coefficient * table[index - 1] for index, coefficient in weights.items())
    if actual_endpoint != endpoint or actual_output != target:
        raise ArithmeticError("constructed endpoint or harmonic output differs from request")
    log_row_count = verify_log_rows(weights)
    serial = ";".join(f"{index}:{coefficient}" for index, coefficient in sorted(weights.items()))
    return {
        "support": [min(weights), max(weights)],
        "nonzero_indices": len(weights),
        "max_abs_coefficient": max(abs(item) for item in weights.values()),
        "sum_abs_coefficients": sum(abs(item) for item in weights.values()),
        "coefficient_sha256": sha256(serial.encode()).hexdigest(),
        "verified_endpoint": actual_endpoint,
        "verified_harmonic_output": actual_output,
        "verified_prime_log_rows": log_row_count,
    }


def full_bulk_lift(lower: int, endpoint: int, target: Q) -> tuple[dict[int, int], int]:
    """Replay R57's CRT construction on [L, 4L]."""
    if lower < 2:
        raise ValueError("L must be at least 2")
    limit = 4 * lower - 1
    denominator = lcm(*range(1, limit + 1))
    if denominator % target.denominator:
        raise ValueError("target A is outside the certified ordinary-lcm output grid")
    table = harmonics(limit)
    power_of_two = 1 << (lower - 1).bit_length()
    exponent = power_of_two.bit_length() - 1
    weights: Counter[int] = Counter({power_of_two: endpoint * (exponent + 1), 2 * power_of_two: -endpoint * exponent})
    remainder = target - sum(coefficient * table[index - 1] for index, coefficient in weights.items())
    scaled_target = denominator * remainder
    if scaled_target.denominator != 1:
        raise ArithmeticError("ordinary lcm did not clear the requested target")
    integer_target = scaled_target.numerator
    levels: dict[int, int] = {}
    for p in primes(limit):
        power = p
        while power <= limit:
            levels[p] = power
            power *= p
    for power in levels.values():
        residue = integer_target * pow(denominator // power, -1, power) % power
        multiple = ((2 * lower + power - 1) // power) * power
        if not 2 * lower <= multiple <= limit:
            raise ArithmeticError("prime-power address fell outside the R57 interval")
        t = multiple // 2
        base_denominator = 2 * t * (2 * t + 1)
        if base_denominator % power:
            raise ArithmeticError("four-term packet missed its prime-power address")
        add_scaled(weights, packet(t), (base_denominator // power) * residue)
        remainder -= Q(residue, power)
    if remainder.denominator != 1:
        raise ArithmeticError("CRT packet corrections did not leave an integer remainder")
    t = lower
    add_scaled(weights, packet(t), remainder.numerator * 2 * t * (2 * t + 1))
    return compact(weights), denominator


def narrow_lift(lower: int, last: int, target: Q) -> tuple[dict[int, int], int]:
    if lower < 2 or last < lower:
        raise ValueError("require 2 <= L <= T")
    if last > 2 * lower - 1:
        raise ValueError("T must be at most 2L-1 to keep all packets inside [L, 4L]")
    denominator = lcm(*range(2 * lower, 2 * last + 2))
    if denominator % target.denominator:
        raise ValueError("target A is outside the narrow four-term output grid")
    values = [denominator // (2 * t * (2 * t + 1)) for t in range(lower, last + 1)]
    coefficients = bezout_unit(values)
    scale = (target * denominator)
    if scale.denominator != 1:
        raise ArithmeticError("narrow lcm did not clear the requested target")
    weights: Counter[int] = Counter()
    for t, coefficient in zip(range(lower, last + 1), coefficients):
        add_scaled(weights, packet(t), coefficient * scale.numerator)
    return compact(weights), denominator


def selected_grid_value(lower: Q, upper: Q, denominator: int, direction: str) -> Q:
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    scaled_lower, scaled_upper = lower * denominator, upper * denominator
    if direction == "lower":
        candidate = -((-scaled_lower.numerator) // scaled_lower.denominator)
    elif direction == "upper":
        candidate = scaled_upper.numerator // scaled_upper.denominator
    else:
        raise ValueError("direction must be lower or upper")
    value = Q(candidate, denominator)
    if not lower <= value <= upper:
        raise ValueError("the target interval contains no grid point for this direction")
    return value


def certify(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("input must be one JSON object")
    mode = raw.get("mode")
    L = raw.get("L")
    if not isinstance(L, int) or isinstance(L, bool):
        raise ValueError("L must be an integer")
    if mode == "bulk_lift":
        if set(raw) - {"mode", "L", "B", "A", "expected"}:
            raise ValueError("unrecognized bulk_lift input field")
        endpoint, target = integer(raw.get("B"), "B"), exact(raw.get("A"), "A")
        weights, denominator = full_bulk_lift(L, endpoint, target)
        result: dict[str, Any] = {
            "mode": mode, "L": L, "certified_indices": [L, 4 * L],
            "ordinary_lcm": denominator, "output_grid": "Z x (1/D) Z",
            "requested_endpoint": endpoint, "requested_harmonic_output": target,
            "construction": audit(weights, L, 4 * L, endpoint, target),
        }
    elif mode in {"narrow_lift", "narrow_interval"}:
        if set(raw) - ({"mode", "L", "T", "A", "expected"} if mode == "narrow_lift" else {"mode", "L", "T", "lower", "upper", "direction", "expected"}):
            raise ValueError("unrecognized narrow-grid input field")
        last = raw.get("T")
        if not isinstance(last, int) or isinstance(last, bool):
            raise ValueError("T must be an integer")
        provisional = lcm(*range(2 * L, 2 * last + 2)) if L >= 2 and last >= L else 1
        interval: dict[str, Any] = {}
        if mode == "narrow_lift":
            target = exact(raw.get("A"), "A")
        else:
            low, high = exact(raw.get("lower"), "lower"), exact(raw.get("upper"), "upper")
            direction = raw.get("direction")
            if not isinstance(direction, str):
                raise ValueError("direction must be a string")
            target = selected_grid_value(low, high, provisional, direction)
            interval = {"target_interval": [low, high], "direction": direction,
                        "output_error_interval": [low - target, high - target]}
        weights, denominator = narrow_lift(L, last, target)
        result = {
            "mode": mode, "L": L, "T": last, "certified_indices": [L, 2 * last + 2],
            "four_term_denominator": denominator, "output_grid": "(1/D) Z with endpoint 0",
            "selected_harmonic_output": target, **interval,
            "construction": audit(weights, L, 2 * last + 2, 0, target),
        }
    else:
        raise ValueError("mode must be bulk_lift, narrow_lift, or narrow_interval")
    expected = raw.get("expected")
    rendered = text(result)
    if expected is not None:
        if not isinstance(expected, dict):
            raise ValueError("expected must be an object")
        for key, value in expected.items():
            if rendered.get(key) != value:
                raise ValueError(f"pinned field {key} did not reproduce")
    return rendered


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(certify(json.loads(args.input.read_text())), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=__import__("sys").stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
