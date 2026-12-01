#!/usr/bin/env python3
"""Compute finite exact valuation moments under Sondow's positive weights.

For a supplied positive integer n, this reports the distribution on
{n+1,...,2n} whose unnormalised mass at n+k is the integer coefficient of
log(n+k) in Sondow's log S_n.  It is a finite diagnostic only.  In
particular, tables at selected n do not establish an asymptotic law, an
irrationality criterion, or a bound for an unrestricted coefficient fit.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from sondow_dense_kernel import factor_multiset, integer_weights


def _integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    return value


def _fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def prime_valuation(value: int, prime: int) -> int:
    """Exponent of a previously validated prime in a positive integer."""
    if value < 1 or prime < 2:
        raise ValueError("prime valuation requires a positive integer and a prime")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def is_prime(value: int) -> bool:
    return value >= 2 and factor_multiset(value) == [value]


def sondow_weight_table(n: int) -> list[dict[str, int]]:
    """Return exact rows with fields value=n+k, local_index=k, weight=w_k."""
    return [{"value": n + k, "local_index": k, "weight": weight}
            for k, weight in enumerate(integer_weights(n), 1)]


def valuation_moments(n: int, primes: list[int]) -> dict[str, Any]:
    """Return exact normalized valuation means for the finite Sondow table."""
    if any(isinstance(p, bool) or not isinstance(p, int) or not is_prime(p) for p in primes):
        raise ValueError("valuation moments require prime integers")
    table = sondow_weight_table(n)
    total = sum(row["weight"] for row in table)
    if total <= 0:
        raise ArithmeticError("expected a positive finite total weight")
    results = []
    for prime in primes:
        numerator = sum(row["weight"] * prime_valuation(row["value"], prime) for row in table)
        mean = Fraction(numerator, total)
        baseline = Fraction(1, prime - 1)
        results.append({
            "prime": prime,
            "valuation_weighted_sum": numerator,
            "mean": _fraction_text(mean),
            "geometric_baseline": _fraction_text(baseline),
            "mean_minus_baseline": _fraction_text(mean - baseline),
        })
    return {"table": table, "total_weight": total, "moments": results}


def _parse(path: Path) -> tuple[list[int], list[int], list[dict[str, int]]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("top-level JSON value must be an object")
    indices = raw.get("indices")
    if not isinstance(indices, list) or not indices:
        raise ValueError("indices must be a nonempty list of positive integers")
    indices = [_integer(value, "indices entry") for value in indices]
    if any(value < 1 for value in indices) or len(set(indices)) != len(indices):
        raise ValueError("indices must be distinct positive integers")
    primes = raw.get("primes")
    if not isinstance(primes, list) or not primes:
        raise ValueError("primes must be a nonempty list")
    primes = [_integer(value, "primes entry") for value in primes]
    if len(set(primes)) != len(primes) or any(not is_prime(value) for value in primes):
        raise ValueError("primes must be distinct prime integers")
    marked = raw.get("marked_prime_powers", [])
    if not isinstance(marked, list):
        raise ValueError("marked_prime_powers must be a list when supplied")
    records = []
    for offset, value in enumerate(marked):
        if not isinstance(value, dict):
            raise ValueError(f"marked_prime_powers[{offset}] must be an object")
        n = _integer(value.get("n"), f"marked_prime_powers[{offset}].n")
        prime = _integer(value.get("prime"), f"marked_prime_powers[{offset}].prime")
        exponent = _integer(value.get("exponent"), f"marked_prime_powers[{offset}].exponent")
        if n not in indices or prime not in primes or exponent < 1:
            raise ValueError("each marked power needs a listed n, a listed prime and a positive exponent")
        if exponent >= (2 * n).bit_length():
            raise ValueError(f"marked power {prime}^{exponent} is outside [{n + 1},{2 * n}]")
        power = prime ** exponent
        if not n < power <= 2 * n:
            raise ValueError(f"marked value {prime}^{exponent}={power} is outside [{n + 1},{2 * n}]")
        records.append({"n": n, "prime": prime, "exponent": exponent})
    if len({(row["n"], row["prime"], row["exponent"]) for row in records}) != len(records):
        raise ValueError("marked_prime_powers contains a duplicate record")
    return sorted(indices), sorted(primes), sorted(records, key=lambda row: (row["n"], row["prime"], row["exponent"]))


def diagnose(path: Path, include_weights: bool = True) -> dict[str, Any]:
    indices, primes, marked = _parse(path)
    by_n: dict[int, list[dict[str, int]]] = {}
    rows = []
    for n in indices:
        report = valuation_moments(n, primes)
        by_n[n] = report["table"]
        rows.append({
            "n": n,
            "window": [n + 1, 2 * n],
            "total_weight": str(report["total_weight"]),
            "max_normalized_atom": _fraction_text(Fraction(max(item["weight"] for item in report["table"]), report["total_weight"])),
            **({"weights": [{**atom, "weight": str(atom["weight"])} for atom in report["table"]]}
               if include_weights else {}),
            "valuation_moments": [
                {**moment, "valuation_weighted_sum": str(moment["valuation_weighted_sum"])}
                for moment in report["moments"]
            ],
        })
    row_by_n = {row["n"]: row for row in rows}
    marked_output = []
    for marker in marked:
        row = row_by_n[marker["n"]]
        value = marker["prime"] ** marker["exponent"]
        atom_weight = next(item["weight"] for item in by_n[marker["n"]] if item["value"] == value)
        maximum = Fraction(max(item["weight"] for item in by_n[marker["n"]]), int(row["total_weight"]))
        moment = next(item for item in row["valuation_moments"] if item["prime"] == marker["prime"])
        centred = Fraction(moment["mean_minus_baseline"])
        marked_output.append({
            **marker,
            "value": value,
            "normalized_atom_weight": _fraction_text(Fraction(atom_weight, int(row["total_weight"]))),
            "normalized_max_atom": _fraction_text(maximum),
            "centered_mean": moment["mean_minus_baseline"],
            "centered_mean_over_exponent_times_max_atom": _fraction_text(centred / (marker["exponent"] * maximum)),
        })
    return {
        "source": "Sondow 2002 Theorem 1 coefficient formula, evaluated as finite exact integer weights",
        "indices": indices,
        "primes": primes,
        "per_index": rows,
        "marked_prime_power_diagnostics": marked_output,
        "scope": (
            "Every displayed mean is an exact finite weighted average. The geometric baseline and any marked-power "
            "normalization are diagnostics, not an asserted limiting law. This output contains no coefficient fit, "
            "no infinite-family conclusion, and no irrationality conclusion for Euler's constant."
        ),
    }


def _self_test() -> None:
    table = sondow_weight_table(4)
    assert table == [
        {"value": 5, "local_index": 1, "weight": 3500},
        {"value": 6, "local_index": 2, "weight": 25900},
        {"value": 7, "local_index": 3, "weight": 25900},
        {"value": 8, "local_index": 4, "weight": 3500},
    ]
    report = valuation_moments(4, [2, 3])
    assert report["total_weight"] == 58800
    assert report["moments"][0]["mean"] == "13/21"
    assert report["moments"][1]["mean"] == "37/84"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--summary", action="store_true", help="omit the per-atom coefficient table")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input_json is not None:
                raise ValueError("--self-test takes no input file")
            _self_test()
            print(json.dumps({"self_test": "passed", "weight_table_n4_checked": True}, sort_keys=True))
            return 0
        if arguments.input_json is None:
            raise ValueError("input_json is required unless --self-test is used")
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        print(json.dumps(diagnose(arguments.input_json, not arguments.summary), ensure_ascii=False,
                         indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
