#!/usr/bin/env python3
"""Exact R81 short-harmonic phase transfer with R82 design guidance.

The construction is deliberately tied to the installed R77 verifier.  It
rebuilds both adjacent Todd-scaled approximants, not a floating approximation
to them.  Its residue convention is always the canonical representative in
``[0, 1)``.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
import importlib.util
import json
from math import ceil, comb, factorial, floor, isqrt, lcm, prod
from pathlib import Path
import sys
from typing import Any


Q = Fraction
MODE = "sondow_adjacent_short_shift"
METHOD = "r81_short_harmonic_shift_r82_guidance_v1"
R77_FILENAME = "check_sondow_todd_scaled_interval.py"
sys.set_int_max_str_digits(0)


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_qtext(value: Any, name: str) -> Q:
    if not isinstance(value, str):
        raise ValueError(f"{name} must be a rational string")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be a rational string") from error


def circular_residue(value: Q) -> Q:
    """The unique representative of a rational class modulo one in [0, 1)."""
    return Q(value.numerator % value.denominator, value.denominator)


def load_r77() -> Any:
    location = Path(__file__).with_name(R77_FILENAME)
    if not location.is_file():
        raise FileNotFoundError(f"required sibling verifier is absent: {R77_FILENAME}")
    spec = importlib.util.spec_from_file_location("r77_todd_scaled_interval", location)
    if spec is None or spec.loader is None:
        raise ImportError("could not load the R77 Todd verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def local_coefficients(degree: int, r77: Any) -> tuple[int, dict[int, int], Q, Q, Q]:
    """Return b, C_{L,k}, U_L, and strict scaled-error bounds from R77 data."""
    start = 3 * degree * degree // 20
    weights = r77.centered_weights(start + degree // 2)
    todd_multiplier, _ = r77.todd(degree)
    base = [todd_multiplier * coefficient for coefficient in r77.gregory(degree)]
    if any(value.denominator != 1 for value in base):
        raise ArithmeticError("Todd multiplier did not make the Gregory row integral")
    nodes: Counter[int] = Counter()
    for grid_start in (start, start + 1):
        row = [value.numerator for value in base]
        moments = [0] * (degree + 1)
        for offset in range(degree):
            weight = weights.get(grid_start + offset, 0)
            if weight and r77.grid_start(grid_start + offset, weight, start) == grid_start:
                moments = [old + weight * coefficient for old, coefficient in zip(moments, row)]
            row = [row[0]] + [row[index] + row[index - 1] for index in range(1, degree + 1)]
        for order, coefficient in enumerate(moments):
            for offset in range(order + 1):
                nodes[grid_start + offset] += (-1) ** (order - offset) * comb(order, offset) * coefficient
    if sum(nodes.values()) != todd_multiplier:
        raise ArithmeticError("local Newton nodes do not have the Todd endpoint mass")
    suffix = 0
    columns: dict[int, int] = {}
    for index in range(start + degree, start - 1, -1):
        suffix += nodes[index + 1]
        columns[index] = suffix
    core = r77.one(degree)
    scaled = Q(core["todd_multiplier_T_L"]["value"]) * parse_qtext(core["approximant_A"], "R77 approximant")
    reconstructed = todd_multiplier * r77.harmonic(start - 1) + sum((Q(coefficient, index) for index, coefficient in columns.items()), Q())
    if reconstructed != scaled:
        raise ArithmeticError("short-harmonic expansion disagrees with the R77 approximant")
    lower = parse_qtext(core["scaled_error"]["strict_lower"], "R77 scaled lower error")
    upper = parse_qtext(core["scaled_error"]["strict_upper"], "R77 scaled upper error")
    if not Q() < lower < upper:
        raise ArithmeticError("R77 scaled error interval is not strictly positive")
    return start, columns, scaled, lower, upper


def log_series(x: Q, bits: int) -> tuple[Q, Q]:
    """Dyadic outward enclosure of log(x), used only for the R82 guide."""
    t = (x - 1) / (x + 1)
    total, power, order = Q(), t, 1
    while True:
        total += 2 * power / order
        power *= t * t
        order += 2
        tail = 2 * power / (order * (1 - t * t))
        if tail <= Q(1, 1 << bits):
            scale = 1 << bits
            return Q(floor(total * scale), scale), Q(ceil((total + tail) * scale), scale)


@cache
def log_interval(integer: int, bits: int) -> tuple[Q, Q]:
    if integer < 1:
        raise ValueError("positive log argument required")
    exponent = integer.bit_length() - 1
    lower_two, upper_two = log_series(Q(2), bits)
    lower_mantissa, upper_mantissa = log_series(Q(integer, 1 << exponent), bits)
    return exponent * lower_two + lower_mantissa, exponent * upper_two + upper_mantissa


def log_bounds(value: Q) -> tuple[Q, Q]:
    low_num, high_num = log_interval(value.numerator, 160)
    low_den, high_den = log_interval(value.denominator, 160)
    return low_num - high_den, high_num - low_den


def entropy_bounds(value: Q) -> tuple[Q, Q]:
    low, high = log_bounds(value)
    other_low, other_high = log_bounds(1 - value)
    return -value * high - (1 - value) * other_high, -value * low - (1 - value) * other_low


def decimal_bounds(lower: Q, upper: Q, places: int = 15) -> list[str]:
    scale = 10 ** places
    def show(value: int) -> str:
        sign = "-" if value < 0 else ""
        whole, remainder = divmod(abs(value), scale)
        return f"{sign}{whole}.{remainder:0{places}d}"
    return [show(floor(lower * scale)), show(ceil(upper * scale))]


def r82_guidance() -> dict[str, Any]:
    """Replay the R82 rational-log enclosure, independently of any float."""
    low, high = Q(12, 25), Q(49, 100)
    half = Q(1, 2)
    for _ in range(66):
        midpoint = (low + high) / 2
        derivative_low, derivative_high = log_bounds((half + midpoint) / (half - midpoint))
        if midpoint * derivative_high < 2:
            low = midpoint
        elif midpoint * derivative_low > 2:
            high = midpoint
        else:
            raise ArithmeticError("R82 derivative enclosure meets zero")
    c_low, c_high = 16 * low * low / 25, 16 * high * high / 25
    k_low = log_bounds(c_low * c_low / (half * half - low * low))[0] / 2
    k_high = log_bounds(c_high * c_high / (half * half - high * high))[1] / 2
    scale = 1 << 96
    root = isqrt(15 * scale * scale)
    x_low, x_high = half - Q(root + 1, 8 * scale), half - Q(root, 8 * scale)
    current_low_log, current_high_log = log_bounds(Q(3, 20))
    current_low = 2 + current_low_log + entropy_bounds(x_low)[0]
    current_high = 2 + current_high_log + entropy_bounds(x_high)[1]
    if not (current_high < k_low and current_low > Q(1844, 10000)):
        raise ArithmeticError("R82 optimum enclosure did not separate the current translation")
    return {
        "admissible_fixed_quadratic_translations": "0 < c < 4/25; b_L=floor(c*L^2)",
        "boundary_c_equals_4_over_25": "Only along subsequences for which every cell remains in the two grids does the same limiting exponent apply; this endpoint cannot improve the optimum.",
        "rate_formula": "kappa(c)=2+log(c)+h(1/2-5*sqrt(c)/4), h(x)=-x log(x)-(1-x) log(1-x)",
        "installed_r77_coefficient": "3/20",
        "optimal_translation_c_interval": decimal_bounds(c_low, c_high),
        "optimal_decay_kappa_interval": decimal_bounds(k_low, k_high),
        "installed_decay_kappa_interval": decimal_bounds(current_low, current_high),
        "strict_possible_gain_interval": decimal_bounds(k_low - current_high, k_high - current_low),
        "scope": "This sharp asymptotic comparison applies only to the specified log-free telescope, nearest-integer placements, and fixed quadratic starts. It neither proves an R81 residue hit nor constrains different constructions.",
    }


def require_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    allowed = {
        "prior_residue": result["mod_one_transfer"]["prior_circular_residue"],
        "successor_residue": result["mod_one_transfer"]["successor_circular_residue"],
        "strict_increment_interval": result["strict_short_increment_interval"]["contains_increment"],
        "short_window_length": result["short_harmonic_window"]["length"],
        "r82_possible_gain_interval": result["r82_fixed_quadratic_guidance"]["strict_possible_gain_interval"],
    }
    if set(expected) - set(allowed):
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if allowed[key] != value:
            raise AssertionError(f"expected {key}={value!r}, observed {allowed[key]!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "method", "degree", "start", "next_start", "asserted_prior_circular_residue", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input may contain only mode, method, degree, start, next_start, asserted_prior_circular_residue, and expected")
    if raw.get("mode") != MODE or raw.get("method") != METHOD:
        raise ValueError(f"mode must be {MODE} and method must be {METHOD}")
    degree, start, next_start = raw.get("degree"), raw.get("start"), raw.get("next_start")
    if type(degree) is not int or not 40 <= degree <= 384:
        raise ValueError("degree must be an integer in 40..384")
    intended_start = 3 * degree * degree // 20
    intended_next_start = 3 * (degree + 1) * (degree + 1) // 20
    if type(start) is not int or start != intended_start:
        raise ValueError("start is required and must equal floor(3*degree^2/20)")
    if type(next_start) is not int or next_start != intended_next_start:
        raise ValueError("next_start is required and must equal floor(3*(degree+1)^2/20)")

    r77 = load_r77()
    old_start, old_columns, old_scaled, old_lower, old_upper = local_coefficients(degree, r77)
    new_start, new_columns, new_scaled, new_lower, new_upper = local_coefficients(degree + 1, r77)
    old_todd, _ = r77.todd(degree)
    new_todd, _ = r77.todd(degree + 1)
    if new_todd % old_todd:
        raise ArithmeticError("adjacent Todd multipliers are not nested")
    jump = new_todd // old_todd
    last = new_start + degree + 1
    coefficients = [new_todd * int(index < new_start) + new_columns.get(index, 0) - jump * old_columns.get(index, 0)
                    for index in range(old_start, last + 1)]
    increment = sum((Q(coefficient, index) for index, coefficient in zip(range(old_start, last + 1), coefficients)), Q())
    if increment != new_scaled - jump * old_scaled:
        raise ArithmeticError("short harmonic sum does not equal the adjacent scaled increment")
    strict_lower, strict_upper = jump * old_lower - new_upper, jump * old_upper - new_lower
    if not strict_lower < increment < strict_upper:
        raise ArithmeticError("strict R77 bounds do not contain the local increment")
    local_denominator = lcm(*range(old_start, last + 1))
    length = last - old_start + 1
    baseline, remainder = divmod(prod(range(old_start, last + 1)), factorial(length - 1))
    if remainder or local_denominator % baseline or lcm(*range(1, length)) % (local_denominator // baseline):
        raise ArithmeticError("short-window denominator accounting failed")
    prior_residue = circular_residue(old_scaled)
    successor_residue = circular_residue(new_scaled)
    transferred_residue = circular_residue(jump * prior_residue + increment)
    if transferred_residue != successor_residue:
        raise ArithmeticError("mod-one short-shift transfer disagrees with successor residue")
    assertion = raw.get("asserted_prior_circular_residue")
    if assertion is not None:
        supplied = parse_qtext(assertion, "asserted_prior_circular_residue")
        if not Q() <= supplied < 1:
            raise ValueError("asserted_prior_circular_residue must use the canonical interval [0,1)")
        if supplied != prior_residue:
            raise AssertionError("asserted_prior_circular_residue disagrees with the exact R77 residue")
    result: dict[str, Any] = {
        "status": "finite_adjacent_short_shift_certified",
        "claim_scope": "This is an exact finite R81 recurrence plus R82 asymptotic design guidance. It does not establish an eventual residue hit, an infinite subsequence, or irrationality of gamma.",
        "construction": "R77 Todd-scaled Gregory approximants at L and L+1; R81 local Newton coefficients on the overlap window",
        "degree_L": degree,
        "grid_starts": {"b_L": old_start, "b_L_plus_1": new_start},
        "todd": {"T_L": str(old_todd), "T_L_plus_1": str(new_todd), "jump_r_L": str(jump)},
        "short_harmonic_window": {
            "inclusive_block": [old_start, last],
            "length": length,
            "nonzero_integer_coefficients": sum(value != 0 for value in coefficients),
            "increment_W_L": qtext(increment),
            "increment_sign": (increment > 0) - (increment < 0),
            "local_lcm_bit_length": local_denominator.bit_length(),
            "reduced_increment_denominator_bit_length": increment.denominator.bit_length(),
        },
        "strict_short_increment_interval": {
            "object": "W_L=U_(L+1)-r_L*U_L",
            "strict_lower": qtext(strict_lower),
            "strict_upper": qtext(strict_upper),
            "contains_increment": True,
            "derivation": "r_L*lower_L-upper_(L+1) < W_L < r_L*upper_L-lower_(L+1)",
        },
        "mod_one_transfer": {
            "canonical_interval": "[0,1)",
            "prior_circular_residue": qtext(prior_residue),
            "successor_circular_residue": qtext(successor_residue),
            "transfer_formula": "rho_(L+1)=(r_L*rho_L+W_L) mod 1",
            "transferred_circular_residue": qtext(transferred_residue),
            "identity_holds": True,
        },
        "r82_fixed_quadratic_guidance": r82_guidance(),
    }
    require_expected(raw.get("expected"), result)
    return result


def self_test() -> dict[str, Any]:
    checks = 0
    for denominator in range(1, 40):
        for numerator in range(-2 * denominator, 2 * denominator + 1):
            residue = circular_residue(Q(numerator, denominator))
            if not Q() <= residue < 1 or residue != Q(numerator, denominator) % 1:
                raise ArithmeticError("circular-residue canonicalization failed")
            checks += 1
    guide = r82_guidance()
    if guide["strict_possible_gain_interval"] != ["0.000000127801982", "0.000000127801983"]:
        raise ArithmeticError("R82 guide no longer matches its rational-log certificate")
    return {"status": "self_test_passed", "signed_rational_residue_cases": checks, "r82_gain_interval": guide["strict_possible_gain_interval"]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    result = self_test() if args.self_test else certificate(json.loads(args.input.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError, FileNotFoundError, ImportError, TypeError, ValueError) as error:
        print(f"certificate rejected: {error}", file=sys.stderr)
        raise SystemExit(2)
