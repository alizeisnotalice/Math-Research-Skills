#!/usr/bin/env python3
"""Audit a primitive Wolfs jet lattice budget or find a slope’s least lift."""
from __future__ import annotations
import argparse
from fractions import Fraction
from math import gcd, isqrt
import json
from pathlib import Path
import sys
from typing import Any

def integer(value: Any, name: str, *, positive: bool = False) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    if value < 0 or positive and value == 0:
        raise ValueError(f"{name} must be positive" if positive else f"{name} must be nonnegative")
    return value

def rational(value: Any, name: str) -> Fraction:
    if not isinstance(value, str):
        raise ValueError(f"{name} must be an exact rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not a valid exact rational") from error

def prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    return all(value % divisor for divisor in range(3, isqrt(value) + 1, 2))

def valuation(value: int, divisor: int) -> int:
    result = 0
    while value % divisor == 0:
        value //= divisor
        result += 1
    return result

def factorisation(raw: Any, H: int) -> list[tuple[int, int]]:
    if not isinstance(raw, list):
        raise ValueError("H_factorisation must be a list")
    result, product, previous = [], 1, 1
    for index, entry in enumerate(raw):
        if not isinstance(entry, dict) or set(entry) != {"p", "e"}:
            raise ValueError(f"H_factorisation[{index}] must contain p and e")
        p = integer(entry["p"], f"H_factorisation[{index}].p", positive=True)
        e = integer(entry["e"], f"H_factorisation[{index}].e", positive=True)
        if p <= previous or not prime(p):
            raise ValueError("H_factorisation must be sorted by distinct primes")
        product *= p ** e
        previous = p
        result.append((p, e))
    if product != H:
        raise ValueError("H_factorisation does not multiply to H")
    return result

BUDGET_FIELDS = {"HNF", "B", "H_factorisation"}
CANDIDATE_FIELDS = BUDGET_FIELDS | {"candidate", "reference"}


def parse_budget(raw: Any) -> tuple[int, int, int, int, list[tuple[int, int]]]:
    if not isinstance(raw, dict) or not BUDGET_FIELDS <= raw.keys() <= CANDIDATE_FIELDS | {"expected"}:
        raise ValueError("input needs HNF, B, H_factorisation and can include candidate, reference, expected")
    hnf = raw["HNF"]
    if not isinstance(hnf, dict) or set(hnf) != {"G", "H", "S"}:
        raise ValueError("HNF must contain exactly G, H, and S")
    G, H, S = integer(hnf["G"], "HNF.G", positive=True), integer(hnf["H"], "HNF.H", positive=True), integer(hnf["S"], "HNF.S")
    B = integer(raw["B"], "B", positive=True)
    if gcd(gcd(G, H), S) != 1:
        raise ValueError("HNF must be primitive: gcd(G,H,S)=1")
    return G, H, S, B, factorisation(raw["H_factorisation"], H)


def prime_power_budget(G: int, S: int, B: int, factors: list[tuple[int, int]]):
    eligible = [(p, e) for p, e in factors if p ** valuation(G, p) > B]
    if any(S % p == 0 for p, _ in eligible):
        raise ValueError("primitive HNF has a non-unit S at an eligible prime")
    Z = 1
    for p, e in eligible:
        Z *= p ** e
    return eligible, Z


def certificate(raw: Any) -> dict[str, Any]:
    G, H, S, B, factors = parse_budget(raw)
    if not CANDIDATE_FIELDS <= raw.keys():
        raise ValueError("the candidate audit also needs candidate and reference")
    candidate = raw["candidate"]
    if not isinstance(candidate, dict) or set(candidate) != {"d", "k", "ell"}:
        raise ValueError("candidate must contain exactly d, k, and ell")
    d, k, ell = integer(candidate["d"], "candidate.d", positive=True), integer(candidate["k"], "candidate.k", positive=True), candidate["ell"]
    if isinstance(ell, bool) or not isinstance(ell, int):
        raise ValueError("candidate.ell must be an integer")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    reference = rational(raw["reference"], "reference")
    eligible, Z = prime_power_budget(G, S, B, factors)
    if not eligible:
        raise ValueError("no eligible full prime powers under this budget")
    c = H // Z
    if Z % d or d == Z:
        raise ValueError("candidate.d must be a proper positive divisor of Z")
    if not 0 < k < Z or k % d:
        raise ValueError("candidate.k must be a positive multiple of d strictly below Z")
    Q, P = G * k, S * k + H * ell
    D = gcd(Q, P)
    if D % d:
        raise ValueError("candidate does not have the forced divisor d in gcd(Q,P)")
    residual, cap = abs(Q * reference - P), d * c
    if residual > cap:
        raise ValueError("candidate reference residual exceeds d*c")
    result = {
        "status": "accepted-finite-primitive-budget",
        "HNF": {"G": str(G), "H": str(H), "S": str(S), "primitive": True},
        "B": B,
        "eligible_prime_powers": [{"p": p, "H_prime_power": p ** e, "v_p_G": valuation(G, p), "S_is_p_unit": S % p != 0} for p, e in eligible],
        "Z": str(Z), "residual_step_c": str(c),
        "candidate": {"d": str(d), "k": str(k), "ell": str(ell), "Q": str(Q), "P": str(P)},
        "forced_divisor_in_gcd": str(d), "actual_gcd_D": str(D), "extra_divisor_D_over_d": str(D // d),
        "reduced_pair": {"q": str(Q // D), "p": str(P // D), "coprime": gcd(Q // D, P // D) == 1},
        "reference_residual_abs": str(residual), "reference_residual_cap_d_times_c": str(cap),
        "reduced_reference_residual_cap": str(Fraction(cap, D)),
        "denominator_exclusion": {"all_reduced_rational_denominators_at_most_B_excluded": True, "reason": "Each eligible prime forces its full H-prime-power into k, contradicting 0 < k < Z."},
        "scope": "Exact audit conditional on the supplied primitive HNF and complete H factorisation. It proves this finite budget, forced gcd divisor, and rational-reference residual. It does not derive the HNF, certify gamma, prove growing extra divisors, or prove irrationality.",
        "irrationality_claim": False,
    }
    for name, value in expected.items():
        if result.get(name) != value:
            raise ValueError(f"pinned field {name} did not reproduce")
    return result

def slope_admission(raw: Any, slope: str) -> dict[str, Any]:
    G, H, S, B, factors = parse_budget(raw)
    eligible, Z = prime_power_budget(G, S, B, factors)
    target = rational(slope, "slope")
    p, q = target.numerator, target.denominator
    w = gcd(G, q)
    difference = (G * p - S * q) // w
    h = gcd(H, difference)
    k_min = (q // w) * (H // h)
    ell_min = difference // h
    scale = G * k_min // q
    admitted = k_min < Z
    return {
        "status": "admitted-slope" if admitted else "outside-strict-window",
        "reduced_slope": str(target),
        "Z": str(Z),
        "k_min": str(k_min),
        "ell_at_minimal_lift": str(ell_min),
        "minimal_pair_scale": str(scale),
        "minimal_pair": {"Q": str(scale * q), "P": str(scale * p)},
        "eligible_primes_dividing_local_gcd": [prime for prime, _ in eligible if h % prime == 0],
        "strict_window": "1 <= k < Z",
        "admitted": admitted,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--slope", metavar="P/Q", help="Find the least lift and test the strict k window.")
    arguments = parser.parse_args()
    try:
        raw = json.loads(arguments.input.read_text(encoding="utf-8"))
        result = certificate(raw) if arguments.slope is None else slope_admission(raw, arguments.slope)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
