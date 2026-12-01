#!/usr/bin/env python3
"""Exactly audit d=2 affine normal-section scale-window fees.

The checker accepts only rational data, even ambient dimension, and adjacent
scale ratios with rational q-th roots.  It checks the same-centre kernel
identity used in R302; it does not establish window feasibility or evaluate
the analytic Shannon-entropy theorem.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from typing import Any


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a rational number")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be a rational number") from exc


def exact_root(value: Q, power: int, name: str) -> Q:
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    # Stay in integer arithmetic: a floating root could accept a nearby ratio.
    numerator = isqrt(value.numerator) if power == 2 else _integer_root(value.numerator, power)
    denominator = isqrt(value.denominator) if power == 2 else _integer_root(value.denominator, power)
    if numerator**power != value.numerator or denominator**power != value.denominator:
        raise ValueError(f"{name} must have an exact rational {power}-th root")
    return Q(numerator, denominator)


def _integer_root(value: int, power: int) -> int:
    low, high = 0, value + 1
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**power <= value:
            low = middle
        else:
            high = middle
    return low


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, tuple):
        return [show(item) for item in value]
    if isinstance(value, list):
        return [show(item) for item in value]
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    return value


def parse(data: dict[str, Any]) -> tuple[int, list[tuple[Q, tuple[Q, Q], list[Q]]]]:
    if not isinstance(data, dict) or set(data) != {"ambient_dimension", "affine_dimension", "sources"}:
        raise ValueError("input must contain exactly ambient_dimension, affine_dimension, and sources")
    n = data["ambient_dimension"]
    if not isinstance(n, int) or isinstance(n, bool) or n < 4 or n % 2:
        raise ValueError("ambient_dimension must be an even integer at least four")
    if data["affine_dimension"] != 2:
        raise ValueError("this exact checker implements affine_dimension = 2 only")
    raw_sources = data["sources"]
    if not isinstance(raw_sources, list) or not raw_sources:
        raise ValueError("sources must be a nonempty list")
    sources: list[tuple[Q, tuple[Q, Q], list[Q]]] = []
    for index, raw in enumerate(raw_sources):
        if not isinstance(raw, dict) or set(raw) != {"mass", "center", "scales"}:
            raise ValueError(f"sources[{index}] must contain exactly mass, center, and scales")
        mass = rational(raw["mass"], f"sources[{index}].mass")
        if mass <= 0:
            raise ValueError(f"sources[{index}].mass must be positive")
        center_data = raw["center"]
        if not isinstance(center_data, list) or len(center_data) != 2:
            raise ValueError(f"sources[{index}].center must contain two rational coordinates")
        center = (rational(center_data[0], f"sources[{index}].center[0]"), rational(center_data[1], f"sources[{index}].center[1]"))
        scales_data = raw["scales"]
        if not isinstance(scales_data, list) or not scales_data:
            raise ValueError(f"sources[{index}].scales must be a nonempty list")
        scales = [rational(item, f"sources[{index}].scales[{j}]") for j, item in enumerate(scales_data)]
        if any(scale <= 0 for scale in scales) or any(left >= right for left, right in zip(scales, scales[1:])):
            raise ValueError(f"sources[{index}].scales must be strictly increasing and positive")
        if scales[0] ** n != mass:
            raise ValueError(f"sources[{index}].scales[0] must equal mass^(1/ambient_dimension) exactly")
        if scales[-1] > 1:
            raise ValueError(f"sources[{index}].scales[-1] must be at most one")
        sources.append((mass, center, scales))
    if sum((mass for mass, _, _ in sources), Q(0)) != 1:
        raise ValueError("source masses must sum to one exactly")
    return n, sources


def fee(n: int, lower: Q, upper: Q) -> tuple[Q, Q, Q]:
    q = (n - 2) // 2
    ratio = upper / lower
    root_ratio = exact_root(ratio, q, "adjacent scale ratio")
    ratio_to_minus_two_over_q = 1 / (root_ratio * root_ratio)
    ratio_to_minus_two_minus_two_over_q = ratio_to_minus_two_over_q / (ratio * ratio)
    z = (1 - ratio_to_minus_two_over_q) / (1 - ratio_to_minus_two_minus_two_over_q)
    value = (1 - z / (ratio * ratio)) ** (n // 2) - (1 - z) ** (n // 2)
    if not 0 < z < 1 or not 0 < value < 1:
        raise ValueError("internal section crossing or fee check failed")
    return root_ratio, z, value


def certify(data: dict[str, Any]) -> dict[str, Any]:
    n, sources = parse(data)
    q = (n - 2) // 2
    coefficient = Q(2, n) * (1 - Q(2, n)) ** q
    rows = []
    weighted_fee = Q(0)
    weighted_envelope = Q(0)
    for index, (mass, center, scales) in enumerate(sources):
        fees = []
        envelope = Q(1)
        for lower, upper in zip(scales, scales[1:]):
            root_ratio, crossing, value = fee(n, lower, upper)
            fees.append({"lower_scale": lower, "upper_scale": upper, "qth_root_ratio": root_ratio, "crossing_squared_over_lower_squared": crossing, "positive_fee": value})
            envelope += value
        weighted_fee += mass * (envelope - 1)
        weighted_envelope += mass * envelope
        rows.append({"source_index": index, "mass": mass, "center": center, "scales": scales, "single_source_envelope_integral": envelope, "adjacent_fees": fees})
    return show({
        "status": "accepted",
        "scope": "Exact d=2 same-centre normal-section identity for supplied feasible scale lists; source centres are rational affine coordinates.",
        "ambient_dimension": n,
        "affine_dimension": 2,
        "q": q,
        "analytic_entropy_coefficient_B_n_2": coefficient,
        "source_count": len(sources),
        "weighted_baseline": Q(1),
        "weighted_positive_window_fee": weighted_fee,
        "weighted_envelope_integral": weighted_envelope,
        "sources": rows,
        "not_certified": "This does not decide geometric feasibility of the lists, calculate a maximal level set, or numerically evaluate Shannon entropy. The arbitrary-weight entropy inequality is the separate analytic theorem in affine-mass-window-slices.md.",
    })


def load(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as stream:
            data = json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input JSON must contain one object")
    return data


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certify(load(examples / "affine-mass-window-slices-positive.json"))
    try:
        certify(load(examples / "affine-mass-window-slices-rejected.json"))
    except ValueError as exc:
        rejection = str(exc)
    else:
        raise AssertionError("rejected fixture unexpectedly passed")
    return {
        "status": "exact-rational-self-test",
        "positive_weighted_fee": accepted["weighted_positive_window_fee"],
        "positive_weighted_envelope": accepted["weighted_envelope_integral"],
        "rejected_reason": rejection,
        "all_checks_passed": accepted["weighted_positive_window_fee"] == "3/5",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="rational affine mass-window JSON input")
    group.add_argument("--self-test", action="store_true", help="run the accepted and rejected fixtures")
    args = parser.parse_args()
    try:
        result = self_test() if args.self_test else certify(load(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
