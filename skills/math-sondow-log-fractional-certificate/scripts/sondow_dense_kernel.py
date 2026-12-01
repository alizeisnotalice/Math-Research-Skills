#!/usr/bin/env python3
"""Check a supplied finite Sondow log-kernel combination exactly.

The rows are recomputed from Theorem 1 of Sondow, *Criteria for
Irrationality of Euler's Constant* (arXiv:math/0209070v2).  This is a
finite checker only: an exact cancellation and an Abel-sign gate for one
range do not establish an infinite family or the irrationality of gamma.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from math import comb, lcm
from pathlib import Path
from typing import Any


def integer(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    return value


def factor_multiset(value: int) -> list[int]:
    """Return prime factors with multiplicity, using deterministic trial division."""
    if value < 1:
        raise ValueError("factorisation requires a positive integer")
    factors: list[int] = []
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.append(divisor)
            value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        factors.append(value)
    return factors


def denominator(index: int) -> int:
    return lcm(*range(1, 2 * index + 1))


def scaled_harmonics(index: int, scale: int) -> list[int]:
    values = [0]
    for divisor in range(1, 2*index + 1):
        values.append(values[-1] + scale // divisor)
    return values


def integer_linear_form(index_weights: dict[int, int]) -> tuple[int, int]:
    """Return A and B in B*gamma-A after exact log cancellation."""
    a = b = 0
    for index, weight in index_weights.items():
        if not weight:
            continue
        scale = denominator(index)
        harmonics = scaled_harmonics(index, scale)
        a += weight * sum(comb(index,i)**2 * harmonics[index+i] for i in range(index+1))
        b += weight * scale * comb(2*index,index)
    return a,b


def integer_weights(index: int) -> list[int]:
    """The coefficients of log(index+k), in order k=1,...,index."""
    if isinstance(index, bool) or not isinstance(index, int) or index < 1:
        raise ValueError("index must be a positive integer")
    d = denominator(index)
    harmonics = [0]
    for divisor in range(1, index + 1):
        harmonics.append(harmonics[-1] + d // divisor)
    prefix = []
    running = 0
    binomial = 1
    for offset in range((index + 1) // 2):
        harmonic_difference = harmonics[index - offset] - harmonics[offset]
        running += 2 * binomial**2 * harmonic_difference
        prefix.append(running)
        binomial = binomial * (index - offset) // (offset + 1)
    return [prefix[min(k - 1, index - k)] for k in range(1, index + 1)]


def integer_row(index: int) -> Counter[int]:
    """Prime-exponent row of log(S_index), using Sondow's integer weights."""
    result: Counter[int] = Counter()
    for value, weight in enumerate(integer_weights(index), index + 1):
        for prime in factor_multiset(value):
            result[prime] += weight
    return result


def independent_integer_row(index: int) -> Counter[int]:
    """A second exact evaluation of the same row, retaining rational harmonics."""
    d = denominator(index)
    harmonics = [Fraction()]
    for divisor in range(1, index + 1):
        harmonics.append(harmonics[-1] + Fraction(1, divisor))
    partial_sums = []
    total = Fraction()
    for offset in range((index + 1) // 2):
        total += comb(index, offset) ** 2 * (harmonics[index - offset] - harmonics[offset])
        weight = 2 * d * total
        if weight.denominator != 1 or weight < 0:
            raise ArithmeticError("Sondow weight was not a nonnegative integer")
        partial_sums.append(weight.numerator)
    result: Counter[int] = Counter()
    for k in range(1, index + 1):
        weight = partial_sums[min(k - 1, index - k)]
        for prime in factor_multiset(index + k):
            result[prime] += weight
    return result


def parse_weights(payload: dict[str, Any], start: int, end: int) -> dict[int, int]:
    source = payload.get("weights")
    width = end - start + 1
    if isinstance(source, list):
        if len(source) != width:
            raise ValueError(f"weights list must have exactly {width} entries")
        return {start + offset: integer(value, f"weights[{offset}]") for offset, value in enumerate(source)}
    if isinstance(source, dict):
        weights = {index: 0 for index in range(start, end + 1)}
        for key, value in source.items():
            try:
                index = int(key)
            except (TypeError, ValueError) as error:
                raise ValueError(f"weight index {key!r} is not an integer") from error
            if str(index) != str(key) or index < start or index > end:
                raise ValueError(f"weight index {key!r} is outside [{start}, {end}]")
            weights[index] = integer(value, f"weights[{key!r}]")
        return weights
    raise ValueError("weights must be a dense integer list or an index-to-integer object")


def parse_input(path: Path) -> tuple[int, int, int, dict[int, int], int | None, list[int]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON value must be an object")
    n = integer(payload.get("N"), "N")
    if n < 1:
        raise ValueError("N must be positive")
    range_data = payload.get("range", {})
    if range_data is None:
        range_data = {}
    if not isinstance(range_data, dict):
        raise ValueError("range must be an object when supplied")
    start = integer(range_data.get("start", n), "range.start")
    end = integer(range_data.get("end", 2 * n), "range.end")
    if start < n or end < start:
        raise ValueError("require N <= range.start <= range.end")
    weights = parse_weights(payload, start, end)
    budget = payload.get("l1_budget")
    if budget is not None:
        budget = integer(budget, "l1_budget")
        if budget < 0:
            raise ValueError("l1_budget must be nonnegative")
    q_values = payload.get("q", [])
    if isinstance(q_values, int) and not isinstance(q_values, bool):
        q_values = [q_values]
    if not isinstance(q_values, list) or any(integer(value, "q entry") < 1 for value in q_values):
        raise ValueError("q must be a positive integer or a list of positive integers")
    return n, start, end, weights, budget, q_values


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def check(path: Path) -> dict[str, Any]:
    n, start, end, weights, budget, q_values = parse_input(path)
    rows = {index: integer_row(index) for index in range(start, end + 1)}
    independently_recomputed = all(rows[index] == independent_integer_row(index) for index in rows)
    if not independently_recomputed:
        raise ArithmeticError("independent prime-row recomputation disagreed")
    residual: Counter[int] = Counter()
    for index, row in rows.items():
        for prime, exponent in row.items():
            residual[prime] += weights[index] * exponent
    residual = Counter({prime: exponent for prime, exponent in residual.items() if exponent})
    exact_cancellation = not residual

    cumulative = Fraction()
    values = []
    for index in range(start, end + 1):
        cumulative += Fraction(weights[index] * denominator(index), 16 ** (index - n))
        values.append(cumulative)
    abel = [{"j": index, "s_j": fraction_text(value)}
            for index, value in enumerate(values, start)]
    abel_nonnegative = all(value >= 0 for value in values)
    abel_strict = any(value > 0 for value in values)
    if abel_nonnegative and abel_strict:
        sign = 1
    elif all(value <= 0 for value in values) and any(value < 0 for value in values):
        sign = -1
    else:
        sign = 0
    l1 = sum(abs(value) for value in weights.values())
    bound = sum((Fraction(abs(value), 2**index) for index, value in weights.items()), Fraction())
    a,b = integer_linear_form(weights)
    q_gates = [
        {"q": q, "q_times_bound": fraction_text(q * bound), "q_times_bound_leq_one": q * bound <= 1,
         "denominator_excluded": exact_cancellation and sign != 0 and q * bound <= 1}
        for q in q_values
    ]
    if not l1:
        sign_status = "zero_relation_has_no_strict_positivity"
    elif sign:
        sign_status = "sufficient_abel_sign_condition_certified"
    else:
        sign_status = "undecided_by_abel_sufficient_condition"
    return {
        "source": "Sondow 2002, Theorem 1 (arXiv:math/0209070v2): prime-exponent rows of log(S_j)",
        "input": {"N": n, "range": [start, end], "weights": {str(j): weights[j] for j in weights}},
        "prime_rows_recomputed_independently": independently_recomputed,
        "prime_row_summaries": [
            {"j": j, "d_2j": denominator(j), "prime_count": len(rows[j]),
             "exponent_l1": sum(rows[j].values())}
            for j in range(start, end + 1)
        ],
        "exact_log_cancellation": exact_cancellation,
        "nonzero_log_residual_by_prime": {str(p): residual[p] for p in sorted(residual)},
        "abel_cumulatives_s_j": abel,
        "abel_nonnegative": abel_nonnegative,
        "abel_has_strict_positive_term": abel_strict,
        "abel_sign_status": sign_status,
        "abel_certified_orientation": sign if sign else None,
        "integer_form_a": a,
        "integer_form_b": b,
        "integer_form_has_certified_nonzero_remainder": exact_cancellation and sign != 0,
        "l1_norm": l1,
        "l1_budget": budget,
        "l1_budget_met": None if budget is None else l1 <= budget,
        "strict_remainder_bound": (
            f"|R| < {fraction_text(bound)}" if l1 else "R = 0 for the zero relation"
        ),
        "remainder_bound_sum_abs_vj_2_minus_j": fraction_text(bound),
        "finite_q_gates": q_gates,
        "scope": (
            "This checks one supplied finite combination. Exact log cancellation plus the Abel condition "
            "is only a sufficient finite sign gate. It neither rejects positivity when the gate fails nor "
            "infers an infinite family, an irrationality result, or a nonzero residual without its own proof."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate_json", type=Path)
    parser.add_argument("--require-exact-cancellation", action="store_true")
    parser.add_argument("--require-positive-abel", action="store_true")
    parser.add_argument("--require-nonzero-abel", action="store_true")
    arguments = parser.parse_args()
    try:
        result = check(arguments.certificate_json)
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    if arguments.require_exact_cancellation and not result["exact_log_cancellation"]:
        return 1
    if arguments.require_positive_abel and result["abel_certified_orientation"] != 1:
        return 1
    if arguments.require_nonzero_abel and result["abel_certified_orientation"] is None:
        return 1
    return 0


if __name__ == "__main__":
    # Local exact lattice witnesses can exceed the decimal conversion limit.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    raise SystemExit(main())
