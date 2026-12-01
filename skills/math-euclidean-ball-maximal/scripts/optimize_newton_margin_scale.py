#!/usr/bin/env python3
"""Find a rational Newton-budget scale for a fixed relative margin profile."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

from solve_ball_fixed_source_budget import show

from enclose_atomic_ball_level_ratio import nth_root_upper


Q = Fraction


def optimize_profile(
    dimension: int,
    tau: Q,
    shapes: list[tuple[Q, Q, Q]],
    steps: int,
    bits: int,
) -> dict:
    """Each shape is (closed support radius, positive margin, positive mass)."""
    power = Q(dimension, dimension - 2)
    q_total = sum((mass / margin**2 for _, margin, mass in shapes), Q()) / tau
    total_mass = sum((mass for _, _, mass in shapes), Q())
    factor = tau / total_mass

    def inner(scale):
        return sum(((radius + scale * margin)**dimension for radius, margin, _ in shapes), Q())

    def derivative_sign(scale):
        increasing = dimension * sum(
            (margin * (radius + scale * margin)**(dimension - 1) for radius, margin, _ in shapes), Q()
        )
        left = (scale * increasing / (2 * power))**power.denominator
        right = (q_total / scale**2)**power.numerator
        return (left > right) - (left < right)

    def exterior_interval(scale):
        argument = (q_total / scale**2)**power.numerator
        if power.denominator == 1:
            return argument, argument
        upper = nth_root_upper(argument, power.denominator, bits)
        lower = upper if upper**power.denominator == argument else max(Q(), upper - Q(1, 2**bits))
        return lower, upper

    def value_upper(scale):
        return factor * (inner(scale) + exterior_interval(scale)[1])

    lo = hi = Q(1)
    while derivative_sign(lo) > 0:
        hi, lo = lo, lo / 2
    while derivative_sign(hi) < 0:
        lo, hi = hi, 2 * hi
    if derivative_sign(lo) == 0:
        hi = lo
    elif derivative_sign(hi) == 0:
        lo = hi
    for _ in range(steps):
        if lo == hi:
            break
        mid = (lo + hi) / 2
        sign = derivative_sign(mid)
        if sign < 0:
            lo = mid
        elif sign > 0:
            hi = mid
        else:
            lo = hi = mid
    trial_upper, trial_scale = min(
        (value_upper(scale), scale) for scale in {Q(1), lo, hi, (lo + hi) / 2}
    )
    lower = factor * (inner(lo) + exterior_interval(hi)[0])
    return {
        "minimizing_scale_bracket": [lo, hi],
        "bracket_derivative_signs": [derivative_sign(lo), derivative_sign(hi)],
        "selected_scale": trial_scale,
        "best_profile_value_lower": lower,
        "selected_value_upper": trial_upper,
        "initial_value_upper": value_upper(Q(1)),
        "precision_bits": bits,
        "bisection_steps": steps,
    }


def optimize(raw: dict, steps: int, bits: int) -> dict:
    from certify_atomic_newton_volume_budget import certify, parse_case

    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    parsed = parse_case({"claimed_normalized_budget": "1", **raw})
    blocks = parsed.blocks
    shapes = [(block.support_radius, block.margin, block.mass) for block in blocks]
    result = optimize_profile(parsed.dimension, parsed.tau, shapes, steps, bits)
    scale = result["selected_scale"]
    margins = {block.id: str(scale * block.margin) for block in blocks}
    candidate = {
        **raw,
        "blocks": [{**block, "margin": margins[block["id"]]} for block in raw["blocks"]],
        "claimed_normalized_budget": str(result["selected_value_upper"]),
    }
    verified = certify(parse_case(candidate))
    if verified["status"] != "accepted":
        raise ArithmeticError("the independent Newton budget checker rejected the selected scale")
    return {
        **result,
        "status": "certified",
        "candidate_input": candidate,
        "verified_by_budget_checker": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Newton block geometry with a relative margin profile")
    parser.add_argument("--output", type=Path, help="optional checker-compatible optimized input")
    parser.add_argument("--steps", type=int, default=24)
    parser.add_argument("--precision-bits", type=int, default=48)
    args = parser.parse_args()
    if args.steps < 0 or args.precision_bits < 0:
        parser.error("--steps and --precision-bits must be nonnegative")
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        report = optimize(raw, args.steps, args.precision_bits)
        if args.output:
            args.output.write_text(json.dumps(report["candidate_input"], indent=2, sort_keys=True) + "\n",
                                   encoding="utf-8")
        print(json.dumps(show(report), indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
