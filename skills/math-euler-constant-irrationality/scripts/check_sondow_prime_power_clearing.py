#!/usr/bin/env python3
"""Exact finite R83 prime-power clearing for the R77 Todd construction.

This checker rebuilds the R77 rational approximant and its strict scaled
error bounds.  It then derives the reduced denominator and the R83 clearing
multiplier itself; input cannot supply a denominator, multiplier, or error.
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
MODE = "sondow_prime_power_clearing"
METHOD = "r83_squarefree_tail_v1"
R77_FILENAME = "check_sondow_todd_scaled_interval.py"
sys.set_int_max_str_digits(0)


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_qtext(value: str) -> Q:
    if not isinstance(value, str):
        raise TypeError("an R77 rational must be encoded as a string")
    return Q(value)


def load_r77() -> Any:
    """Load the sibling R77 verifier instead of copying its construction."""
    location = Path(__file__).with_name(R77_FILENAME)
    if not location.is_file():
        raise FileNotFoundError(f"required sibling verifier is absent: {R77_FILENAME}")
    spec = importlib.util.spec_from_file_location("r77_todd_scaled_interval", location)
    if spec is None or spec.loader is None:
        raise ImportError("could not load the R77 Todd verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bounded_factor(value: int, primes: list[int]) -> dict[int, int]:
    """Factor exactly, while proving the supplied prime bound was sufficient."""
    if type(value) is not int or value < 1:
        raise ValueError("a positive integer denominator is required")
    remaining = value
    exponents: dict[int, int] = {}
    for p in primes:
        exponent = 0
        while remaining % p == 0:
            remaining //= p
            exponent += 1
        if exponent:
            exponents[p] = exponent
    if remaining != 1:
        raise ArithmeticError("the reconstructed denominator has a prime factor above b+L")
    return exponents


def require_expected(expected: Any, result: dict[str, Any]) -> None:
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    error = result["strict_scaled_error"]
    allowed = {
        "remaining_denominator_squarefree": result["remaining_denominator"]["is_squarefree"],
        "least_remaining_prime": result["remaining_denominator"]["least_prime"],
        "remaining_distinct_primes": result["remaining_denominator"]["distinct_prime_count"],
        "corrected_error_log2_floors": error["log2_floors"],
        "strict_error_upper_lt_one_over_1024": error["upper_lt_one_over_1024"],
        "shared_harmonic_one_residues": result["residue_structure"]["shared_harmonic_one_residues"],
    }
    if set(expected) - set(allowed):
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if allowed[key] != value:
            raise AssertionError(f"expected {key}={value!r}, observed {allowed[key]!r}")


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    allowed = {"mode", "method", "degree", "start", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input may contain only mode, method, degree, start, and expected")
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
    lower = parse_qtext(core["scaled_error"]["strict_lower"])
    upper = parse_qtext(core["scaled_error"]["strict_upper"])
    if not Q() < lower < upper:
        raise ArithmeticError("R77 did not supply a strictly positive scaled-error interval")

    last = start + degree
    exponents = bounded_factor(U.denominator, r77.primes_through(last))
    multiplicity_multiplier = prod(p ** (exponent - 1) for p, exponent in exponents.items())
    cutoff = 9 * degree // 50
    small_radical = prod(p for p in exponents if p <= cutoff)
    S = multiplicity_multiplier * small_radical
    scaled = S * U
    tail = [p for p in exponents if p > cutoff]
    expected_denominator = prod(tail)
    if scaled.denominator != expected_denominator:
        raise ArithmeticError("the R83 multiplier did not produce the claimed squarefree tail")
    if any(scaled.denominator % (p * p) == 0 for p in tail):
        raise ArithmeticError("a repeated prime remained after clearing")
    if not Q() < S * lower < S * upper:
        raise ArithmeticError("strict positivity was not preserved by clearing")

    Q_tail = scaled.denominator
    residues: dict[int, int] = {}
    shared = 0
    for p in tail:
        cofactor = Q_tail // p
        residue = scaled.numerator * pow(cofactor, -1, p) % p
        residues[p] = residue
        if 2 * p > start - 1 and p <= start - 1 and p > degree + 1 and last // p == (start - 1) // p:
            if residue != S * T % p:
                raise ArithmeticError("a certified harmonic residue failed its common-residue formula")
            shared += 1
    if (sum(residues[p] * (Q_tail // p) for p in tail) - scaled.numerator) % Q_tail:
        raise ArithmeticError("Chinese-remainder reconstruction failed")

    strict_lower, strict_upper = S * lower, S * upper
    result: dict[str, Any] = {
        "status": "finite_prime_power_clearing_checked",
        "claim_scope": (
            "This is a finite rational-arithmetic denominator calculation and strict error enclosure. "
            "S*T_L*A_L need not be integral: its displayed squarefree tail remains. "
            "Neither this finite tail nor a small finite error proves Euler's constant irrational; "
            "one must still control the coupled residual sum modulo one along infinitely many degrees."
        ),
        "theorem_reference": "references/sondow-prime-power-clearing.md",
        "construction": "R77 Todd-scaled Gregory approximant followed by R83 D/rad(D) and p<=9L/50 clearing",
        "degree_L": degree,
        "grid_start_b": start,
        "last_node_b_plus_L": last,
        "cutoff_floor_9L_over_50": cutoff,
        "todd_multiplier_T_L": str(T),
        "actual_denominator_D_of_TL_AL": str(U.denominator),
        "denominator_factorization": {str(p): exponent for p, exponent in exponents.items()},
        "clearing_multiplier_S": {
            "value": str(S),
            "multiplicity_part_D_over_rad_D": str(multiplicity_multiplier),
            "small_prime_radical_part": str(small_radical),
            "formula": "D/rad(D) * product_{p|D, p<=floor(9L/50)} p",
        },
        "cleared_approximant": {
            "S_TL_A_L": qtext(scaled),
            "is_integer": scaled.denominator == 1,
            "denominator": str(scaled.denominator),
        },
        "remaining_denominator": {
            "Q": str(Q_tail),
            "value": str(Q_tail),
            "is_squarefree": True,
            "all_primes_strictly_above_cutoff": all(p > cutoff for p in tail),
            "distinct_prime_count": len(tail),
            "least_prime": min(tail, default=None),
            "primes": tail,
        },
        "strict_scaled_error": {
            "object": "S*T_L*(gamma-A_L)",
            "strict_lower": qtext(strict_lower),
            "strict_upper": qtext(strict_upper),
            "log2_floors": [r77.floor_log2(strict_lower), r77.floor_log2(strict_upper)],
            "upper_lt_one_over_1024": strict_upper < Q(1, 1024),
        },
        "strict_fully_cleared_error": {
            "object": "Q*S*T_L*(gamma-A_L)",
            "strict_lower": qtext(Q_tail * strict_lower),
            "strict_upper": qtext(Q_tail * strict_upper),
            "log2_floors": [r77.floor_log2(Q_tail * strict_lower), r77.floor_log2(Q_tail * strict_upper)],
        },
        "residue_structure": {
            "residues_mod_p": {str(p): residue for p, residue in residues.items()},
            "crt_identity_checked": True,
            "shared_harmonic_one_residues": shared,
            "common_residue_formula": "a_p = S*T_L mod p on the recorded harmonic-prime band",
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
        "expected": {
            "remaining_denominator_squarefree": True,
            "least_remaining_prime": 19,
            "remaining_distinct_primes": 225,
        },
    }
    result = certificate(raw)
    rejected = 0
    for bad in (
        {**raw, "degree": True},
        {**raw, "start": raw["start"] + 1},
        {**raw, "unexpected": 1},
    ):
        try:
            certificate(bad)
        except ValueError:
            rejected += 1
    if rejected != 3:
        raise AssertionError("type and schema rejection guard failed")
    return {
        "status": "self_test_passed",
        "positive_degree": result["degree_L"],
        "strict_positive_error": True,
        "rejected_invalid_inputs": rejected,
    }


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
