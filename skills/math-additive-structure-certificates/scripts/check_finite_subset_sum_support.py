#!/usr/bin/env python3
"""Exact support checker for finite subset sums of positive rationals."""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

RESOURCE_EXIT = 2


class InputError(ValueError):
    pass


class ResourceLimit(RuntimeError):
    def __init__(self, prefix_count: int, processed: int, reason: str) -> None:
        super().__init__(reason)
        self.prefix_count, self.processed, self.reason = prefix_count, processed, reason


def as_fraction(value: Any, index: int, max_bits: int) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise InputError(f"values[{index}] must be an integer or rational string")
    try:
        answer = Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise InputError(f"values[{index}] is not a rational: {value!r}") from error
    if answer <= 0:
        raise InputError(f"values[{index}] must be strictly positive, got {answer}")
    if answer.numerator.bit_length() > max_bits or answer.denominator.bit_length() > max_bits:
        raise InputError(f"values[{index}] exceeds --max-input-bits={max_bits}")
    return answer


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def normalize(values: list[Fraction], max_bits: int) -> tuple[int, int, list[int], Fraction]:
    denominator = 1
    for value in values:
        denominator = denominator // math.gcd(denominator, value.denominator) * value.denominator
        if denominator.bit_length() > max_bits:
            raise InputError(f"common denominator exceeds --max-input-bits={max_bits}")
    scaled = [value.numerator * (denominator // value.denominator) for value in values]
    common_divisor = math.gcd(*scaled)
    return denominator, common_divisor, [value // common_divisor for value in scaled], Fraction(common_divisor, denominator)


def enum_bitset(weights: list[int]) -> int:
    bits = 1
    for weight in weights:
        bits |= bits << weight
    return bits


def enum_sparse(weights: list[int], max_states: int) -> set[int]:
    support = {0}
    for processed, weight in enumerate(weights, start=1):
        support |= {old + weight for old in support}
        if len(support) > max_states:
            raise ResourceLimit(len(support), processed, f"sparse support exceeds state limit {max_states}")
    return support


def nonnegative_int(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise InputError(f"{label} must be a non-negative integer")
    return value


def record_equal(checks: list[dict[str, Any]], name: str, expected: Any, actual: Any) -> None:
    checks.append({"check": name, "passed": expected == actual, "expected": expected, "actual": actual})


def verify_partition(partition: Any, total: int, support_size: int, include_empty: bool, has_sum: Any,
                     checks: list[dict[str, Any]]) -> None:
    if not isinstance(partition, dict):
        raise InputError("claim.partition must be an object")
    support, exceptions = partition.get("support"), partition.get("exceptions")
    if not isinstance(support, list) or not isinstance(exceptions, list):
        raise InputError("claim.partition needs list fields support and exceptions")
    support_set = {nonnegative_int(x, "claim.partition.support entry") for x in support}
    exception_set = {nonnegative_int(x, "claim.partition.exceptions entry") for x in exceptions}
    domain_start = 0 if include_empty else 1
    well_formed = (
        len(support_set) == len(support)
        and len(exception_set) == len(exceptions)
        and not support_set.intersection(exception_set)
        and len(support_set) + len(exception_set) == total - domain_start + 1
        and all(domain_start <= point <= total for point in support_set)
        and all(domain_start <= point <= total for point in exception_set)
    )
    correct_support = well_formed and len(support_set) == support_size and all(has_sum(point) for point in support_set)
    checks.append({"check": "claimed primitive-lattice partition", "passed": correct_support,
                   "domain": [domain_start, total], "claimed_support_size": len(support),
                   "claimed_exception_size": len(exceptions)})


def near_minimum_gate(M: int, n: int, support_size: int,
                      total: int, checks: list[dict[str, Any]]) -> None:
    support_threshold = n * (n + 1) // 2 + 1 + M
    total_bound = n * (n + 1) // 2 + M
    support_within, total_within = support_size <= support_threshold, total <= total_bound
    checks.append({"check": "near-minimum-M comparison", "passed": support_within == total_within,
                   "M": M, "include_empty": True, "distinct_positive_input": True,
                   "near_minimum_criterion_met": support_within and total_within,
                   "support_threshold": support_threshold, "support_size": support_size,
                   "primitive_total_bound": total_bound, "primitive_total": total,
                   "support_within_threshold": support_within, "primitive_total_within_bound": total_within})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON certificate input")
    parser.add_argument("--bitset-max-total", type=int, default=10_000_000)
    parser.add_argument("--max-states", type=int, default=2_000_000)
    parser.add_argument("--max-input-bits", type=int, default=4096)
    parser.add_argument("--at-most", type=int, help="exact support-size upper cap")
    parser.add_argument("--at-least", type=int, help="exact support-size lower floor")
    args = parser.parse_args()
    if min(args.bitset_max_total, args.max_states, args.max_input_bits) < 1:
        parser.error("resource limits must be positive")
    if (args.at_most is not None and args.at_most < 0) or (args.at_least is not None and args.at_least < 0):
        parser.error("support-size caps must be non-negative")
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise InputError("top-level input must be a JSON object")
        source_values = raw.get("values")
        if not isinstance(source_values, list) or not source_values:
            raise InputError("values must be a non-empty JSON list")
        values = [as_fraction(value, index, args.max_input_bits) for index, value in enumerate(source_values)]
        include_empty = raw.get("include_empty", True)
        if not isinstance(include_empty, bool):
            raise InputError("include_empty must be boolean")
        M = None
        if "near_minimum_M" in raw:
            M = nonnegative_int(raw["near_minimum_M"], "near_minimum_M")
            if not include_empty or len(values) < 4 or len(set(values)) != len(values):
                raise InputError("near_minimum_M requires include_empty=true and at least four distinct positive values")
            if M > len(values) - 4:
                raise InputError(f"near_minimum_M must satisfy 0 <= M <= n-4 = {len(values) - 4}")
        denominator, common_divisor, weights, unit = normalize(values, args.max_input_bits)
        total = sum(weights)
        base: dict[str, Any] = {"input_count": len(values), "include_empty": include_empty,
            "common_denominator": denominator, "common_scaled_gcd": common_divisor,
            "primitive_lattice_unit": fraction_text(unit), "primitive_weights": weights,
            "primitive_total": total, "rational_total": fraction_text(sum(values, Fraction(0)))}
        try:
            if total <= args.bitset_max_total:
                bits = enum_bitset(weights)
                support_size = bits.bit_count() - (0 if include_empty else 1)
                has_sum = lambda point: bool((bits >> point) & 1) and (include_empty or point != 0)
                method = "integer-bitset"
            else:
                support = enum_sparse(weights, args.max_states)
                support_size = len(support) - (0 if include_empty else 1)
                has_sum = lambda point: point in support and (include_empty or point != 0)
                method = "sparse-exact-set"
        except ResourceLimit as limit:
            base.update({"status": "lower-bound-only", "exact": False, "method": "sparse-prefix",
                         "certified_support_lower_bound": max(0, limit.prefix_count - (0 if include_empty else 1)),
                         "processed_weights": limit.processed, "reason": limit.reason})
            print(json.dumps(base, indent=2, sort_keys=True))
            return RESOURCE_EXIT
        checks: list[dict[str, Any]] = []
        if args.at_most is not None:
            checks.append({"check": "CLI support-size upper cap", "passed": support_size <= args.at_most,
                           "expected_at_most": args.at_most, "actual": support_size})
        if args.at_least is not None:
            checks.append({"check": "CLI support-size lower floor", "passed": support_size >= args.at_least,
                           "expected_at_least": args.at_least, "actual": support_size})
        claim = raw.get("claim")
        if claim is not None:
            if not isinstance(claim, dict):
                raise InputError("claim must be an object")
            if "support_size" in claim:
                record_equal(checks, "claimed support size", nonnegative_int(claim["support_size"], "claim.support_size"), support_size)
            if "exception_count" in claim:
                count = (total + 1 if include_empty else total) - support_size
                record_equal(checks, "claimed exception count", nonnegative_int(claim["exception_count"], "claim.exception_count"), count)
            if "partition" in claim:
                verify_partition(claim["partition"], total, support_size, include_empty, has_sum, checks)
        if M is not None:
            near_minimum_gate(M, len(values), support_size, total, checks)
        passed = all(check["passed"] for check in checks)
        base.update({"status": "exact", "exact": True, "method": method, "support_size": support_size,
            "exception_count_from_full_lattice_interval": (total + 1 if include_empty else total) - support_size,
            "checks": checks, "all_checks_passed": passed})
        print(json.dumps(base, indent=2, sort_keys=True))
        return 0 if passed else 1
    except (InputError, json.JSONDecodeError, OSError) as error:
        print(json.dumps({"status": "rejected", "exact": False, "error": str(error)}, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    sys.exit(main())
