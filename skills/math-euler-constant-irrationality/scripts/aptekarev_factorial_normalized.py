#!/usr/bin/env python3
"""Exact factorial-normalized finite diagnostic for Aptekarev's gamma pair.

For the public Euler-constant specialization, this program independently
evaluates the finite binomial/harmonic sum for ``(P_n, Q_n)`` and the shared
third-order recurrence.  It then reports the exact integers

    F_n = Q_n / n!,   G_n = (P_n - 3 H_n Q_n) / n!.

It is a finite arithmetic diagnostic only; it makes no irrationality or
asymptotic assertion about Euler's constant.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import factorial
from pathlib import Path
import sys
from typing import Any, Sequence

from check_aptekarev_mixed_forms import is_prime, recurrence_pairs as recurrence_raw_pairs_through


def _nonnegative_integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{name} must be a nonnegative integer")
    return value


def _positive_integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def harmonic_prefix(limit: int) -> list[Fraction]:
    """Return ``[H_0, ..., H_limit]`` once, using exact rational arithmetic."""
    _nonnegative_integer(limit, "limit")
    values = [Fraction(0)]
    for denominator in range(1, limit + 1):
        values.append(values[-1] + Fraction(1, denominator))
    return values


def direct_raw_pair(n: int, harmonics: Sequence[Fraction] | None = None) -> tuple[int, int]:
    """Return ``(P_n,Q_n)`` from the public binomial/harmonic finite sum.

    Supplying ``harmonics=harmonic_prefix(2*N)`` amortizes the exact harmonic
    precomputation across all requested ``n <= N``.  The factorial/binomial
    weight is advanced by an exact integer product, rather than rebuilt from
    nested factorial tables.
    """
    _nonnegative_integer(n, "n")
    if harmonics is None:
        harmonics = harmonic_prefix(2 * n)
    if len(harmonics) <= 2 * n:
        raise ValueError("harmonics must contain H_0 through H_(2n)")

    numerator = Fraction(0)
    denominator = 0
    weight = factorial(n)  # k=0: binom(n,0)^2 (n+0)!
    for k in range(n + 1):
        denominator += weight
        numerator += weight * (harmonics[n + k] + 2 * harmonics[n - k] - 2 * harmonics[k])
        if k < n:
            next_weight, remainder = divmod(
                weight * (n - k) ** 2 * (n + k + 1), (k + 1) ** 2
            )
            if remainder:
                raise ArithmeticError("binomial/factorial weight recurrence lost integrality")
            weight = next_weight
    if numerator.denominator != 1:
        raise ArithmeticError("the public finite-sum numerator should be integral")
    return numerator.numerator, denominator


def factorial_normalized_pair(
    n: int, harmonics: Sequence[Fraction] | None = None
) -> tuple[int, int]:
    """Return the exact factorial-normalized pair ``(F_n,G_n)``.

    Here ``F_n=Q_n/n!`` and ``G_n=(P_n-3H_n Q_n)/n!`` for the direct public
    finite-sum pair.  Both divisions are checked, not assumed.
    """
    if harmonics is None:
        harmonics = harmonic_prefix(2 * n)
    return normalize_from_raw(n, direct_raw_pair(n, harmonics), harmonics)


def normalize_from_raw(n: int, raw: tuple[int, int], harmonics: Sequence[Fraction]) -> tuple[int, int]:
    """Normalize a recurrence pair, retaining the same exact divisibility checks."""
    raw_numerator, raw_denominator = raw
    correction = Fraction(raw_numerator) - 3 * harmonics[n] * raw_denominator
    if correction.denominator != 1:
        raise ArithmeticError("recurrence P_n - 3 H_n Q_n should be integral")
    scale = factorial(n)
    normalized_denominator, denominator_remainder = divmod(raw_denominator, scale)
    normalized_numerator, numerator_remainder = divmod(correction.numerator, scale)
    if denominator_remainder or numerator_remainder:
        raise ArithmeticError("recurrence factorial-normalized pair should be integral")
    return normalized_denominator, normalized_numerator


def _parse(path: Path) -> tuple[list[int], int, tuple[int, int] | None]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    expected = {"indices", "direct_check_through", "prime", "power"}
    if set(data) - expected or {"indices", "direct_check_through"} - set(data):
        raise ValueError("input fields are indices, direct_check_through, and optional prime with power")
    indices = data["indices"]
    if not isinstance(indices, list) or not indices:
        raise ValueError("indices must be a nonempty list")
    parsed_indices = [_nonnegative_integer(value, "index") for value in indices]
    if len(set(parsed_indices)) != len(parsed_indices):
        raise ValueError("indices must be distinct")
    direct_check_through = _nonnegative_integer(data["direct_check_through"], "direct_check_through")
    has_prime = "prime" in data
    has_power = "power" in data
    if has_prime != has_power:
        raise ValueError("prime and power must be supplied together")
    modulus_spec = None
    if has_prime:
        prime = _positive_integer(data["prime"], "prime")
        power = _positive_integer(data["power"], "power")
        if not is_prime(prime):
            raise ValueError("prime must be prime")
        modulus_spec = (prime, power)
    return sorted(parsed_indices), direct_check_through, modulus_spec


def _row(
    n: int,
    raw: tuple[int, int],
    normalized: tuple[int, int],
    modulus_spec: tuple[int, int] | None,
) -> dict[str, Any]:
    raw_numerator, raw_denominator = raw
    normalized_denominator, normalized_numerator = normalized
    row: dict[str, Any] = {
        "index": n,
        "P": str(raw_numerator),
        "Q": str(raw_denominator),
        "F": str(normalized_denominator),
        "G": str(normalized_numerator),
        "ratio_G_over_F": f"{normalized_numerator}/{normalized_denominator}",
    }
    if modulus_spec is not None:
        prime, power = modulus_spec
        modulus = prime**power
        row.update({
            "prime": prime,
            "power": power,
            "modulus": str(modulus),
            "F_modulus": str(normalized_denominator % modulus),
            "G_modulus": str(normalized_numerator % modulus),
        })
    return row


def audit(path: Path) -> dict[str, Any]:
    indices, direct_check_through, modulus_spec = _parse(path)
    last = max(max(indices), direct_check_through)
    harmonics = harmonic_prefix(2 * last)
    recurrence_pairs = recurrence_raw_pairs_through(last)
    # Check every emitted row directly, as well as the optional consecutive
    # prefix.  Thus a sparse request at n=512 incurs one O(n) finite sum,
    # rather than recomputing all smaller n values.
    checked_indices = sorted(set(indices).union(range(direct_check_through + 1)))
    for n in checked_indices:
        direct = direct_raw_pair(n, harmonics)
        if direct != recurrence_pairs[n]:
            raise ArithmeticError(f"finite sum and recurrence disagree at n={n}")
        if factorial_normalized_pair(n, harmonics) != normalize_from_raw(n, recurrence_pairs[n], harmonics):
            raise ArithmeticError(f"normalizations disagree at n={n}")
    rows = [
        _row(n, recurrence_pairs[n], normalize_from_raw(n, recurrence_pairs[n], harmonics), modulus_spec)
        for n in indices
    ]
    return {
        "certificate": "finite-aptekarev-factorial-normalized-pair",
        "independent_direct_sum_through": direct_check_through,
        "rows": rows,
        "scope": (
            "Exact finite check of the displayed Aptekarev pair and its factorial normalization. "
            "The ratio G_n/F_n is a displayed finite rational number; this computation proves no "
            "irrationality, nonvanishing, p-adic, or asymptotic assertion about Euler's constant."
        ),
    }


def self_test() -> None:
    harmonics = harmonic_prefix(48)
    expected = [(1, 0), (3, -7), (25, -97)]
    assert [factorial_normalized_pair(n, harmonics) for n in range(3)] == expected
    recurrence_pairs = recurrence_raw_pairs_through(24)
    assert recurrence_pairs[:3] == [(0, 1), (2, 3), (31, 50)]
    for n in range(25):
        assert direct_raw_pair(n, harmonics) == recurrence_pairs[n]
        assert factorial_normalized_pair(n, harmonics) == normalize_from_raw(n, recurrence_pairs[n], harmonics)
    # A practical exact stress check: one harmonic prefix, one recurrence, one direct sum at n=512.
    large_harmonics = harmonic_prefix(1024)
    direct = direct_raw_pair(512, large_harmonics)
    recurrence = recurrence_raw_pairs_through(512)[512]
    assert direct == recurrence
    normalized = factorial_normalized_pair(512, large_harmonics)
    assert normalized == normalize_from_raw(512, recurrence, large_harmonics)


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
            print(json.dumps({"self_test": "passed", "direct_sum_through": 512}, sort_keys=True))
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
