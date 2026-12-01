#!/usr/bin/env python3
"""Replay finite prime-cell data behind the R52 cancellation argument.

The checker has two deliberately separate scopes.  ``full_hasse`` verifies
all finite Hasse hypotheses used for the interior tail congruences.  The
``adjacent_packet_s1`` mode verifies only the narrower adjacent harmonic
identity, on an explicit nonzero telescoping family.  The latter must never
be read as a witness for the full Hasse system.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import re
import sys

from check_hasse_dyadic_laurent_block import factors, harmonic, shift_weight


harmonic = cache(harmonic)


def integer(raw, label):
    if not isinstance(raw, str) or re.fullmatch(r"0|-?[1-9][0-9]*", raw) is None:
        raise ValueError(f"{label} must be a canonical integer string")
    return int(raw)


def fraction_string(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def primes_through(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            sieve[prime * prime::prime] = bytes((limit - prime * prime) // prime + 1)
    return [n for n, flag in enumerate(sieve) if flag]


def prime_cells(start, strict_lower, right_node):
    primes = [p for p in primes_through(right_node) if strict_lower < p <= right_node]
    nodes = sorted(set([start - 1, *primes, right_node]))
    gaps = [right - left for left, right in zip(nodes, nodes[1:])]
    return primes, nodes, gaps


def sparse_coefficients(rows, start):
    if not isinstance(rows, list) or not rows:
        raise ValueError("coefficients must be a nonempty sparse list")
    output, previous = {}, start - 1
    for row in rows:
        if not isinstance(row, list) or len(row) != 2 or type(row[0]) is not int:
            raise ValueError("each coefficient must be [index, canonical integer string]")
        n, value = row
        if not previous < n < 2 * start:
            raise ValueError("indices must strictly increase in [start, 2*start)")
        value = integer(value, f"coefficient at {n}")
        if not value:
            raise ValueError("omit zero coefficients from the sparse vector")
        output[n], previous = value, n
    digest = sha256("".join(f"{n} {u}\n" for n, u in output.items()).encode()).hexdigest()
    return output, digest


def source_hashes(raw):
    source = raw.get("source", {})
    if not isinstance(source, dict) or any(
        not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None
        for value in source.values()
    ):
        raise ValueError("source must be a SHA-256 map when supplied")
    return source


def rows_for_full_system(start, order, coefficients):
    if start <= 10 * (order + 1):
        raise ValueError("require start > 10*(order+1)")
    moments = [sum(value * n ** power for n, value in coefficients.items())
               for power in range(order + 1)]
    if moments[0]:
        raise ValueError("the required total coefficient sum does not vanish")
    blocks = []
    for shift in range(order + 1):
        logs, harmonic_sum = Counter(), Fraction()
        for n, value in coefficients.items():
            weighted = shift_weight(n, order, shift) * value
            harmonic_sum += weighted * harmonic(n + shift - 1)
            for prime, exponent in factors(n + shift).items():
                logs[prime] += weighted * exponent
        if any(logs.values()):
            raise ValueError(f"shift {shift} has a nonzero prime-log row")
        if harmonic_sum.denominator != 1:
            raise ValueError(f"shift {shift} harmonic sum is not integral")
        blocks.append({"shift": shift, "harmonic_value": str(harmonic_sum.numerator),
                       "prime_log_rows_checked": len(logs)})
    return moments, blocks


def tail_table(coefficients, primes, powers, inclusive):
    result = []
    for prime in primes:
        for power in powers:
            tail = sum(value * n ** power for n, value in coefficients.items()
                       if (n >= prime if inclusive else n > prime))
            quotient, residue = divmod(tail, prime)
            result.append({"prime": prime, "power": power, "tail": str(tail),
                           "quotient": str(quotient), "residue": str(residue)})
    return result


def closed_cells(coefficients, nodes):
    return [{"left_open": left, "right_closed": right,
             "sum": str(sum(value for n, value in coefficients.items() if left < n <= right))}
            for left, right in zip(nodes, nodes[1:])]


def full_hasse(raw):
    allowed = {"mode", "start", "order", "height_bound", "coefficients", "source", "expected"}
    if set(raw) - allowed or raw.get("mode") != "full_hasse":
        raise ValueError("unrecognized full_hasse input")
    start, order = raw.get("start"), raw.get("order")
    if type(start) is not int or type(order) is not int or order < 1:
        raise ValueError("start and positive order must be integers")
    height = integer(raw.get("height_bound"), "height_bound")
    if height <= 0:
        raise ValueError("height_bound must be positive")
    source = source_hashes(raw)
    coefficients, digest = sparse_coefficients(raw.get("coefficients"), start)
    if any(abs(value) > height for value in coefficients.values()):
        raise ValueError("height_bound does not bound every coefficient")
    moments, blocks = rows_for_full_system(start, order, coefficients)
    primes, nodes, gaps = prime_cells(start, start + order, 2 * start - 1)
    tails = tail_table(coefficients, primes, range(order + 1), inclusive=False)
    if any(row["residue"] != "0" for row in tails):
        raise ArithmeticError("an interior full-system tail residue is nonzero")
    cells = closed_cells(coefficients, nodes)
    delta, square_sum = max(gaps), sum(gap * gap for gap in gaps)
    gate_left = 2 * height * delta
    gate = gate_left < start
    cells_zero = all(row["sum"] == "0" for row in cells)
    if gate and not cells_zero:
        raise ArithmeticError("the height-gap gate holds but a prime-cell sum is nonzero")
    status = "prime_cell_cancellation_certified" if gate else "outside_height_gap_gate"
    result = {
        "status": status,
        "scope": "full finite Hasse hypotheses, including all shifts and harmonic integrality",
        "start": start,
        "order": order,
        "source": source,
        "raw_coefficient_sha256": digest,
        "support_size": len(coefficients),
        "height_bound": str(height),
        "actual_height": str(max(map(abs, coefficients.values()))),
        "ordinary_moment_diagnostics_degrees_0_through_order": [str(value) for value in moments],
        "full_hasse_blocks": blocks,
        "interior_primes": primes,
        "tail_residues": tails,
        "prime_cell_sums": cells,
        "max_gap_delta": delta,
        "sum_squared_gaps": square_sum,
        "strict_gate": {"left": str(gate_left), "right": str(start), "holds": gate},
        "actual_all_prime_cell_sums_zero": cells_zero,
        "lipschitz_budget_per_unit_lipschitz": (fraction_string(Fraction(height * square_sum, start * start))
                                                 if gate else None),
        "claim": ("Every displayed cell sum is certified zero by the finite height-gap argument."
                  if gate else "No prime-cell cancellation conclusion is drawn because 2HDelta < N fails."),
    }
    return result


def adjacent_packet(raw):
    allowed = {"mode", "start", "source", "expected"}
    if set(raw) - allowed or raw.get("mode") != "adjacent_packet_s1":
        raise ValueError("unrecognized adjacent_packet_s1 input")
    start = raw.get("start")
    if type(start) is not int or start <= 10:
        raise ValueError("start must be an integer greater than 10")
    source = source_hashes(raw)
    coefficients = Counter()
    packets = 0
    for t in range((start + 2) // 2, (2 * start - 1) // 3 + 1):
        for n, value in ((2 * t, 2), (2 * t - 1, -2), (3 * t, -3), (3 * t - 1, 3)):
            coefficients[n] += value
        packets += 1
    coefficients = {n: value for n, value in sorted(coefficients.items()) if value}
    if not packets or sum(coefficients.values()):
        raise ArithmeticError("the adjacent packet construction failed")
    harmonic_value = sum(value * harmonic(n) for n, value in coefficients.items())
    if harmonic_value:
        raise ArithmeticError("the adjacent harmonic identity failed")
    height = max(map(abs, coefficients.values()))
    primes = [p for p in primes_through(2 * start - 1) if start < p < 2 * start]
    nodes = [start, *primes, 2 * start]
    gaps = [right - left for left, right in zip(nodes, nodes[1:])]
    tails = tail_table(coefficients, primes, [0], inclusive=True)
    if any(row["residue"] != "0" for row in tails):
        raise ArithmeticError("an adjacent harmonic tail residue is nonzero")
    cells = [{"left_closed": left, "right_open": right,
              "sum": str(sum(value for n, value in coefficients.items() if left <= n < right))}
             for left, right in zip(nodes, nodes[1:])]
    delta, square_sum = max(gaps), sum(gap * gap for gap in gaps)
    gate_left = 2 * height * delta
    if not gate_left < start:
        raise ArithmeticError("the intended positive fixture misses the height-gap gate")
    if not all(row["sum"] == "0" for row in cells):
        raise ArithmeticError("the adjacent prime cells are not all zero")
    return {
        "status": "adjacent_prime_cell_cancellation_certified",
        "scope": "adjacent s=1 harmonic identity only; not a full Hasse-system witness",
        "start": start,
        "source": source,
        "packets": packets,
        "support_size": len(coefficients),
        "actual_height": str(height),
        "ordinary_total": str(sum(coefficients.values())),
        "adjacent_harmonic_sum": fraction_string(harmonic_value),
        "interior_primes": primes,
        "tail_residues": tails,
        "prime_cell_sums": cells,
        "max_gap_delta": delta,
        "sum_squared_gaps": square_sum,
        "strict_gate": {"left": str(gate_left), "right": str(start), "holds": True},
        "lipschitz_budget_per_unit_lipschitz": fraction_string(Fraction(height * square_sum, start * start)),
        "claim": "The displayed half-open prime cells have zero sum under the adjacent-only convention.",
    }


def check_expected(result, expected):
    if expected is None:
        return
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    for key, value in expected.items():
        if result.get(key) != value:
            raise ValueError(f"pinned field {key} did not reproduce")


def certificate(raw):
    if not isinstance(raw, dict):
        raise ValueError("the input must be an object")
    result = full_hasse(raw) if raw.get("mode") == "full_hasse" else adjacent_packet(raw)
    check_expected(result, raw.get("expected"))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(args.input.read_text())), indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
