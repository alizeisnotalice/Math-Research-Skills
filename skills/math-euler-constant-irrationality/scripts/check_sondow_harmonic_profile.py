#!/usr/bin/env python3
"""Exact finite R84 harmonic profiles and conditional local-prime audits."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from functools import cache
from math import isqrt, lcm
from pathlib import Path
from typing import Any


Q = Fraction
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_q(value: Any, label: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not rational") from error


@cache
def harmonic(index: int) -> Q:
    if index < 0:
        raise ValueError("harmonic index must be nonnegative")
    return sum((Q(1, term) for term in range(1, index + 1)), Q())


def floor_q(value: Q) -> int:
    return value.numerator // value.denominator


def symbol(scales: list[Q], weights: list[Q], t: Q) -> Q:
    if t <= 0:
        raise ValueError("t must be positive")
    return sum((weight * harmonic(floor_q(scale / t)) for scale, weight in zip(scales, weights)), Q())


def primes_between(lower: int, upper: int) -> list[int]:
    if upper < 2 or upper < lower:
        return []
    sieve = bytearray(b"\x01") * (upper + 1)
    sieve[:2] = b"\x00\x00"
    for value in range(2, isqrt(upper) + 1):
        if sieve[value]:
            sieve[value * value : upper + 1 : value] = b"\x00" * (((upper - value * value) // value) + 1)
    return [value for value in range(max(2, lower), upper + 1) if sieve[value]]


def select_cutoff(raw: dict[str, Any], maximum: Q) -> tuple[Q, str, dict[str, Any]]:
    has_epsilon, has_truncation = "epsilon" in raw, "max_harmonic_index" in raw
    if has_epsilon == has_truncation:
        raise ValueError("supply exactly one of epsilon or max_harmonic_index")
    if has_epsilon:
        epsilon = parse_q(raw["epsilon"], "epsilon")
        if not 0 < epsilon <= maximum:
            raise ValueError("epsilon must lie in (0,max(scales)]")
        return epsilon, "explicit_epsilon", {"epsilon": qtext(epsilon)}
    count = raw["max_harmonic_index"]
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise ValueError("max_harmonic_index must be a positive integer")
    epsilon = maximum / (count + 1)
    return epsilon, "finite_profile_truncation", {
        "max_harmonic_index": count,
        "derived_epsilon": qtext(epsilon),
        "guarantee": "On the displayed range, every floor(lambda_i/t) is at most max_harmonic_index.",
    }


def finite_profile(scales: list[Q], weights: list[Q], epsilon: Q, maximum: Q) -> tuple[list[dict[str, Any]], Q]:
    breaks = {epsilon, maximum}
    for scale in scales:
        for denominator in range(1, floor_q(scale / epsilon) + 1):
            point = scale / denominator
            if epsilon <= point <= maximum:
                breaks.add(point)
    points = sorted(breaks)
    intervals: list[dict[str, Any]] = []
    nonzero_length = Q()
    for left, right in zip(points, points[1:]):
        value = symbol(scales, weights, right)
        length = right - left
        nonzero_length += length if value else Q()
        intervals.append({"interval": f"({qtext(left)},{qtext(right)}]", "length": qtext(length),
                          "value": qtext(value), "nonzero": bool(value)})
    return intervals, nonzero_length


def small_t_sign_certificate(scales: list[Q], weights: list[Q], epsilon: Q) -> dict[str, Any]:
    """R84 exact dyadic comparison, certifying all 0<t<=epsilon if it passes."""
    a, maximum = min(scales), max(scales)
    if epsilon > a:
        return {"passes": False, "reason": "epsilon_exceeds_minimum_scale"}
    ratio = maximum / a
    K = 0
    while (1 << K) < ratio:
        K += 1
    total_weight = sum(weights, Q())
    if not total_weight:
        return {"passes": False, "reason": "total_weight_is_zero", "K": K}
    adverse = sum((abs(weight) for weight in weights if weight * total_weight < 0), Q())
    threshold_index = floor_q(a / epsilon)
    left = abs(total_weight) * harmonic(threshold_index)
    right = Q(K) * adverse
    passes = left > right
    return {
        "passes": passes,
        "method": "dyadic_harmonic_comparison",
        "a_min_scale": qtext(a),
        "scale_ratio_max_over_min": qtext(ratio),
        "K": K,
        "total_weight": qtext(total_weight),
        "adverse_weight_sum": qtext(adverse),
        "threshold_index_floor_a_over_epsilon": threshold_index,
        "strict_test_left_abs_W_H": qtext(left),
        "strict_test_right_K_adverse": qtext(right),
        "conclusion": ("For every 0<t<=epsilon, F(t) has the sign of total_weight."
                       if passes else "The sufficient small-t sign test fails; no conclusion about the residual interval."),
    }


def residue_mod_prime(value: Q, prime: int) -> int:
    if value.denominator % prime == 0:
        raise ArithmeticError("symbol denominator is divisible by p")
    return (value.numerator % prime) * pow(value.denominator % prime, -1, prime) % prime


def residue_audit(raw: dict[str, Any], scales: list[Q], weights: list[Q]) -> dict[str, Any]:
    allowed = {"N", "prime_lower", "prime_upper", "local_blocks"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("residue_check may contain only N, prime_lower, prime_upper, local_blocks")
    N, lower, upper, blocks = raw.get("N"), raw.get("prime_lower"), raw.get("prime_upper"), raw.get("local_blocks")
    if isinstance(N, bool) or not isinstance(N, int) or N < 1:
        raise ValueError("residue_check.N must be a positive integer")
    if any(isinstance(x, bool) or not isinstance(x, int) or x < 2 for x in (lower, upper)) or lower > upper:
        raise ValueError("residue_check prime bounds must be integers with 2 <= lower <= upper")
    if not isinstance(blocks, list) or len(blocks) != len(scales):
        raise ValueError("residue_check.local_blocks must give one block per scale")
    parsed: list[tuple[int, int]] = []
    for block, scale in zip(blocks, scales):
        if not isinstance(block, dict) or set(block) - {"first_offset", "width"}:
            raise ValueError("each local block may contain only first_offset and width")
        offset, width = block.get("first_offset"), block.get("width")
        if any(isinstance(x, bool) or not isinstance(x, int) for x in (offset, width)) or offset < 1 or width < 0:
            raise ValueError("local-block first_offset must be >=1 and width must be >=0")
        first = floor_q(scale * N) + offset
        parsed.append((first, first + width - 1))
    upper_node = max((last for _, last in parsed), default=0)
    weight_denominator = lcm(*(weight.denominator for weight in weights))
    admissible: list[dict[str, Any]] = []
    excluded = {"weight_denominator": 0, "square_condition": 0, "local_block": 0, "symbol_denominator": 0}
    for prime in primes_between(lower, upper):
        if weight_denominator % prime == 0:
            excluded["weight_denominator"] += 1
            continue
        if prime * prime <= upper_node:
            excluded["square_condition"] += 1
            continue
        if any(first <= last and first <= (last // prime) * prime for first, last in parsed):
            excluded["local_block"] += 1
            continue
        value = symbol(scales, weights, Q(prime, N))
        try:
            residue = residue_mod_prime(value, prime)
        except ArithmeticError:
            excluded["symbol_denominator"] += 1
            continue
        admissible.append({"prime": prime, "t": qtext(Q(prime, N)), "symbol": qtext(value),
                           "residue_mod_prime": residue,
                           "predicted_status": "vanishing_residue" if residue == 0 else "nonzero_residue"})
    return {
        "scope": ("For every listed admissible prime, this checks only the elementary hypotheses for the conditional "
                  "reduction p*V_N=F_N(p/N) (mod p). It does not construct V_N or prove local integrality."),
        "N": N,
        "local_blocks_inclusive": [[first, last] if first <= last else [] for first, last in parsed],
        "weight_denominator": str(weight_denominator), "maximum_stated_node": upper_node,
        "admissible_primes": admissible, "admissible_count": len(admissible),
        "vanishing_residue_count": sum(item["residue_mod_prime"] == 0 for item in admissible),
        "nonzero_residue_count": sum(item["residue_mod_prime"] != 0 for item in admissible),
        "excluded_counts": excluded,
    }


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "scales", "weights", "epsilon", "max_harmonic_index", "small_t_sign_certificate", "residue_check", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input contains an unsupported field")
    if raw.get("mode") != "sondow_harmonic_profile":
        raise ValueError("mode must be sondow_harmonic_profile")
    unparsed_scales, unparsed_weights = raw.get("scales"), raw.get("weights")
    if not isinstance(unparsed_scales, list) or not isinstance(unparsed_weights, list) or not unparsed_scales or len(unparsed_scales) != len(unparsed_weights):
        raise ValueError("scales and weights must be nonempty lists of equal length")
    scales = [parse_q(value, f"scales[{index}]") for index, value in enumerate(unparsed_scales)]
    weights = [parse_q(value, f"weights[{index}]") for index, value in enumerate(unparsed_weights)]
    if any(value <= 0 for value in scales):
        raise ValueError("all scales must be positive")
    maximum = max(scales)
    epsilon, cutoff_kind, cutoff_detail = select_cutoff(raw, maximum)
    intervals, finite_nonzero = finite_profile(scales, weights, epsilon, maximum)
    request_sign = raw.get("small_t_sign_certificate", False)
    if not isinstance(request_sign, bool):
        raise ValueError("small_t_sign_certificate must be boolean")
    sign_data = small_t_sign_certificate(scales, weights, epsilon) if request_sign else None
    residual_resolved = bool(sign_data and sign_data["passes"])
    total_nonzero: Q | None = finite_nonzero + epsilon if residual_resolved else None
    result: dict[str, Any] = {
        "status": "finite_harmonic_profile_certified", "scales": [qtext(value) for value in scales],
        "weights": [qtext(value) for value in weights], "cutoff_kind": cutoff_kind, "cutoff": cutoff_detail,
        "resolved_range": f"({qtext(epsilon)},{qtext(maximum)}]", "profile": intervals,
        "nonzero_support_length_on_resolved_range": qtext(finite_nonzero),
        "zero_support_length_on_resolved_range": qtext((maximum-epsilon)-finite_nonzero),
        "residual_interval": f"(0,{qtext(epsilon)}]",
        "residual_status": "certified_nonzero" if residual_resolved else "unresolved",
        "total_nonzero_support_length": qtext(total_nonzero) if total_nonzero is not None else None,
        "claim_scope": ("Exact finite step profile on the displayed range. A total support length is emitted only if "
                        "the separate exact small-t sign certificate resolves the entire residual interval; otherwise "
                        "the residual is explicitly unresolved. No asymptotic reduced-denominator claim is made."),
        "L_N_separation": {"finite_L": "No interpolation degree L is used in the profile calculation.",
                           "finite_N": "N appears only in the optional finite residue audit.",
                           "asymptotic_condition_not_checked": "R84 additionally needs L_i=O(sqrt(N)), subexponential weight height, local integrality, and the small-prime estimate."},
    }
    if sign_data is not None:
        result["small_t_sign_certificate"] = sign_data
    if "residue_check" in raw:
        result["residue_audit"] = residue_audit(raw["residue_check"], scales, weights)
    expected = raw.get("expected")
    if expected is not None:
        observed: dict[str, Any] = {"resolved_nonzero_length": result["nonzero_support_length_on_resolved_range"],
                                    "residual_status": result["residual_status"], "total_nonzero_support_length": result["total_nonzero_support_length"]}
        if "residue_audit" in result:
            observed.update({key: result["residue_audit"][key] for key in ("admissible_count", "vanishing_residue_count", "nonzero_residue_count")})
        if not isinstance(expected, dict) or set(expected) - set(observed):
            raise ValueError("expected contains an unsupported assertion")
        for key, value in expected.items():
            if value != observed[key]:
                raise AssertionError(f"expected {key}={value!r}, observed {observed[key]!r}")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8") as handle:
            result = certificate(json.load(handle))
    except (OSError, ValueError, ArithmeticError, AssertionError) as error:
        parser.exit(2, f"certificate error: {error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
