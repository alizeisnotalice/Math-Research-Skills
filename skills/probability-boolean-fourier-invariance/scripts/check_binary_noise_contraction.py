#!/usr/bin/env python3
"""High-precision finite-table replay for two uniform-cube contractions.

The input is JSON: ``n`` is a nonnegative integer, ``rho`` is in [-1,1], and
``values`` lists 2**n conditional means in binary-index order (bit j is the
j-th cube sign, with 0 meaning -1 and 1 meaning +1).  Set ``kind`` to
``boolean`` for a {-1,1}-valued table, or ``soft`` for values in [-1,1].

It directly evaluates, but does not rigorously certify, the Hellinger theorem
for Boolean tables and the binary-information theorem for both table kinds.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mpmath as mp


def fail(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def as_mpf(value: object, name: str) -> mp.mpf:
    try:
        result = mp.mpf(str(value))
    except (TypeError, ValueError) as exc:
        fail(f"{name} is not a real number: {exc}")
    if not mp.isfinite(result):
        fail(f"{name} must be finite")
    return result


def entropy(mean: mp.mpf) -> mp.mpf:
    """Natural-log entropy of a sign with mean in [-1,1]."""
    total = mp.mpf("0")
    for probability in ((1 + mean) / 2, (1 - mean) / 2):
        if probability:
            total -= probability * mp.log(probability)
    return total


def psi(amplitude: mp.mpf) -> mp.mpf:
    return mp.log(2) - entropy(amplitude)


def inverse_psi(information: mp.mpf) -> mp.mpf:
    if information <= 0:
        return mp.mpf("0")
    ceiling = mp.log(2)
    if information >= ceiling:
        return mp.mpf("1")
    lo, hi = mp.mpf("0"), mp.mpf("1")
    for _ in range(mp.mp.dps * 5 + 30):
        middle = (lo + hi) / 2
        if psi(middle) < information:
            lo = middle
        else:
            hi = middle
    return (lo + hi) / 2


def apply_noise(values: list[mp.mpf], n: int, rho: mp.mpf) -> list[mp.mpf]:
    """Apply the tensor-product BSC kernel in O(n 2**n) operations."""
    result = values.copy()
    keep, flip = (1 + rho) / 2, (1 - rho) / 2
    for coordinate in range(n):
        stride = 1 << coordinate
        for start in range(0, 1 << n, 2 * stride):
            for offset in range(stride):
                low, high = start + offset, start + stride + offset
                left, right = result[low], result[high]
                result[low] = keep * left + flip * right
                result[high] = flip * left + keep * right
    return result


def decimal(value: mp.mpf, digits: int = 40) -> str:
    return mp.nstr(value, n=digits, strip_zeros=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--max-dimension", type=int, default=16,
                        help="refuse a truth table above this cube dimension")
    parser.add_argument("--require-claimed", action="store_true",
                        help="exit nonzero if a stated inequality misses at working precision")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        n = int(data["n"])
        kind = str(data["kind"])
        raw_values = data["values"]
        dps = int(data.get("precision", 100))
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        fail(f"invalid input schema: {exc}")
    if not 0 <= n <= args.max_dimension:
        fail(f"n must lie in [0,{args.max_dimension}]")
    if kind not in {"boolean", "soft"}:
        fail("kind must be boolean or soft")
    if not isinstance(raw_values, list) or len(raw_values) != 1 << n:
        fail("values must be a list of exactly 2**n entries")
    if not 30 <= dps <= 500:
        fail("precision must lie in [30,500]")
    mp.mp.dps = dps
    rho = as_mpf(data.get("rho"), "rho")
    if abs(rho) > 1:
        fail("rho must lie in [-1,1]")
    values = [as_mpf(value, f"values[{index}]") for index, value in enumerate(raw_values)]
    if any(abs(value) > 1 for value in values):
        fail("each conditional mean must lie in [-1,1]")
    if kind == "boolean" and any(value not in {-1, 1} for value in values):
        fail("a boolean table must use only -1 and 1")

    noised = apply_noise(values, n, rho)
    size = mp.mpf(1 << n)
    mean = sum(values) / size
    noised_mean = sum(noised) / size
    information = entropy(mean) - sum(entropy(value) for value in values) / size
    noised_information = entropy(noised_mean) - sum(entropy(value) for value in noised) / size
    amplitude = inverse_psi(information)
    information_bound = psi(abs(rho) * amplitude)
    information_slack = information_bound - noised_information
    tolerance = mp.power(10, -min(30, dps // 2))
    output: dict[str, object] = {
        "ok": information_slack >= -tolerance,
        "numeric_status": "approximate high-precision replay; not an interval certificate or general proof",
        "cube": {"n": n, "uniform_input": True, "rho": decimal(rho)},
        "information": {
            "I_input_nats": decimal(information),
            "I_noised_nats": decimal(noised_information),
            "effective_coordinate_amplitude": decimal(amplitude),
            "upper_bound_nats": decimal(information_bound),
            "slack": decimal(information_slack),
            "tolerance": decimal(tolerance),
        },
    }
    if kind == "boolean":
        hel = lambda value: mp.sqrt(max(mp.mpf("0"), 1 - value * value))
        loss = hel(mean) - sum(hel(value) for value in noised) / size
        bound = 1 - mp.sqrt(max(mp.mpf("0"), 1 - rho * rho))
        hellinger_slack = bound - loss
        report: dict[str, str] = {
            "mean": decimal(mean),
            "loss": decimal(loss),
            "upper_bound": decimal(bound),
            "slack": decimal(hellinger_slack),
        }
        if abs(mean) < 1:
            affinity = (sum(hel(value) for value in noised) / size) / hel(mean)
            report["conditional_law_affinity"] = decimal(affinity)
            report["weighted_affinity_loss"] = decimal(hel(mean) * (1 - affinity))
        else:
            report["conditional_law_affinity"] = "undefined for a constant Boolean output"
        output["hellinger"] = report
        output["ok"] = bool(output["ok"] and hellinger_slack >= -tolerance)
    print(json.dumps(output, sort_keys=True, indent=2))
    if args.require_claimed and not output["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
