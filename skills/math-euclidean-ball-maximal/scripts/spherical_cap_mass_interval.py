#!/usr/bin/env python3
"""Enclose the mass of a one-coordinate open spherical cap."""
from __future__ import annotations

import argparse
from functools import cache
from fractions import Fraction
from math import comb, isqrt
import json
from pathlib import Path
import sys
from typing import Any

Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def square_root_interval(value: Q, bits: int) -> tuple[Q, Q]:
    """Directed dyadic bounds for sqrt(value), with value in [0,1]."""
    if not Q(0) <= value <= 1:
        raise ValueError("square-root input must lie in [0,1]")
    if value == 0 or value == 1:
        return value, value
    scale = 1 << bits
    floor_numerator = isqrt(value.numerator * scale * scale // value.denominator)
    lower = Q(floor_numerator, scale)
    return (lower, lower) if lower * lower == value else (lower, Q(floor_numerator + 1, scale))


def arctan_interval(value: Q, terms: int) -> tuple[Q, Q]:
    """Directed alternating-series bounds for atan(value), 0 <= value <= 1."""
    if not Q(0) <= value <= 1:
        raise ValueError("arctangent input must lie in [0,1]")
    if type(terms) is not int or terms < 1:
        raise ValueError("terms must be a positive integer")
    upper = sum(((-1) ** index * value ** (2 * index + 1) / (2 * index + 1)
                 for index in range(2 * terms - 1)), Q())
    return max(Q(0), upper - value ** (4 * terms - 1) / (4 * terms - 1)), upper


@cache
def pi_interval(terms: int) -> tuple[Q, Q]:
    """Machin's identity with exact alternating-series bounds."""
    five_lower, five_upper = arctan_interval(Q(1, 5), terms)
    large_lower, large_upper = arctan_interval(Q(1, 239), terms)
    lower = 16 * five_lower - 4 * large_upper
    upper = 16 * five_upper - 4 * large_lower
    if lower <= 0 or lower > upper:
        raise ArithmeticError("Machin pi enclosure failed")
    return lower, upper


def arctan_stable_interval(lower: Q, upper: Q, terms: int) -> tuple[Q, Q]:
    """Bound atan(z) over [lower, upper], reducing arguments near one."""
    if not Q(0) <= lower <= upper <= 1:
        raise ValueError("arctangent interval must lie in [0,1]")
    if lower >= Q(1, 2):
        pi_lower, pi_upper = pi_interval(terms)
        transformed_lower = (1 - upper) / (1 + upper)
        transformed_upper = (1 - lower) / (1 + lower)
        _, subtracted_upper = arctan_interval(transformed_upper, terms)
        subtracted_lower, _ = arctan_interval(transformed_lower, terms)
        return pi_lower / 4 - subtracted_upper, pi_upper / 4 - subtracted_lower
    direct_lower, _ = arctan_interval(lower, terms)
    _, direct_upper = arctan_interval(upper, terms)
    return direct_lower, direct_upper


def outward_dyadic_interval(lower: Q, upper: Q, bits: int) -> tuple[Q, Q]:
    """Coarsen rational endpoints outward to a dyadic grid."""
    scale = 1 << bits
    lower_out = Q(lower.numerator * scale // lower.denominator, scale)
    upper_out = Q(-((-upper.numerator * scale) // upper.denominator), scale)
    return lower_out, upper_out


def odd_cap_mass(dimension: int, threshold: Q) -> Q:
    """Exact cap mass for odd dimension at a threshold inside [-1,1]."""
    ell = (dimension - 1) // 2
    exponent = ell - 1
    density = Q(ell * comb(2 * ell, ell), 4 ** ell)
    integral = sum(((-1) ** index * comb(exponent, index)
                    * (1 - threshold ** (2 * index + 1)) / (2 * index + 1)
                    for index in range(exponent + 1)), Q())
    result = density * integral
    if not Q(0) <= result <= 1:
        raise ArithmeticError("polynomial cap formula left [0,1]")
    return result


def even_positive_cap_interval(dimension: int, threshold: Q, bits: int) -> tuple[Q, Q]:
    """Directed cap bounds for even dimension and 0 < threshold < 1."""
    pi_lower, pi_upper = pi_interval(bits)
    ratio_lower, ratio_upper = square_root_interval((1 - threshold) / (1 + threshold), bits)
    angle_lower, angle_upper = arctan_stable_interval(ratio_lower, ratio_upper, bits)
    lower, upper = 2 * angle_lower / pi_upper, 2 * angle_upper / pi_lower
    root_lower, root_upper = square_root_interval(1 - threshold * threshold, bits)
    # Starting at dimension two, integration by parts gives
    # I_{m+2}(t)=I_m(t)-c_m*t*(1-t^2)^((m-1)/2)/((m-1)*pi),
    # where the m-dimensional density is c_m/pi*(1-t^2)^((m-3)/2).
    # Here c_2=1 and c_{m+2}=m*c_m/(m-1).  Keep every factor directed.
    coefficient = Q(1)
    power = Q(1)
    for current in range(2, dimension, 2):
        factor = coefficient * threshold * power / (current - 1)
        lower -= factor * root_upper / pi_lower
        upper -= factor * root_lower / pi_upper
        coefficient *= Q(current, current - 1)
        power *= 1 - threshold * threshold
    lower, upper = max(Q(0), lower), min(Q(1), upper)
    return outward_dyadic_interval(lower, upper, bits)


def cap_mass_interval(dimension: int, threshold: Q, bits: int) -> tuple[Q, Q]:
    """Rational lower and upper bounds for Pr(U_1 > threshold), U uniform on S^(m-1)."""
    if type(dimension) is not int or dimension < 2:
        raise ValueError("dimension must be an integer at least 2")
    threshold = Q(threshold)
    if type(bits) is not int or bits < 1:
        raise ValueError("bits must be a positive integer")
    if threshold <= -1:
        return Q(1), Q(1)
    if threshold >= 1:
        return Q(0), Q(0)
    if threshold == 0:
        return Q(1, 2), Q(1, 2)
    if threshold < 0:
        low, high = cap_mass_interval(dimension, -threshold, bits)
        return 1 - high, 1 - low
    if dimension % 2:
        exact = odd_cap_mass(dimension, threshold)
        return exact, exact
    return even_positive_cap_interval(dimension, threshold, bits)


def certificate(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    required = {"dimension", "threshold", "bits", "claimed_lower", "claimed_upper"}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("input fields are " + ", ".join(sorted(required)))
    dimension, bits = data["dimension"], data["bits"]
    if type(dimension) is not int or type(bits) is not int:
        raise ValueError("dimension and bits must be integers")
    threshold = rational(data["threshold"], "threshold")
    claimed_lower = rational(data["claimed_lower"], "claimed_lower")
    claimed_upper = rational(data["claimed_upper"], "claimed_upper")
    if not Q(0) <= claimed_lower <= claimed_upper <= 1:
        raise ValueError("claimed endpoints must lie in [0,1] in increasing order")
    lower, upper = cap_mass_interval(dimension, threshold, bits)
    accepted = claimed_lower <= lower <= upper <= claimed_upper
    return {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "dimension": dimension,
        "threshold": text(threshold),
        "bits": bits,
        "certified_lower": text(lower),
        "certified_upper": text(upper),
        "claimed_lower": text(claimed_lower),
        "claimed_upper": text(claimed_upper),
        "method": "polynomial density" if dimension % 2 else "Machin pi and alternating arctangent bounds",
        "scope_limit": "This is one normalized spherical-coordinate cap mass. It is not a maximal-function bound.",
    }, 0 if accepted else 1


def read_case(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read input JSON {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input JSON must be an object")
    return data


def self_test() -> dict[str, Any]:
    three_lower, three_upper = cap_mass_interval(3, Q(1, 3), 8)
    zero_lower, zero_upper = cap_mass_interval(2, Q(0), 8)
    four_lower, four_upper = cap_mass_interval(4, Q(3, 5), 28)
    negative_lower, negative_upper = cap_mass_interval(6, Q(-3, 5), 28)
    positive_lower, positive_upper = cap_mass_interval(6, Q(3, 5), 28)
    return {
        "status": "exact-rational-self-test",
        "m3_uniform_coordinate": [text(three_lower), text(three_upper)],
        "m2_equator": [text(zero_lower), text(zero_upper)],
        "m4_three_fifths_bracket": [text(four_lower), text(four_upper)],
        "m6_symmetry_sum": [text(negative_lower + positive_upper), text(negative_upper + positive_lower)],
        "all_checks_passed": (
            (three_lower, three_upper) == (Q(1, 3), Q(1, 3))
            and (zero_lower, zero_upper) == (Q(1, 2), Q(1, 2))
            and Q(1, 10) < four_lower <= four_upper < Q(1, 5)
            and negative_lower + positive_upper == 1
            and negative_upper + positive_lower == 1
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certificate(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except (ArithmeticError, OSError, ValueError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
