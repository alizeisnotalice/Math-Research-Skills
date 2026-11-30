#!/usr/bin/env python3
"""Exact finite-input checker for the averaged-grid entropy calculus.

Inputs are rational atoms and rational scales.  The partition of the shift
variable u in [0,1) is made exactly with fractions; only the final logarithm
evaluation is floating point.  This is a finite-instance checker, not a
certificate for an entropy-rate or dimension limit.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


TOL = 2.0e-12


def as_fraction(value: Any, *, name: str) -> Fraction:
    try:
        result = Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be an integer, decimal, or a/b rational") from exc
    return result


def parse_atoms(raw: Any, *, name: str) -> list[tuple[Fraction, Fraction]]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{name} must be a nonempty list of {{x, p}} objects")
    atoms: list[tuple[Fraction, Fraction]] = []
    total = Fraction(0)
    for index, atom in enumerate(raw):
        if not isinstance(atom, dict) or "x" not in atom or "p" not in atom:
            raise ValueError(f"{name}[{index}] must contain x and p")
        x = as_fraction(atom["x"], name=f"{name}[{index}].x")
        p = as_fraction(atom["p"], name=f"{name}[{index}].p")
        if p < 0:
            raise ValueError(f"{name}[{index}].p must be nonnegative")
        if p:
            atoms.append((x, p))
            total += p
    if total != 1:
        raise ValueError(f"{name} probabilities must sum exactly to 1; received {total}")
    return atoms


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def merge_atoms(atoms: list[tuple[Fraction, Fraction]]) -> list[tuple[Fraction, Fraction]]:
    merged: dict[Fraction, Fraction] = {}
    for x, p in atoms:
        merged[x] = merged.get(x, Fraction(0)) + p
    return sorted(merged.items())


def convolve(
    left: list[tuple[Fraction, Fraction]], right: list[tuple[Fraction, Fraction]]
) -> list[tuple[Fraction, Fraction]]:
    return merge_atoms([(x + y, px * py) for x, px in left for y, py in right])


def entropy(probabilities: list[Fraction]) -> float:
    return -sum(float(p) * math.log2(float(p)) for p in probabilities if p)


def load_log2_bounds():
    """Load the shared proof-oriented rational log enclosure without PATH changes."""
    source = (
        Path(__file__).resolve().parents[2]
        / "math-l03-rational-and-interval-certificates"
        / "scripts"
        / "rational_log_bounds.py"
    )
    specification = importlib.util.spec_from_file_location("rational_log_bounds", source)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load rational-log interval helper at {source}")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module.log2_bounds


def entropy_bounds(probabilities: list[Fraction], log2_bounds, terms: int) -> tuple[Fraction, Fraction]:
    """Closed rational bounds on -sum p log2 p for rational probabilities."""
    lower = Fraction(0)
    upper = Fraction(0)
    for probability in probabilities:
        if probability:
            log_lower, log_upper = log2_bounds(probability, terms)
            lower -= probability * log_upper
            upper -= probability * log_lower
    return lower, upper


def interval_record(lower: Fraction, upper: Fraction) -> dict[str, str]:
    """Emit exact endpoints plus a display-only decimal approximation."""
    return {
        "lower": str(lower),
        "upper": str(upper),
        "lower_decimal_approx": format(float(lower), ".17g"),
        "upper_decimal_approx": format(float(upper), ".17g"),
    }


def averaged_entropy(
    atoms: list[tuple[Fraction, Fraction]],
    scale: Fraction,
    *,
    log2_bounds=None,
    interval_terms: int | None = None,
) -> dict[str, Any]:
    """Compute H_s exactly over shift intervals, except for log2 evaluations."""
    if scale <= 0:
        raise ValueError("scale must be positive")

    breaks = {Fraction(0), Fraction(1)}
    for x, _ in atoms:
        quotient = x / scale
        fractional = quotient - floor_fraction(quotient)
        if fractional:
            breaks.add(1 - fractional)
    points = sorted(breaks)
    average = 0.0
    interval_lower = Fraction(0)
    interval_upper = Fraction(0)
    segment_entropies: list[dict[str, Any]] = []
    for lo, hi in zip(points, points[1:]):
        midpoint = (lo + hi) / 2
        labels: dict[int, Fraction] = {}
        for x, p in atoms:
            label = floor_fraction(x / scale + midpoint)
            labels[label] = labels.get(label, Fraction(0)) + p
        h = entropy(list(labels.values()))
        length = hi - lo
        average += float(length) * h
        if log2_bounds is not None and interval_terms is not None:
            lower, upper = entropy_bounds(list(labels.values()), log2_bounds, interval_terms)
            interval_lower += length * lower
            interval_upper += length * upper
        segment_entropies.append(
            {
                "u_interval": [str(lo), str(hi)],
                "entropy_bits": h,
                "cell_probabilities": {str(k): str(v) for k, v in sorted(labels.items())},
            }
        )

    fixed_labels: dict[int, Fraction] = {}
    for x, p in atoms:
        label = floor_fraction(x / scale)
        fixed_labels[label] = fixed_labels.get(label, Fraction(0)) + p
    result: dict[str, Any] = {
        "scale": str(scale),
        "H_s_bits": average,
        "H_s_fixed_shift_bits": entropy(list(fixed_labels.values())),
        "breakpoints_u": [str(point) for point in points],
        "segments": segment_entropies,
    }
    if log2_bounds is not None and interval_terms is not None:
        result["H_s_bits_rigorous_interval"] = {
            **interval_record(interval_lower, interval_upper),
        }
    return result


def report_for_law(
    atoms: list[tuple[Fraction, Fraction]],
    scale: Fraction,
    n: int,
    *,
    log2_bounds=None,
    interval_terms: int | None = None,
) -> dict[str, Any]:
    fine = averaged_entropy(atoms, scale, log2_bounds=log2_bounds, interval_terms=interval_terms)
    coarse = averaged_entropy(
        atoms, scale * n, log2_bounds=log2_bounds, interval_terms=interval_terms
    )
    gain = fine["H_s_bits"] - coarse["H_s_bits"]
    upper = math.log2(n)
    result: dict[str, Any] = {
        "H_s_bits": fine["H_s_bits"],
        "H_Ns_bits": coarse["H_s_bits"],
        "G_s_Ns_bits": gain,
        "nested_grid_bounds": {
            "integer_ratio": n,
            "lower_bound_bits": 0.0,
            "upper_bound_bits": upper,
            "holds_with_tolerance": -TOL <= gain <= upper + TOL,
        },
        "fine_grid": fine,
        "coarse_grid": coarse,
    }
    if log2_bounds is not None and interval_terms is not None:
        # The averaged bounds were accumulated exactly in averaged_entropy.
        fine_interval = fine.pop("H_s_bits_rigorous_interval")
        coarse_interval = coarse.pop("H_s_bits_rigorous_interval")
        fine_lower = Fraction(fine_interval["lower"])
        fine_upper = Fraction(fine_interval["upper"])
        coarse_lower = Fraction(coarse_interval["lower"])
        coarse_upper = Fraction(coarse_interval["upper"])
        gain_lower = fine_lower - coarse_upper
        gain_upper = fine_upper - coarse_lower
        log_n_lower, log_n_upper = log2_bounds(Fraction(n), interval_terms)
        result["rigorous_interval"] = {
            "terms": interval_terms,
            "H_s_bits": interval_record(fine_lower, fine_upper),
            "H_Ns_bits": interval_record(coarse_lower, coarse_upper),
            "G_s_Ns_bits": interval_record(gain_lower, gain_upper),
            "log2_N_bits": interval_record(log_n_lower, log_n_upper),
            "certifies_G_nonnegative": gain_lower >= 0,
            "certifies_G_at_most_log2_N": gain_upper <= log_n_lower,
        }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check the finite atomic averaged-grid entropy identities from Lemma 2.1."
    )
    parser.add_argument("input", help="JSON file containing atoms, s, and positive integer N")
    parser.add_argument(
        "--interval-terms",
        type=int,
        help="use this many atanh-series terms for closed rational log2 bounds",
    )
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError("top-level JSON value must be an object")
        atoms = parse_atoms(data.get("atoms"), name="atoms")
        scale = as_fraction(data.get("s"), name="s")
        if scale <= 0:
            raise ValueError("s must be positive")
        n = data.get("N")
        if not isinstance(n, int) or n <= 0:
            raise ValueError("N must be a positive integer")
        if args.interval_terms is not None and args.interval_terms < 1:
            raise ValueError("--interval-terms must be positive")
        log2_bounds = load_log2_bounds() if args.interval_terms is not None else None

        result: dict[str, Any] = {
            "scope": "finite bounded atomic law with exact rational atoms, rational scale, and base-2 entropy",
            "source_scope": "OpenAI entropy-rate manuscript, Lemma 2.1, physical pp. 5-6",
            "arithmetic": "grid partition and probabilities are exact Fractions; entropy values use IEEE-754 log2",
            "input_atoms": [{"x": str(x), "p": str(p)} for x, p in atoms],
            "s": str(scale),
            "N": n,
            "law": report_for_law(
                atoms,
                scale,
                n,
                log2_bounds=log2_bounds,
                interval_terms=args.interval_terms,
            ),
        }
        convolution_raw = data.get("convolution_atoms")
        if convolution_raw is not None:
            added = parse_atoms(convolution_raw, name="convolution_atoms")
            convolution_report = report_for_law(
                convolve(atoms, added),
                scale,
                n,
                log2_bounds=log2_bounds,
                interval_terms=args.interval_terms,
            )
            base_gain = result["law"]["G_s_Ns_bits"]
            sum_gain = convolution_report["G_s_Ns_bits"]
            convolution_result: dict[str, Any] = {
                "added_atoms": [{"x": str(x), "p": str(p)} for x, p in added],
                "sum_law": convolution_report,
                "source_claim_G_sum_ge_G_X": True,
                "holds_with_tolerance": sum_gain + TOL >= base_gain,
                "difference_bits": sum_gain - base_gain,
            }
            if args.interval_terms is not None:
                base_interval = result["law"]["rigorous_interval"]["G_s_Ns_bits"]
                sum_interval = convolution_report["rigorous_interval"]["G_s_Ns_bits"]
                difference_lower = Fraction(sum_interval["lower"]) - Fraction(base_interval["upper"])
                difference_upper = Fraction(sum_interval["upper"]) - Fraction(base_interval["lower"])
                convolution_result["rigorous_interval"] = {
                    "terms": args.interval_terms,
                    "G_sum_minus_G_X_bits": {
                        **interval_record(difference_lower, difference_upper),
                    },
                    "certifies_G_sum_at_least_G_X": difference_lower >= 0,
                }
            result["independent_convolution"] = convolution_result
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
