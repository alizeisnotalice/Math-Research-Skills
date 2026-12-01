#!/usr/bin/env python3
"""Exact finite selective prime-component clearing for the R77/R83 output.

The input supplies only a degree and selected primes.  The denominator,
prime powers, rational approximant, and strict error interval are always
reconstructed by the sibling R83/R77 checkers.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import importlib.util
import json
from math import prod
from pathlib import Path
import sys
from typing import Any


Q = Fraction
MODE = "sondow_selective_prime_clearing"
METHOD = "r83_selected_components_v1"
R83_FILENAME = "check_sondow_prime_power_clearing.py"
DECLARED_MOVING_MODE = "declared_moving_midpoint_selective_prime_clearing"
DECLARED_MOVING_METHOD = "declared_reduced_U_v1"
sys.set_int_max_str_digits(0)


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_qtext(value: str) -> Q:
    if not isinstance(value, str):
        raise TypeError("a reconstructed rational must be encoded as a string")
    return Q(value)


def load_r83() -> Any:
    location = Path(__file__).with_name(R83_FILENAME)
    if not location.is_file():
        raise FileNotFoundError("required sibling R83 verifier is absent")
    spec = importlib.util.spec_from_file_location("r83_prime_power_clearing", location)
    if spec is None or spec.loader is None:
        raise ImportError("could not load the sibling R83 verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def require_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    allowed = {
        "selected_prime_exponents": result["selected_prime_exponents"],
        "actual_remaining_denominator": result["remaining_denominator"]["value"],
        "remaining_denominator_is_one": result["remaining_denominator"]["is_one"],
        "strict_scaled_error_log2_floors": result["strict_scaled_error"]["log2_floors"],
    }
    if set(expected) - set(allowed):
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if allowed[key] != value:
            raise AssertionError(f"expected {key}={value!r}, observed {allowed[key]!r}")


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def declared_moving_certificate(raw: dict[str, Any]) -> dict[str, Any]:
    """Transform declared exact bounds without claiming to verify their origin."""
    allowed = {"mode", "method", "U", "scaled_error", "selected_primes", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("declared input may contain only mode, method, U, scaled_error, selected_primes, and expected")
    if raw.get("mode") != DECLARED_MOVING_MODE or raw.get("method") != DECLARED_MOVING_METHOD:
        raise ValueError(f"mode must be {DECLARED_MOVING_MODE} and method must be {DECLARED_MOVING_METHOD}")
    U = parse_qtext(raw.get("U"))
    if U.denominator == 1:
        raise ValueError("declared U must have a nontrivial reduced denominator")
    error = raw.get("scaled_error")
    if not isinstance(error, dict) or set(error) != {"strict_lower", "strict_upper"}:
        raise ValueError("scaled_error must contain only strict_lower and strict_upper")
    lower, upper = parse_qtext(error["strict_lower"]), parse_qtext(error["strict_upper"])
    if not Q() < lower < upper:
        raise ValueError("declared scaled_error must be a strictly positive ordered rational interval")
    selected = raw.get("selected_primes")
    if not isinstance(selected, list) or not selected:
        raise ValueError("selected_primes must be a nonempty list")
    if any(type(p) is not int or not is_prime(p) for p in selected) or selected != sorted(selected) or len(set(selected)) != len(selected):
        raise ValueError("selected_primes must be strictly increasing primes")

    denominator = U.denominator
    valuations: dict[int, int] = {}
    multiplier = 1
    for p in selected:
        quotient, exponent = denominator, 0
        while quotient % p == 0:
            quotient //= p
            exponent += 1
        if exponent == 0:
            raise ValueError("each selected prime must occur in the declared reduced denominator")
        valuations[p] = exponent
        multiplier *= p ** exponent
    remaining = denominator // multiplier
    cleared = multiplier * U
    if cleared.denominator != remaining:
        raise ArithmeticError("selected declared components did not clear exactly")
    strict_lower, strict_upper = multiplier * lower, multiplier * upper
    if not Q() < strict_lower < strict_upper:
        raise ArithmeticError("strict positivity was not preserved by clearing")

    result: dict[str, Any] = {
        "status": "declared_moving_midpoint_components_checked",
        "claim_scope": (
            "The supplied U and scaled-error interval are declarations from an external moving-midpoint certificate. "
            "This mode verifies only the exact selected-prime valuation and the resulting rational rescaling; it does not verify the moving-midpoint construction, a gamma identity, or any asymptotic claim."
        ),
        "declared_bounds_unverified": True,
        "declared_input": {"U": qtext(U), "scaled_error": {"strict_lower": qtext(lower), "strict_upper": qtext(upper)}},
        "selected_primes": selected,
        "selected_prime_exponents": {str(p): valuations[p] for p in selected},
        "clearing_multiplier_C_P": {"value": str(multiplier), "formula": "product_{p in selected_primes} p^v_p(den(U))"},
        "cleared_rational": {"C_P_U": qtext(cleared), "denominator": str(cleared.denominator), "is_integer": cleared.denominator == 1},
        "remaining_denominator": {"value": str(remaining), "formula": "den(U) / C_P", "is_one": remaining == 1, "factorization_not_requested": True},
        "declared_strict_scaled_error": {"object": "C_P * declared_error", "strict_lower": qtext(strict_lower), "strict_upper": qtext(strict_upper)},
    }
    expected = raw.get("expected")
    if expected is not None:
        if not isinstance(expected, dict):
            raise ValueError("expected must be an object")
        allowed_expected = {
            "selected_prime_exponents": result["selected_prime_exponents"],
            "actual_remaining_denominator": result["remaining_denominator"]["value"],
            "cleared_rational": result["cleared_rational"]["C_P_U"],
        }
        if set(expected) - set(allowed_expected):
            raise ValueError("expected contains an unsupported assertion")
        for key, value in expected.items():
            if allowed_expected[key] != value:
                raise AssertionError(f"expected {key}={value!r}, observed {allowed_expected[key]!r}")
    return result


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "method", "degree", "start", "selected_primes", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input may contain only mode, method, degree, start, selected_primes, and expected")
    if raw.get("mode") != MODE or raw.get("method") != METHOD:
        raise ValueError(f"mode must be {MODE} and method must be {METHOD}")
    degree, start, selected = raw.get("degree"), raw.get("start"), raw.get("selected_primes")
    if type(degree) is not int or not 40 <= degree <= 512:
        raise ValueError("degree must be an integer in 40..512")
    if type(start) is not int or start != 3 * degree * degree // 20:
        raise ValueError("start is required and must equal floor(3*degree^2/20)")
    if not isinstance(selected, list) or not selected:
        raise ValueError("selected_primes must be a nonempty list")
    if any(type(p) is not int or p < 2 for p in selected) or selected != sorted(selected) or len(set(selected)) != len(selected):
        raise ValueError("selected_primes must be strictly increasing prime candidates")

    r83 = load_r83()
    r77 = r83.load_r77()
    core = r77.one(degree)
    T = int(core["todd_multiplier_T_L"]["value"])
    A = parse_qtext(core["approximant_A"])
    U = T * A
    lower = parse_qtext(core["scaled_error"]["strict_lower"])
    upper = parse_qtext(core["scaled_error"]["strict_upper"])
    if not Q() < lower < upper:
        raise ArithmeticError("R77 did not supply a strictly positive scaled-error interval")

    last = start + degree
    exponents = r83.bounded_factor(U.denominator, r77.primes_through(last))
    if any(p not in exponents for p in selected):
        raise ValueError("each selected prime must occur in the reconstructed reduced denominator")
    multiplier = prod(p ** exponents[p] for p in selected)
    cleared = multiplier * U
    remaining = U.denominator // multiplier
    if cleared.denominator != remaining:
        raise ArithmeticError("selected components did not clear exactly")
    strict_lower, strict_upper = multiplier * lower, multiplier * upper
    if not Q() < strict_lower < strict_upper:
        raise ArithmeticError("strict positivity was not preserved by clearing")

    result: dict[str, Any] = {
        "status": "finite_selective_prime_clearing_checked",
        "claim_scope": (
            "This is an exact finite rational-arithmetic calculation for the selected components of one R77/R83 output. "
            "It makes no asymptotic assertion, and neither a finite small error nor an integral cleared approximant proves Euler's constant irrational."
        ),
        "theorem_reference": "references/sondow-selective-prime-clearing.md",
        "construction": "R77 Todd-scaled Gregory approximant with exact selected full prime-power components",
        "degree_L": degree,
        "grid_start_b": start,
        "last_node_b_plus_L": last,
        "todd_multiplier_T_L": str(T),
        "actual_denominator_D_of_TL_AL": str(U.denominator),
        "denominator_factorization": {str(p): exponent for p, exponent in exponents.items()},
        "selected_primes": selected,
        "selected_prime_exponents": {str(p): exponents[p] for p in selected},
        "clearing_multiplier_C_P": {
            "value": str(multiplier),
            "formula": "product_{p in selected_primes} p^v_p(D)",
        },
        "cleared_approximant": {
            "C_P_TL_A_L": qtext(cleared),
            "is_integer": cleared.denominator == 1,
            "denominator": str(cleared.denominator),
        },
        "remaining_denominator": {
            "value": str(remaining),
            "formula": "D / C_P",
            "is_one": remaining == 1,
            "unselected_prime_exponents": {str(p): exponent for p, exponent in exponents.items() if p not in selected},
        },
        "strict_scaled_error": {
            "object": "C_P*T_L*(gamma-A_L)",
            "strict_lower": qtext(strict_lower),
            "strict_upper": qtext(strict_upper),
            "log2_floors": [r77.floor_log2(strict_lower), r77.floor_log2(strict_upper)],
        },
    }
    require_expected(raw.get("expected"), result)
    return result


def self_test() -> dict[str, Any]:
    raw = {
        "mode": MODE,
        "method": METHOD,
        "degree": 96,
        "start": 3 * 96 * 96 // 20,
        "selected_primes": [19, 23, 29],
    }
    result = certificate(raw)
    rejected = 0
    for bad in ({**raw, "selected_primes": [23, 19]}, {**raw, "selected_primes": [19, 19]}, {**raw, "selected_primes": [1481]}):
        try:
            certificate(bad)
        except ValueError:
            rejected += 1
    if rejected != 3:
        raise AssertionError("schema and membership rejection guard failed")
    return {"status": "self_test_passed", "positive_degree": result["degree_L"], "rejected_invalid_inputs": rejected}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--declared-moving-input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        result = self_test()
    elif args.declared_moving_input:
        result = declared_moving_certificate(json.loads(args.declared_moving_input.read_text(encoding="utf-8")))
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
