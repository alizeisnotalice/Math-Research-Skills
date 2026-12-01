#!/usr/bin/env python3
"""Certify periodic unit-window density for a Fourier–Bessel sampling gate."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(raw: Any, label: str) -> Q:
    if isinstance(raw, bool) or isinstance(raw, float):
        raise ValueError(f"{label} must be an exact integer or fraction string")
    if isinstance(raw, int):
        return Q(raw)
    if isinstance(raw, str):
        try:
            value = Q(raw)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{label} must be an exact fraction string") from error
        if not raw or raw.strip() != raw:
            raise ValueError(f"{label} must not contain surrounding whitespace")
        return value
    raise ValueError(f"{label} must be an exact integer or fraction string")


def modulo(value: Q, period: Q) -> Q:
    return value - (value // period) * period


def parse(raw: Any) -> tuple[Q, Q, list[tuple[Q, Q]], dict[str, Q] | None]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    allowed = {"alpha", "period", "intervals", "claimed_unit_band"}
    required = {"alpha", "period", "intervals"}
    if set(raw) - allowed or not required <= set(raw):
        raise ValueError("input requires alpha, period, intervals, and optional claimed_unit_band")
    alpha = rational(raw["alpha"], "alpha")
    if alpha <= Q(-1, 2):
        raise ValueError("alpha must be greater than -1/2")
    period = rational(raw["period"], "period")
    if period <= 0:
        raise ValueError("period must be positive")
    source_intervals = raw["intervals"]
    if not isinstance(source_intervals, list) or not source_intervals:
        raise ValueError("intervals must be a nonempty list")
    intervals: list[tuple[Q, Q]] = []
    for number, pair in enumerate(source_intervals):
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError(f"intervals[{number}] must have two endpoints")
        start = rational(pair[0], f"intervals[{number}][0]")
        end = rational(pair[1], f"intervals[{number}][1]")
        if not (0 <= start < end <= period):
            raise ValueError(f"intervals[{number}] must lie in [0, period] with positive length")
        intervals.append((start, end))
    intervals.sort()
    for previous, current in zip(intervals, intervals[1:]):
        if current[0] < previous[1]:
            raise ValueError("intervals must be disjoint up to shared endpoints")
    claimed = raw.get("claimed_unit_band")
    if claimed is None:
        return alpha, period, intervals, None
    if not isinstance(claimed, dict) or set(claimed) != {"lower_frequency", "width"}:
        raise ValueError("claimed_unit_band requires lower_frequency and width")
    lower = rational(claimed["lower_frequency"], "claimed_unit_band.lower_frequency")
    width = rational(claimed["width"], "claimed_unit_band.width")
    if lower < 0 or width != 1:
        raise ValueError("claimed_unit_band must be [R, R+1] with R nonnegative")
    return alpha, period, intervals, {"lower_frequency": lower, "width": width}


def prefix(value: Q, period: Q, intervals: list[tuple[Q, Q]]) -> Q:
    """Measure of the periodic extension inside [0, value], for value >= 0."""
    if value < 0:
        raise ValueError("prefix is defined only for nonnegative values")
    blocks, remainder = divmod(value, period)
    per_period = sum((end - start for start, end in intervals), Q())
    partial = sum((max(Q(), min(end, remainder) - start) for start, end in intervals), Q())
    return blocks * per_period + partial


def overlap(start: Q, period: Q, intervals: list[tuple[Q, Q]]) -> Q:
    return prefix(start + 1, period, intervals) - prefix(start, period, intervals)


def certificate(raw: Any) -> dict[str, Any]:
    alpha, period, intervals, claimed = parse(raw)
    endpoints = {Q(), period}
    for start, end in intervals:
        endpoints.update({start, end, modulo(start - 1, period), modulo(end - 1, period)})
    candidates = sorted(endpoints)
    values = {point: overlap(point, period, intervals) for point in candidates}
    minimum = min(values.values())
    witnesses = [point for point in candidates if values[point] == minimum]
    accepted = minimum > 0
    result: dict[str, Any] = {
        "status": "periodic-unit-density-certified" if accepted else "periodic-unit-density-rejected",
        "alpha": text(alpha),
        "period": text(period),
        "intervals": [[text(start), text(end)] for start, end in intervals],
        "minimum_unit_window_lebesgue_measure": text(minimum),
        "minimum_witnesses_modulo_period": [text(point) for point in witnesses],
        "breakpoint_count": len(candidates),
        "proof": "The periodic window-overlap function is affine between interval endpoints and endpoint-minus-one shifts modulo the period.",
        "weighted_density": {
            "strictly_positive": accepted,
            "formula": "gamma/2 * ((gamma/2)/(gamma/2 + 1))^(2*alpha + 1)",
            "gamma": text(minimum),
        },
        "fourier_bessel_support": "external proof required",
        "theorem_constant": "source-supplied and not computed by this certificate",
        "large_frequency_threshold": "source-supplied and not computed by this certificate",
    }
    if claimed is not None:
        result["claimed_unit_band"] = {key: text(value) for key, value in claimed.items()}
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        answer = certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(answer, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if answer["status"] == "periodic-unit-density-certified" else 1


if __name__ == "__main__":
    raise SystemExit(main())
