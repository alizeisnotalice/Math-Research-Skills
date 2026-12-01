#!/usr/bin/env python3
"""Exact finite R80 binary-block checks for the R77 Todd-scaled approximants.

This program deliberately delegates construction of ``T_L A_L`` and its
strict positive error interval to the adjacent R77 checker.  It then performs
the R80 modular-doubling test using only integers.  A finite result is never
reported as a proof that Euler's constant is irrational.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import importlib.util
import json
from math import floor
from pathlib import Path
import sys
from typing import Any


Q = Fraction
MODE = "sondow_binary_witness"
METHOD = "r80_todd_scaled_binary_v1"
R77_FILENAME = "check_sondow_todd_scaled_interval.py"
sys.set_int_max_str_digits(0)


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_qtext(value: str) -> Q:
    if not isinstance(value, str):
        raise TypeError("an R77 rational must be encoded as a string")
    return Q(value)


def rounded(value: Q) -> int:
    """Nearest integer with ties rounded upward, matching R77 and R80."""
    return floor(value + Q(1, 2))


def ceil_log2(value: int) -> int:
    if type(value) is not int or value < 1:
        raise ValueError("ceil_log2 requires a positive integer")
    return (value - 1).bit_length()


def load_r77() -> Any:
    """Load the installed sibling verifier, rather than copying its formulae."""
    location = Path(__file__).with_name(R77_FILENAME)
    if not location.is_file():
        raise FileNotFoundError(f"required sibling verifier is absent: {R77_FILENAME}")
    spec = importlib.util.spec_from_file_location("r77_todd_scaled_interval", location)
    if spec is None or spec.loader is None:
        raise ImportError("could not load the R77 Todd verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def binary_block(numerator: int, denominator: int, depth: int) -> tuple[list[int], int, bool]:
    """Return odd positions and the exact half-open one-shot predicate.

    With ``y = numerator mod denominator``, the parity at bit j is odd iff
    ``denominator <= 4*y < 3*denominator``.  After D bits the block is
    nonempty iff ``d <= 2^(D+1)y < (2^(D+1)-1)d``.  This also fixes both
    endpoints without any floating-point rounding.
    """
    if type(denominator) is not int or denominator <= 0:
        raise ValueError("denominator must be a positive integer")
    if type(depth) is not int or depth < 1:
        raise ValueError("depth must be a positive integer")
    y0 = numerator % denominator
    y = y0
    odd: list[int] = []
    for bit in range(1, depth + 1):
        parity = denominator <= 4 * y < 3 * denominator
        rounded_parity = rounded(Q((1 << bit) * numerator, denominator)) % 2 == 1
        if parity != rounded_parity:
            raise ArithmeticError("modular bit test disagrees with exact nearest-integer parity")
        if parity:
            odd.append(bit)
        y = (2 * y) % denominator
    scale = 1 << (depth + 1)
    half_open = denominator <= scale * y0 < (scale - 1) * denominator
    if bool(odd) != half_open:
        raise ArithmeticError("iterated bit test disagrees with its half-open endpoint predicate")
    return odd, y0, half_open


def choose_depth(raw_depth: Any, maximum: int) -> int:
    if raw_depth is None or raw_depth == "auto":
        return maximum
    if type(raw_depth) is not int or not 1 <= raw_depth <= maximum:
        raise ValueError("bit_depth must be 'auto' or an integer in 1..ceil_log2(T_(L+1)/T_L)")
    return raw_depth


def require_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    binary = result["binary_block"]
    finite = result["finite_certificate"]
    allowed = {
        "block_has_odd_bit": binary["has_odd_bit"],
        "odd_positions": binary["odd_positions"],
        "effective_depth": binary["depth"],
        "strict_positive_error": finite["strict_positive_error"],
        "scaled_value_nonintegral_certificate": finite["scaled_value_nonintegral_certificate"],
    }
    if set(expected) - set(allowed):
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if allowed[key] != value:
            raise AssertionError(f"expected {key}={value!r}, observed {allowed[key]!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "method", "degree", "start", "bit_depth", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input may contain only mode, method, degree, start, bit_depth, and expected")
    if raw.get("mode") != MODE or raw.get("method") != METHOD:
        raise ValueError(f"mode must be {MODE} and method must be {METHOD}")
    degree, start = raw.get("degree"), raw.get("start")
    if type(degree) is not int or not 40 <= degree <= 512:
        raise ValueError("degree must be an integer in 40..512")
    intended_start = 3 * degree * degree // 20
    if type(start) is not int or start != intended_start:
        raise ValueError("start is required and must equal floor(3*degree^2/20)")

    r77 = load_r77()
    core = r77.one(degree)
    T = int(core["todd_multiplier_T_L"]["value"])
    A = parse_qtext(core["approximant_A"])
    U = T * A
    if U.denominator <= 0:
        raise ArithmeticError("R77 did not return a rational with positive denominator")
    lower = parse_qtext(core["scaled_error"]["strict_lower"])
    upper = parse_qtext(core["scaled_error"]["strict_upper"])
    if not Q() < lower < upper:
        raise ArithmeticError("R77 positive scaled-error bounds are not strictly ordered")

    T_next, _ = r77.todd(degree + 1)
    if T_next % T:
        raise ArithmeticError("adjacent Todd multipliers are not nested")
    jump = T_next // T
    maximum_depth = ceil_log2(jump)
    depth = choose_depth(raw.get("bit_depth"), maximum_depth)
    odd, residue, half_open = binary_block(U.numerator, U.denominator, depth)

    certificate_ok = False
    certificate_detail: dict[str, Any] | None = None
    if odd:
        first = odd[0]
        # If 2^(first-1) T_L gamma were integral, its double would be even.
        # The strict R77 bound makes the nearest integer at that double stable.
        certificate_ok = (1 << (first - 1)) * upper < Q(1, 4)
        certificate_detail = {
            "first_odd_bit": first,
            "checked_inequality": "2^(j-1) * strict_upper(T_L*(gamma-A_L)) < 1/4",
            "holds": certificate_ok,
            "conclusion_if_true": "2^(j-1) * T_L * gamma is not an integer",
        }

    scale = 1 << (depth + 1)
    result: dict[str, Any] = {
        "status": "finite_binary_block_checked",
        "claim_scope": (
            "This is a finite exact calculation only.  A nonempty block can certify the displayed scaled value is nonintegral when its strict R77 error test passes; "
            "it does not by itself prove gamma irrational.  The irrationality equivalence requires infinitely many nonempty blocks."
        ),
        "theorem_reference": "references/sondow-binary-witness.md#infinite-criterion",
        "construction": "R77 Todd-scaled Gregory approximant, followed by R80 integer modular doubling",
        "degree_L": degree,
        "grid_start_b": start,
        "todd": {
            "T_L": str(T),
            "T_L_plus_1": str(T_next),
            "jump_r_L": str(jump),
            "maximum_variable_depth_K_L": maximum_depth,
        },
        "scaled_approximant": {
            "U_L": qtext(U),
            "numerator_mod_denominator": str(residue),
            "denominator": str(U.denominator),
        },
        "binary_block": {
            "depth": depth,
            "odd_positions": odd,
            "has_odd_bit": bool(odd),
            "per_bit_rule": "bit j is odd iff d <= 4*(2^(j-1)u mod d) < 3d",
            "half_open_rule": "d <= 2^(D+1)*(u mod d) < (2^(D+1)-1)*d",
            "left_endpoint_inclusive": True,
            "right_endpoint_exclusive": True,
            "half_open_rule_holds": half_open,
            "half_open_left": str(U.denominator),
            "half_open_middle": str(scale * residue),
            "half_open_right": str((scale - 1) * U.denominator),
        },
        "finite_certificate": {
            "strict_positive_error": True,
            "strict_scaled_error_lower": qtext(lower),
            "strict_scaled_error_upper": qtext(upper),
            "scaled_value_nonintegral_certificate": certificate_ok,
            "detail": certificate_detail,
        },
    }
    require_expected(raw.get("expected"), result)
    return result


def self_test() -> dict[str, Any]:
    """Exhaustive small signed tests, including all half-open endpoint cases."""
    checks = 0
    for denominator in range(1, 41):
        for numerator in range(-denominator, denominator + 1):
            for depth in range(1, 7):
                binary_block(numerator, denominator, depth)
                checks += 1
    # The left endpoint is included and the right endpoint is excluded; these
    # two exact cases make the convention observable rather than documentary.
    assert binary_block(1, 3, 1)[2] is True
    assert binary_block(3, 4, 1)[2] is False
    return {
        "status": "self_test_passed",
        "small_signed_cases": checks,
        "endpoint_checks": {
            "left_inclusive_d_equals_2^(D+1)y": True,
            "right_exclusive_2^(D+1)y_equals_(2^(D+1)-1)d": True,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        result = self_test()
    else:
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ArithmeticError, AssertionError, FileNotFoundError, ImportError, TypeError, ValueError) as error:
        print(f"certificate rejected: {error}", file=sys.stderr)
        raise SystemExit(2)
