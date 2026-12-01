#!/usr/bin/env python3
"""Construct exact log-free harmonic outputs on the R56 output grid.

The script has two uses.  ``lift`` constructs a log-free integer vector for a
specified grid output ``(B, A)``.  ``nearest`` selects one grid value from a
strict rational target interval and constructs the corresponding vector.
Both are finite arithmetic checks.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import gcd, lcm
from pathlib import Path
import sys
from typing import Any

Q = Fraction


def as_text(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: as_text(item) for key, item in value.items()}
    if isinstance(value, list):
        return [as_text(item) for item in value]
    return value


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an exact rational string or integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not an exact rational") from error


def integer(value: Any, label: str) -> int:
    result = rational(value, label)
    if result.denominator != 1:
        raise ValueError(f"{label} must be an integer")
    return result.numerator


def prime(value: int) -> bool:
    return value >= 2 and all(value % divisor for divisor in range(2, int(value ** 0.5) + 1))


def factors(value: int) -> list[int]:
    result, divisor = [], 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            result.append(divisor)
            value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        result.append(value)
    return result


def prime_powers(limit: int) -> list[tuple[int, int]]:
    result: list[tuple[int, int]] = []
    for candidate in range(2, limit + 1):
        if not prime(candidate):
            continue
        power = candidate
        while power <= limit:
            result.append((power, candidate))
            power *= candidate
    return sorted(result, reverse=True)


def harmonic_table(limit: int) -> list[Q]:
    values = [Q()]
    for index in range(1, limit + 1):
        values.append(values[-1] + Q(1, index))
    return values


def image_denominator(limit: int) -> tuple[int, bool]:
    ordinary = lcm(*range(1, limit + 1))
    exceptional = limit & (limit - 1) == 0 and prime(limit + 1)
    return (ordinary // 2 if exceptional else ordinary), exceptional


UNIT_ENDPOINT = {2: 2, 4: -1}


def add_scaled(destination: Counter[int], source: dict[int, int], factor: int) -> None:
    for index, value in source.items():
        destination[index] += factor * value


def zero_endpoint(index: int) -> Counter[int]:
    if len(factors(index)) < 2:
        raise ValueError(f"zero-endpoint generator needs composite index, got {index}")
    result = Counter({index: 1})
    for divisor in factors(index):
        result[divisor] -= 1
    add_scaled(result, UNIT_ENDPOINT, len(factors(index)) - 1)
    return result


def residue(value: Q, prime_value: int) -> int:
    if value.denominator % prime_value == 0:
        raise ValueError("attempted a residue with noninvertible denominator")
    return value.numerator * pow(value.denominator, -1, prime_value) % prime_value


def verify_log_rows(weights: dict[int, int]) -> None:
    largest = max(weights, default=1)
    for p in range(2, largest + 1):
        if not prime(p):
            continue
        total, power = 0, p
        while power <= largest:
            total += sum(weights.get(index, 0) for index in range(power, largest + 1, power))
            power *= p
        if total:
            raise ArithmeticError(f"prime-log row at {p} did not vanish")


def lift(limit: int, endpoint: int, target: Q) -> dict[str, int]:
    denominator, _ = image_denominator(limit)
    if target.denominator and denominator % target.denominator:
        raise ValueError("target harmonic output is outside the certified output grid")
    harmonic = harmonic_table(limit + 1)
    weights: Counter[int] = Counter()
    add_scaled(weights, UNIT_ENDPOINT, endpoint)
    remainder = target - Q(endpoint, 6)
    correction_digits = 0
    for power, p in prime_powers(limit):
        if power <= 7 or denominator % power:
            continue
        if power % 2 or (power == limit and not prime(power + 1)):
            column, scale = zero_endpoint(power + 1), 1
        else:
            column, scale = zero_endpoint(power + 2), power + 1
        output = scale * sum(value * harmonic[index - 1] for index, value in column.items())
        unit = residue(power * output, p)
        if not unit:
            raise ArithmeticError(f"prime-power address {power} failed")
        digit = residue(power * remainder, p) * pow(unit, -1, p) % p
        add_scaled(weights, column, scale * digit)
        remainder -= digit * output
        correction_digits += digit
    turns = 420 * remainder
    if turns.denominator != 1:
        raise ArithmeticError("base harmonic generator did not close the output")
    add_scaled(weights, zero_endpoint(6), -3 * turns.numerator)
    add_scaled(weights, zero_endpoint(8), 2 * turns.numerator)
    weights = Counter({index: value for index, value in weights.items() if value})
    if not weights or min(weights) < 2 or max(weights) > limit + 1:
        raise ArithmeticError("constructed support is outside [2, M+1]")
    verify_log_rows(weights)
    actual_endpoint = sum(weights.values())
    actual_harmonic = sum(value * harmonic[index - 1] for index, value in weights.items())
    if actual_endpoint != endpoint or actual_harmonic != target:
        raise ArithmeticError("constructed output differs from requested grid point")
    return {
        "max_abs_coefficient": max(map(abs, weights.values())),
        "sum_abs_coefficients": sum(map(abs, weights.values())),
        "nonzero_indices": len(weights),
        "correction_digit_sum": correction_digits,
    }


def stable_grid_index(lower: Q, upper: Q, denominator: int, direction: str) -> int:
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    if direction == "nearest":
        candidates = ((lower * denominator + Q(1, 2)).numerator // (lower * denominator + Q(1, 2)).denominator,
                      (upper * denominator + Q(1, 2)).numerator // (upper * denominator + Q(1, 2)).denominator)
    elif direction == "lower":
        candidates = ((lower * denominator).numerator // (lower * denominator).denominator,
                      (upper * denominator).numerator // (upper * denominator).denominator)
    elif direction == "upper":
        candidates = (-((-lower * denominator).numerator // (-lower * denominator).denominator),
                      -((-upper * denominator).numerator // (-upper * denominator).denominator))
    else:
        raise ValueError("direction must be nearest, lower, or upper")
    if candidates[0] != candidates[1]:
        raise ValueError("the rational target interval does not select one grid point")
    return candidates[0]


def certify(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("input must be one JSON object")
    mode = raw.get("mode")
    limit = raw.get("M")
    if not isinstance(limit, int) or limit < 7:
        raise ValueError("M must be an integer at least 7")
    denominator, exceptional = image_denominator(limit)
    common = {
        "M": limit,
        "ordinary_lcm": lcm(*range(1, limit + 1)),
        "certified_output_denominator": denominator,
        "fermat_terminal_exception": exceptional,
        "output_image": "Z times (1/D*) Z",
        "scope": "Exact finite log-free harmonic outputs on indices 2 through M+1.",
    }
    if mode == "lift":
        if set(raw) - {"mode", "M", "B", "A", "expected"}:
            raise ValueError("unrecognized lift input field")
        endpoint, target = integer(raw.get("B"), "B"), rational(raw.get("A"), "A")
        common.update({"requested_endpoint": endpoint, "requested_harmonic_output": target,
                       "construction": lift(limit, endpoint, target)})
    elif mode == "nearest":
        if set(raw) - {"mode", "M", "B", "lower", "upper", "direction", "expected"}:
            raise ValueError("unrecognized nearest input field")
        endpoint = integer(raw.get("B"), "B")
        lower, upper = rational(raw.get("lower"), "lower"), rational(raw.get("upper"), "upper")
        direction = raw.get("direction")
        if not isinstance(direction, str):
            raise ValueError("direction must be a string")
        grid_index = stable_grid_index(lower, upper, denominator, direction)
        target = Q(grid_index, denominator)
        errors = [endpoint * lower - target, endpoint * upper - target]
        common.update({"target_interval": [lower, upper], "direction": direction,
                       "selected_grid_index": grid_index, "selected_harmonic_output": target,
                       "linear_form_interval": errors, "strict_one_sided_error": errors[0] * errors[1] > 0,
                       "construction": lift(limit, endpoint, target)})
    else:
        raise ValueError("mode must be lift or nearest")
    expected = raw.get("expected")
    if expected is not None:
        if not isinstance(expected, dict):
            raise ValueError("expected must be an object")
        result = as_text(common)
        for field, value in expected.items():
            if result.get(field) != value:
                raise ValueError(f"pinned field {field} did not reproduce")
    return as_text(common)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(certify(json.loads(args.input.read_text())), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
