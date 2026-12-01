#!/usr/bin/env python3
"""Exact scope gate for Dai--Weiss's three-buffer fluid-stability result.

This program checks supplied model descriptors and the two exact offered-load
slacks.  It does not simulate a queue, prove a fluid derivative inequality,
or test stochastic primitive assumptions.  In particular, rejection says only
that this narrow Dai--Weiss theorem cannot be invoked; it is not an
instability certificate.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


SOURCE = {
    "authors": "J. G. Dai and G. Weiss",
    "title": "Stability and Instability of Fluid Models for Reentrant Lines",
    "version": "Mathematics of Operations Research 21(1) (1996), 115--134",
    "doi": "10.1287/moor.21.1.115",
    "local_pdf_sha256": "c6996d4db0bd840c13a0ee8b9d778d234291d311ffdf7b7f1bcabb84e2214706",
    "scope": "Theorem 3.1, Lemmas 3.2 and 2.2 (physical PDF pp. 6--8); Theorem 1.1 (p. 5)",
}

RATIONAL = re.compile(r"[+-]?[0-9]+(?:/[0-9]+)?\Z")
CANONICAL_ROUTE = [1, 2, 3]
CANONICAL_STATIONS = [1, 2, 1]
MODEL_KEYS = {
    "route",
    "station_of_buffer",
    "single_deterministic_route",
    "infinite_buffers",
    "work_conserving",
    "unit_station_capacity",
}
STOCHASTIC_KEYS = {
    "primitive_vectors_iid_across_customers",
    "finite_means",
    "unbounded_interarrivals",
    "spread_out_interarrivals",
    "state_includes_residual_arrival_service_and_discipline",
}
ROOT_KEYS = {"model", "arrival_rate", "mean_service_times", "stochastic_transfer"}


def exact_rational(value: Any, label: str) -> Fraction:
    if not isinstance(value, str) or not RATIONAL.fullmatch(value):
        raise ValueError(f"{label} must be an integer or p/q string, not {value!r}")
    try:
        return Fraction(value)
    except ZeroDivisionError as exc:
        raise ValueError(f"{label} has a zero denominator") from exc


def qtext(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def require_exact_keys(value: Any, keys: set[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    absent, extra = keys - value.keys(), value.keys() - keys
    if absent or extra:
        raise ValueError(f"{label} must have exactly {sorted(keys)}; missing={sorted(absent)}, extra={sorted(extra)}")
    return value


def parse(payload: Any) -> tuple[dict[str, Any], Fraction, tuple[Fraction, Fraction, Fraction], dict[str, bool]]:
    root = require_exact_keys(payload, ROOT_KEYS, "input")
    model = require_exact_keys(root["model"], MODEL_KEYS, "model")
    if not isinstance(model["route"], list) or not all(isinstance(x, int) and not isinstance(x, bool) for x in model["route"]):
        raise ValueError("model.route must be a list of integer buffer labels")
    if not isinstance(model["station_of_buffer"], list) or not all(isinstance(x, int) and not isinstance(x, bool) for x in model["station_of_buffer"]):
        raise ValueError("model.station_of_buffer must be a list of integer station labels")
    if len(model["route"]) != len(model["station_of_buffer"]):
        raise ValueError("model.route and model.station_of_buffer must have equal lengths")
    for key in ("single_deterministic_route", "infinite_buffers", "work_conserving", "unit_station_capacity"):
        if not isinstance(model[key], bool):
            raise ValueError(f"model.{key} must be Boolean")

    arrival_rate = exact_rational(root["arrival_rate"], "arrival_rate")
    if arrival_rate <= 0:
        raise ValueError("arrival_rate must be positive")
    raw_times = root["mean_service_times"]
    if not isinstance(raw_times, list) or len(raw_times) != 3:
        raise ValueError("mean_service_times must be the three exact strings [m1, m2, m3]")
    service = tuple(exact_rational(value, f"mean_service_times[{i}]") for i, value in enumerate(raw_times, start=1))
    if any(value <= 0 for value in service):
        raise ValueError("all mean_service_times must be positive")

    stochastic_raw = require_exact_keys(root["stochastic_transfer"], STOCHASTIC_KEYS, "stochastic_transfer")
    if not all(isinstance(value, bool) for value in stochastic_raw.values()):
        raise ValueError("every stochastic_transfer field must be Boolean")
    return model, arrival_rate, service, dict(stochastic_raw)


def model_mismatches(model: dict[str, Any]) -> list[str]:
    failures: list[str] = []
    if model["route"] != CANONICAL_ROUTE:
        failures.append("route must be [1, 2, 3], not a station-expanded route")
    if model["station_of_buffer"] != CANONICAL_STATIONS:
        failures.append("station_of_buffer must be [1, 2, 1] (buffers 1 and 3 share station 1)")
    for field in ("single_deterministic_route", "infinite_buffers", "work_conserving", "unit_station_capacity"):
        if not model[field]:
            failures.append(f"model.{field} must be true for this source-specific gate")
    return failures


def assess(payload: Any) -> dict[str, Any]:
    model, lam, (m1, m2, m3), stochastic = parse(payload)
    station_13 = 1 - lam * (m1 + m3)
    station_2 = 1 - lam * m2
    slacks = {
        "station_1_buffers_1_and_3": qtext(station_13),
        "station_2_buffer_2": qtext(station_2),
        "formulas": {
            "station_1_buffers_1_and_3": "1 - lambda*(m1 + m3)",
            "station_2_buffer_2": "1 - lambda*m2",
        },
    }
    mismatches = model_mismatches(model)
    strict_loads = station_13 > 0 and station_2 > 0
    fluid_ok = not mismatches and strict_loads
    reasons = list(mismatches)
    if station_13 <= 0:
        reasons.append("station 1 strict load condition lambda*(m1 + m3) < 1 fails or is on its boundary")
    if station_2 <= 0:
        reasons.append("station 2 strict load condition lambda*m2 < 1 fails or is on its boundary")

    primitive_missing = [key for key in sorted(STOCHASTIC_KEYS) if not stochastic[key]]
    transfer_status = (
        "all-supplied-primitive-and-state-conditions-true; Theorem-1.1 transfer may be considered after independent verification"
        if fluid_ok and not primitive_missing
        else "not-certified-by-this-input-gate"
    )
    result: dict[str, Any] = {
        "certificate": "dai_weiss_three_buffer_load_scope_gate",
        "source": SOURCE,
        "input_interpretation": {
            "arrival_rate_lambda": qtext(lam),
            "mean_service_times_m1_m2_m3": [qtext(m1), qtext(m2), qtext(m3)],
            "capacity_normalization": "each station has unit capacity, so offered loads are lambda*(m1+m3) and lambda*m2",
        },
        "required_model": {"route": CANONICAL_ROUTE, "station_of_buffer": CANONICAL_STATIONS},
        "load_slacks": slacks,
        "fluid_drainage_gate": "accepted" if fluid_ok else "not-certified",
        "stochastic_positive_harris_transfer_gate": transfer_status,
        "stochastic_transfer_fields_recorded": stochastic,
        "no_instability_inference_from_rejection": True,
    }
    if fluid_ok:
        theta = m1 / (m1 + m3)
        result["source_lyapunov_witness"] = {
            "theta": qtext(theta),
            "G1": "theta*Q1^+ + (1-theta)*Q3^+",
            "G2": "Q2^+",
            "aggregate": "max(G1, G2)",
            "scope": "Theorem 3.1 uses Lemmas 3.2 and 2.2 to obtain uniform fluid drainage for every work-conserving fluid solution; this program records the formula but does not re-prove its derivative hypotheses.",
        }
    else:
        result["reasons_the_source_theorem_cannot_be_invoked"] = reasons
    if primitive_missing:
        result["unrecorded_or_false_positive_harris_conditions"] = primitive_missing
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="strict JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(assess(payload), indent=2, sort_keys=True))
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        print(f"input rejected: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
