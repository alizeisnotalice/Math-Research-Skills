#!/usr/bin/env python3
"""Certify one exact adjacent Wolfs lattice scale and rounding defect.

The supplied HNFs are the *already constructed* sum lattices at consecutive
degrees.  The only real reference used here is the published finite
Wolfs--Van Assche rational sum, evaluated exactly by the sibling checker.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
import importlib.util
import json
from pathlib import Path
import sys
from typing import Any


MODE = "wolfs_adjacent_lattice_embedding"
METHOD = "r132_adjacent_sum_hnf_v1"
MAX_RIGHT_DEGREE = 128


def integer(value: Any, name: str, *, positive: bool = False) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    if value < 0 or (positive and value == 0):
        raise ValueError(f"{name} must be positive" if positive else f"{name} must be nonnegative")
    return value


def hnf(value: Any, name: str) -> tuple[int, int, int]:
    if not isinstance(value, dict) or set(value) != {"G", "H", "S"}:
        raise ValueError(f"{name} must contain exactly G, H, and S")
    G = integer(value["G"], f"{name}.G", positive=True)
    H = integer(value["H"], f"{name}.H", positive=True)
    S = integer(value["S"], f"{name}.S")
    if S >= H:
        raise ValueError(f"{name}.S must satisfy 0 <= S < H")
    if gcd(gcd(G, H), S) != 1:
        raise ValueError(f"{name} must be primitive")
    return G, H, S


def contains(point: tuple[int, int], target: tuple[int, int, int]) -> bool:
    q, p = point
    G, H, S = target
    return q % G == 0 and (p - (q // G) * S) % H == 0


def scaled_inclusion(source: tuple[int, int, int], target: tuple[int, int, int], multiplier: int) -> bool:
    G, H, S = source
    # These are the two HNF basis columns.  Their membership is equivalent to
    # multiplier * source being a sublattice of target.
    return contains((multiplier * G, multiplier * S), target) and contains((0, multiplier * H), target)


def nearest_unique(value: Fraction) -> int:
    doubled = 2 * value
    if doubled.denominator == 1 and doubled.numerator % 2:
        raise ArithmeticError("exact Wolfs scaled reference is half-integral; nearest integer is ambiguous")
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def ceil_four_thirds(n: int) -> int:
    target = n ** 4
    lower, upper = n, n * n
    while lower < upper:
        middle = (lower + upper) // 2
        if middle ** 3 < target:
            lower = middle + 1
        else:
            upper = middle
    return lower


def lcm_prefix(n: int) -> int:
    return reduce(lcm, range(1, n + 1), 1)


def load_wolfs() -> Any:
    location = Path(__file__).with_name("check_wolfs_power_determinant.py")
    spec = importlib.util.spec_from_file_location("wolfs_adjacent_exact_sum", location)
    if spec is None or spec.loader is None:
        raise ImportError("cannot load the installed exact Wolfs finite-sum routine")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse(raw: Any) -> tuple[int, tuple[int, int, int], tuple[int, int, int], int, dict[str, Any]]:
    allowed = {"mode", "method", "left_degree", "left_sum_HNF", "right_sum_HNF", "common_multiplier", "expected"}
    required = allowed - {"expected"}
    if not isinstance(raw, dict) or not required <= raw.keys() <= allowed:
        raise ValueError("input fields are mode, method, left_degree, left_sum_HNF, right_sum_HNF, common_multiplier, optional expected")
    if raw.get("mode") != MODE or raw.get("method") != METHOD:
        raise ValueError(f"mode/method must be {MODE}/{METHOD}")
    left_degree = integer(raw["left_degree"], "left_degree", positive=True)
    right_degree = left_degree + 1
    if left_degree < 8 or right_degree > MAX_RIGHT_DEGREE:
        raise ValueError(f"require 8 <= left_degree and right_degree <= {MAX_RIGHT_DEGREE}")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return (left_degree, hnf(raw["left_sum_HNF"], "left_sum_HNF"),
            hnf(raw["right_sum_HNF"], "right_sum_HNF"),
            integer(raw["common_multiplier"], "common_multiplier", positive=True), expected)


def certificate(raw: Any) -> dict[str, Any]:
    left_degree, left_hnf, right_hnf, multiplier, expected = parse(raw)
    right_degree = left_degree + 1
    left_into_right = scaled_inclusion(left_hnf, right_hnf, multiplier)
    right_into_left = scaled_inclusion(right_hnf, left_hnf, multiplier)
    if not left_into_right or not right_into_left:
        raise ArithmeticError("the supplied multiplier does not certify both adjacent HNF inclusions")

    wolfs = load_wolfs()
    left_index, right_index = ceil_four_thirds(left_degree), ceil_four_thirds(right_degree)
    left_reference = wolfs.wolfs_ratio(left_index)
    right_reference = wolfs.wolfs_ratio(right_index)
    left_scale = lcm_prefix(left_degree) * left_hnf[0]
    right_scale = lcm_prefix(right_degree) * right_hnf[0]
    left_integer = nearest_unique(left_scale * left_reference)
    right_integer = nearest_unique(right_scale * right_reference)
    common = gcd(left_scale, right_scale)
    u, v = right_scale // common, left_scale // common
    defect = u * left_integer - v * right_integer
    reference_gap = u * left_scale * abs(left_reference - right_reference)
    defect_bound = Fraction(u + v, 2) + reference_gap
    if abs(defect) > defect_bound:
        raise ArithmeticError("adjacent defect exceeds the exact comparison budget")

    result: dict[str, Any] = {
        "status": "accepted-finite-adjacent-lattice-embedding",
        "degrees": {"left": left_degree, "right": right_degree},
        "adjacent_HNF_inclusions": {
            "common_multiplier": str(multiplier),
            "multiplier_times_left_subset_right": left_into_right,
            "multiplier_times_right_subset_left": right_into_left,
        },
        "exact_references": {
            "left_laguerre_index": left_index,
            "right_laguerre_index": right_index,
            "left": display(left_reference),
            "right": display(right_reference),
        },
        "scales": {"left": str(left_scale), "right": str(right_scale), "gcd": str(common)},
        "reduced_scale_ratio": {"u_right_over_gcd": str(u), "v_left_over_gcd": str(v)},
        "nearest_integers": {"left": str(left_integer), "right": str(right_integer), "ties_absent": True},
        "rounding_defect_J": str(defect),
        "defect_bound_2absJ_le_u_plus_v": 2 * abs(defect) <= u + v,
        "scaled_reference_gap": display(reference_gap),
        "finite_defect_abs_upper": display(defect_bound),
        "scope": (
            "Exact finite certificate for supplied adjacent primitive sum-HNFs and the deterministic published Wolfs finite sums. "
            "It checks both scaled HNF inclusions, unambiguous exact rounding, and one integer defect. "
            "With separately proved asymptotics log(A_n)=2n+o(n) and A_n|y_n-gamma|<=exp(-2n+o(n)), "
            "an eventual zero tail of these defects is equivalent to rational gamma; this finite certificate neither proves "
            "an infinite nonzero subsequence nor irrationality."
        ),
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if key not in result or result[key] != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(arguments.input.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, ImportError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
