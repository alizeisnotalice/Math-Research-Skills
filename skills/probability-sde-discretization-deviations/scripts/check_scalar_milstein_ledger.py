#!/usr/bin/env python3
"""Check an exact finite scalar Milstein update and a frozen-coefficient Euler comparison.

The input contains local values of b, sigma and sigma' along a supplied finite path.
It validates the source horizon m=eta^-2 and evaluates the scalar form of equation
(1.3) in arXiv:2510.03053v1. It does not infer a globally defined SDE coefficient.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import sys
from typing import Any


def rational(value: Any, name: str) -> Fraction:
    if type(value) not in (int, str):
        raise ValueError(f"{name} must be an exact rational string or integer")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def square_root(value: Fraction) -> Fraction:
    if not 0 < value < 1:
        raise ValueError("eta must be strictly between zero and one")
    numerator_root = isqrt(value.numerator)
    denominator_root = isqrt(value.denominator)
    if numerator_root * numerator_root != value.numerator or denominator_root * denominator_root != value.denominator:
        raise ValueError("this exact checker requires eta to be a rational square")
    return Fraction(numerator_root, denominator_root)


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def expected(data: dict[str, Any], key: str, actual: Fraction) -> None:
    if key in data:
        claimed = rational(data[key], f"expect.{key}")
        if claimed != actual:
            raise ValueError(f"{key}={show(actual)} differs from claimed {show(claimed)}")


def evaluate(data: dict[str, Any]) -> dict[str, Any]:
    eta = rational(data.get("eta"), "eta")
    root_eta = square_root(eta)
    horizon = Fraction(1, 1) / (eta * eta)
    if horizon.denominator != 1:
        raise ValueError("eta^-2 must be an integer observation horizon")
    step_count = horizon.numerator
    steps = data.get("steps")
    gradients = data.get("gradient_values")
    if not isinstance(steps, list) or not isinstance(gradients, list):
        raise ValueError("steps and gradient_values must be lists")
    if len(steps) != step_count or len(gradients) != step_count:
        raise ValueError(f"source horizon requires exactly {step_count} steps and gradients")
    state_milstein = rational(data.get("initial_state"), "initial_state")
    state_frozen_euler = state_milstein
    asserts_equal = data.get("assert_paths_equal", False)
    claims = data.get("expect", {})
    if type(asserts_equal) is not bool or not isinstance(claims, dict):
        raise ValueError("assert_paths_equal must be Boolean and expect must be an object")
    first_disagreement = None
    martingale = Fraction()
    predictable_bracket = Fraction()
    realized_bracket = Fraction()
    correction_total = Fraction()
    for index, (step, gradient_raw) in enumerate(zip(steps, gradients)):
        if not isinstance(step, dict):
            raise ValueError(f"steps[{index}] must be an object")
        drift = rational(step.get("drift"), f"steps[{index}].drift")
        diffusion = rational(step.get("diffusion"), f"steps[{index}].diffusion")
        derivative = rational(step.get("diffusion_derivative"), f"steps[{index}].diffusion_derivative")
        normal = rational(step.get("normal_increment"), f"steps[{index}].normal_increment")
        gradient = rational(gradient_raw, f"gradient_values[{index}]")
        correction = derivative * diffusion * (normal * normal - 1)
        em_increment = eta * drift + root_eta * diffusion * normal
        milstein_increment = em_increment + eta * correction / 2
        state_frozen_euler += em_increment
        state_milstein += milstein_increment
        if first_disagreement is None and state_milstein != state_frozen_euler:
            first_disagreement = index + 1
        correction_total += eta * correction / 2
        martingale -= eta * gradient * diffusion * normal
        predictable_bracket += eta * eta * (gradient * diffusion) ** 2
        realized_bracket += eta * eta * (gradient * diffusion * normal) ** 2
    difference = state_milstein - state_frozen_euler
    if difference != correction_total:
        raise AssertionError("trajectory difference does not equal accumulated Milstein correction")
    if asserts_equal and first_disagreement is not None:
        raise ValueError(f"Milstein and frozen Euler paths first disagree after step {first_disagreement}")
    expected(claims, "milstein_final_state", state_milstein)
    expected(claims, "frozen_euler_final_state", state_frozen_euler)
    expected(claims, "milstein_minus_frozen_euler", difference)
    expected(claims, "martingale_sum", martingale)
    expected(claims, "predictable_bracket", predictable_bracket)
    expected(claims, "realized_bracket", realized_bracket)
    return {
        "accepted": True,
        "eta": show(eta),
        "source_observation_horizon": step_count,
        "milstein_final_state": show(state_milstein),
        "frozen_euler_final_state": show(state_frozen_euler),
        "first_step_with_unequal_states": first_disagreement,
        "milstein_minus_frozen_euler": show(difference),
        "martingale_sum": show(martingale),
        "predictable_bracket_Y_eta": show(predictable_bracket),
        "realized_bracket_V_eta": show(realized_bracket),
        "scope": (
            "Finite scalar ledger. The Euler sum reuses coefficients along the Milstein path. "
            "The program does not independently evaluate coefficients along the Euler states or verify "
            "global coefficient assumptions, invariant measures, Poisson regularity, or "
            "the CLT/Cramer-type moderate-deviation conclusion."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text())
        if not isinstance(document, dict):
            raise ValueError("top-level JSON value must be an object")
        print(json.dumps(evaluate(document), ensure_ascii=False, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"accepted": False, "error": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
