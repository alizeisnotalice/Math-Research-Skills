#!/usr/bin/env python3
"""Audit exact prime valuations before and after Aptekarev fraction reduction.

The recurrence is the Euler-constant specialization printed in Hessami
Pilehrood--Hessami Pilehrood.  For requested indices it emits the raw pair
``(P_n,Q_n)``, their greatest common divisor, and the valuation identity
``v_p(Q_n/gcd(P_n,Q_n)) = max(v_p(Q_n)-min(v_p(P_n),v_p(Q_n)),0)``.

This is a finite arithmetic audit.  A vanishing raw denominator modulo p is
not evidence that p survives fraction reduction.  A surviving factor gives a
lower bound for this displayed reduced denominator only.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import sys
from typing import Any

from check_aptekarev_mixed_forms import integer_sequence


def qtext(value: int) -> str:
    return str(value)


def positive_integer(value: Any, name: str, lower: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < lower:
        raise ValueError(f"{name} must be an integer at least {lower}")
    return value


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


def valuation(value: int, prime: int) -> int | None:
    """Return v_prime(value), with ``None`` denoting v_prime(0)=infinity."""
    if value == 0:
        return None
    value = abs(value)
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def recurrence_pairs(last: int) -> list[tuple[int, int]]:
    """Return the integer Aptekarev pairs at indices 0 through last."""
    return list(zip(integer_sequence((0, 2, 31), last),
                    integer_sequence((1, 3, 50), last), strict=True))


def direct_pair(n: int) -> tuple[int, int]:
    """Independent finite-sum implementation of the source's Corollary 4."""
    from math import comb, factorial

    harmonics = [Fraction()]
    for index in range(1, 2 * n + 1):
        harmonics.append(harmonics[-1] + Fraction(1, index))
    numerator = denominator = 0
    for k in range(n + 1):
        weight = comb(n, k) ** 2 * factorial(n + k)
        denominator += weight
        numerator += weight * (harmonics[n + k] + 2 * harmonics[n - k] - 2 * harmonics[k])
    if numerator.denominator != 1:
        raise ArithmeticError("the finite numerator should be integral")
    return numerator.numerator, denominator


def parse(path: Path) -> tuple[list[int], list[int], int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {"indices", "primes", "direct_check_through"}:
        raise ValueError("input fields are indices, primes and direct_check_through")
    indices = data["indices"]
    primes = data["primes"]
    if not isinstance(indices, list) or not indices:
        raise ValueError("indices must be a nonempty integer list")
    if not isinstance(primes, list) or not primes:
        raise ValueError("primes must be a nonempty prime list")
    indices = [positive_integer(value, "index") for value in indices]
    primes = [positive_integer(value, "prime", 2) for value in primes]
    if len(set(indices)) != len(indices) or len(set(primes)) != len(primes) or any(not is_prime(p) for p in primes):
        raise ValueError("indices and primes must be distinct, and each prime must be prime")
    direct_through = positive_integer(data["direct_check_through"], "direct_check_through")
    return sorted(indices), sorted(primes), direct_through


def audit(path: Path) -> dict[str, Any]:
    indices, primes, direct_through = parse(path)
    pairs = recurrence_pairs(max(max(indices), direct_through))
    checks = []
    for n in range(direct_through + 1):
        checks.append(direct_pair(n) == pairs[n])
    if not all(checks):
        raise ArithmeticError("recurrence and independent finite sum disagree")

    rows = []
    for n in indices:
        numerator, denominator = pairs[n]
        common = gcd(numerator, denominator)
        reduced_numerator, reduced_denominator = numerator // common, denominator // common
        entries = []
        for prime in primes:
            vp = valuation(numerator, prime)
            vq = valuation(denominator, prime)
            vg = valuation(common, prime)
            vreduced = valuation(reduced_denominator, prime)
            expected_common = vq if vp is None else min(vp, vq)
            expected_reduced = 0 if vp is None else max(vq - min(vp, vq), 0)
            if vreduced != expected_reduced or vg != expected_common:
                raise ArithmeticError("gcd valuation identity failed")
            entries.append({
                "prime": prime,
                "raw_denominator_residue": denominator % prime,
                "raw_numerator_valuation": vp,
                "raw_denominator_valuation": vq,
                "common_factor_valuation": vg,
                "reduced_denominator_valuation": vreduced,
                "raw_divisibility_canceled_completely": vq > 0 and vreduced == 0,
                "survives_in_reduced_denominator": vreduced > 0,
            })
        rows.append({
            "index": n,
            "raw_numerator": qtext(numerator),
            "raw_denominator": qtext(denominator),
            "gcd": qtext(common),
            "reduced_numerator": qtext(reduced_numerator),
            "reduced_denominator": qtext(reduced_denominator),
            "prime_audit": entries,
        })
    return {
        "certificate": "finite-aptekarev-reduced-prime-valuations",
        "independent_direct_sum_through": direct_through,
        "rows": rows,
        "scope": (
            "The audit proves exact divisibility facts for the displayed Aptekarev numerator and denominator. "
            "A raw denominator residue of zero can disappear after gcd reduction. A surviving factor lower-bounds "
            "only that displayed reduced denominator. It gives no irrationality, nonvanishing, or asymptotic conclusion."
        ),
    }


def self_test() -> None:
    pairs = recurrence_pairs(12)
    assert pairs[:3] == [(0, 1), (2, 3), (31, 50)]
    assert all(direct_pair(n) == pairs[n] for n in range(13))
    for numerator, denominator in pairs:
        common = gcd(numerator, denominator)
        assert Fraction(numerator, denominator) == Fraction(numerator // common, denominator // common)
        for prime in (2, 3, 5, 7, 11, 13):
            numerator_valuation = valuation(numerator, prime)
            denominator_valuation = valuation(denominator, prime)
            assert denominator_valuation is not None
            expected_common = denominator_valuation if numerator_valuation is None else min(
                numerator_valuation, denominator_valuation
            )
            expected_reduced = 0 if numerator_valuation is None else max(
                denominator_valuation - min(numerator_valuation, denominator_valuation), 0
            )
            assert valuation(common, prime) == expected_common
            assert valuation(denominator // common, prime) == expected_reduced


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input_json is not None:
                raise ValueError("--self-test takes no input")
            self_test()
            print(json.dumps({"self_test": "passed", "direct_sum_indices": 13}, sort_keys=True))
            return 0
        if arguments.input_json is None:
            raise ValueError("input_json is required unless --self-test is selected")
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        print(json.dumps(audit(arguments.input_json), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
