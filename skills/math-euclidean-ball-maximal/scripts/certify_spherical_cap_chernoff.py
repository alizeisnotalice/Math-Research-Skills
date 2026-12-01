#!/usr/bin/env python3
"""Certify a rational Chernoff tail under a spherical frame MGF contract.

The JSON input contains exactly ``direction_count``, ``cap_probability_upper``,
``hit_count``, ``frame_bound``, ``e_terms``, and
``claimed_probability_upper``.  Every scalar other than the two counts is an
exact rational string or an integer.  The result is conditional on the
spherical-frame MGF inequality recorded in the accompanying reference.  This
optional frame input verifies the geometric operator hypothesis.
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


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational, never a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational: {value!r}") from exc


def positive_integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def exp_one_upper(terms: int) -> Q:
    """Return a rational upper bound for e from a Taylor sum and geometric tail.

    For N>=1, the remaining Taylor tail after degree N is at most
    1/(N*N!).  The bound is intentionally elementary, exact, and visible in
    the resulting certificate.
    """
    partial = sum((Q(1, math.factorial(index)) for index in range(terms + 1)), Q(0))
    return partial + Q(1, terms * math.factorial(terms))


def frame_evidence(path: Path, directions: int, frame: Q) -> dict[str, Any]:
    """Recheck a matching finite frame without reproducing its geometry."""
    source = Path(__file__).with_name("certify_ball_common_line_frame.py")
    specification = importlib.util.spec_from_file_location("ball_common_line_frame", source)
    if specification is None or specification.loader is None:
        raise ValueError("could not load the adjacent common-line frame checker")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    result, code = module.certify(module.read_case(path))
    if code != 0 or not result["claim_verified"]:
        raise ValueError("the supplied frame input did not certify its Bessel cap")
    if result["line_count"] != directions:
        raise ValueError("the supplied frame line_count must equal direction_count")
    if Q(result["bessel_cap"]) != frame:
        raise ValueError("the supplied frame bessel_cap must equal frame_bound")
    return {
        "checker": source.name,
        "line_count": result["line_count"],
        "bessel_cap": result["bessel_cap"],
        "residual_is_positive_semidefinite": result["residual_is_positive_semidefinite"],
    }


def powered_comparison(base: Q, exponent: Q, cap: Q) -> dict[str, Any]:
    """Compare a rational power with a rational cap by exact cross-powers."""
    if not (Q(0) < base < 1 and Q(0) < cap < 1 and exponent > 0):
        raise ValueError("internal error: powered comparison needs bases in (0,1)")
    numerator, denominator = exponent.numerator, exponent.denominator
    left = base.numerator ** numerator * cap.denominator ** denominator
    right = base.denominator ** numerator * cap.numerator ** denominator
    return {
        "base": text(base),
        "exponent_numerator": numerator,
        "exponent_denominator": denominator,
        "claimed_cap": text(cap),
        "comparison": "base^exponent_numerator <= claimed_cap^exponent_denominator",
        "left_integer": str(left),
        "right_integer": str(right),
        "holds": left <= right,
    }


def certificate(data: dict[str, Any], frame_path: Path | None = None) -> tuple[dict[str, Any], int]:
    required = {
        "direction_count", "cap_probability_upper", "hit_count", "frame_bound", "e_terms",
        "claimed_probability_upper",
    }
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("input must contain exactly " + ", ".join(sorted(required)))
    directions = positive_integer(data["direction_count"], "direction_count")
    hits = positive_integer(data["hit_count"], "hit_count")
    terms = positive_integer(data["e_terms"], "e_terms")
    probability = rational(data["cap_probability_upper"], "cap_probability_upper")
    frame = rational(data["frame_bound"], "frame_bound")
    claimed = rational(data["claimed_probability_upper"], "claimed_probability_upper")
    if not Q(0) <= probability <= Q(1):
        raise ValueError("cap_probability_upper must lie in [0,1]")
    if frame < 1:
        raise ValueError("frame_bound must be at least one for a nonempty unit-direction family")
    if not Q(0) <= claimed <= Q(1):
        raise ValueError("claimed_probability_upper must lie in [0,1]")
    checked_frame = frame_evidence(frame_path, directions, frame) if frame_path is not None else None

    assumptions = (
        "For unit directions v_i, assume sum_i v_i v_i^T <= B I with the supplied B, "
        "and that every single spherical cap has probability at most p. The recorded "
        "spherical Brascamp--Lieb inequality then supplies the required MGF estimate."
    )
    if probability == 0 or hits > directions:
        reason = "zero_cap_probability" if probability == 0 else "hit_count_exceeds_direction_count"
        upper = Q(0)
        result = {
            "status": "accepted" if upper <= claimed else "rejected",
            "claim_verified": upper <= claimed,
            "scope": assumptions,
            "tail_event": f"N >= {hits}",
            "direction_count": directions,
            "frame_bound": text(frame),
            "cap_probability_upper": text(probability),
            "degenerate_reason": reason,
            "certified_probability_upper": text(upper),
            "claimed_probability_upper": text(claimed),
            "frame_evidence": checked_frame,
            "scope_limit": "The result bounds the stated spherical event. A maximal-function assertion requires additional geometry.",
        }
        return result, 0 if upper <= claimed else 1

    mean_upper = directions * probability
    if hits <= mean_upper:
        raise ValueError("require hit_count > direction_count * cap_probability_upper for the positive Chernoff tilt")
    exponent = Q(hits, 1) / (2 * frame)
    e_upper = exp_one_upper(terms)
    untrimmed_base = e_upper * mean_upper / hits
    # Handle caps and clipping before any potentially large integer powers.
    if claimed == 1:
        comparison = {"kind": "claimed_cap_is_one", "holds": True}
        accepted, reported_upper = True, "1"
    elif untrimmed_base >= 1:
        comparison = {"kind": "base_at_least_one", "holds": False, "base": text(untrimmed_base)}
        accepted, reported_upper = False, "1"
    elif claimed == 0:
        comparison = {"kind": "positive_base_cannot_certify_zero", "holds": False}
        accepted = False
        reported_upper = f"({text(untrimmed_base)})^({exponent.numerator}/{exponent.denominator})"
    else:
        comparison = powered_comparison(untrimmed_base, exponent, claimed)
        accepted = comparison["holds"]
        reported_upper = (
            text(untrimmed_base ** exponent.numerator)
            if exponent.denominator == 1
            else f"({text(untrimmed_base)})^({exponent.numerator}/{exponent.denominator})"
        )
    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": assumptions,
        "tail_event": f"N >= {hits}",
        "direction_count": directions,
        "frame_bound": text(frame),
        "cap_probability_upper": text(probability),
        "mean_upper": text(mean_upper),
        "chernoff_exponent": text(exponent),
        "e_taylor_degree": terms,
        "e_upper": text(e_upper),
        "untrimmed_base": text(untrimmed_base),
        "rational_power_comparison": comparison,
        "certified_probability_upper": reported_upper,
        "claimed_probability_upper": text(claimed),
        "frame_evidence": checked_frame,
        "derivation": "P(N>=k) <= (e*q*p/k)^(k/(2B)), then clip at 1. The rational-power comparison uses exact integer cross-powers, never a floating-point real power.",
        "scope_limit": "The result bounds the stated spherical event. A maximal-function assertion requires additional geometry.",
    }
    return result, 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        result = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(result, dict):
        raise ValueError("input JSON must be an object")
    return result


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_exit = certificate(read_case(examples / "spherical-cap-chernoff-positive.json"))
    rejected, rejected_exit = certificate(read_case(examples / "spherical-cap-chernoff-rejected.json"))
    zero, zero_exit = certificate(read_case(examples / "spherical-cap-chernoff-zero.json"))
    fractional, fractional_exit = certificate(
        read_case(examples / "spherical-cap-chernoff-fractional.json"),
        examples / "spherical-cap-chernoff-fractional-frame.json",
    )
    independent_e_upper = exp_one_upper(10)
    expected_base = independent_e_upper / 4
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_exit,
        "rejected_exit": rejected_exit,
        "zero_exit": zero_exit,
        "independent_e_upper": text(independent_e_upper),
        "independent_positive_base": text(expected_base),
        "positive_base": positive["untrimmed_base"],
        "positive_certified_upper": positive["certified_probability_upper"],
        "fractional_exponent": fractional["chernoff_exponent"],
        "fractional_frame_verified": fractional["frame_evidence"]["residual_is_positive_semidefinite"],
        "zero_certified_upper": zero["certified_probability_upper"],
        "all_checks_passed": (
            positive_exit == 0
            and rejected_exit == 1
            and zero_exit == 0
            and fractional_exit == 0
            and positive["untrimmed_base"] == text(expected_base)
            and positive["rational_power_comparison"]["holds"]
            and not rejected["rational_power_comparison"]["holds"]
            and fractional["rational_power_comparison"]["holds"]
            and zero["certified_probability_upper"] == "0"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="exact JSON tail-certificate input")
    group.add_argument("--self-test", action="store_true", help="run exact fixture checks")
    parser.add_argument("--frame", type=Path, help="optional compatible common-line-frame JSON to recheck")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certificate(read_case(args.input), args.frame)
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
