#!/usr/bin/env python3
"""Check the finite shared-product-slot valuation pattern in V22, Prop. 5.1.

This is a *conditional arithmetic checker*.  Its JSON input consists of
supplied p-adic valuations; ``null`` means that the corresponding quantity is
zero (valuation +infinity).  It does not construct an elliptic-curve point or
prove the source's norm/trace and pole-obstruction hypotheses.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any, Optional


INF: Optional[int] = None
RECIPROCALS = ("DH", "A1", "A2", "A3", "A4", "B0", "B1", "B2", "B3", "B4")
REQUIRED = ("N", "E1", "E2_star", "E3", "E4", "H", *RECIPROCALS)


def add(*values: Optional[int]) -> Optional[int]:
    """Add extended valuations; null is +infinity (the zero term)."""
    if any(value is None for value in values):
        return INF
    return sum(values)  # type: ignore[arg-type]


def mul(coefficient: int, value: Optional[int]) -> Optional[int]:
    return INF if value is None else coefficient * value


def display(value: Optional[int]) -> str:
    return "+infinity (zero)" if value is None else str(value)


def json_value(value: Optional[int]) -> Optional[int]:
    return value


def strict_integer_lower(bound: Fraction) -> int:
    """The least integer strictly greater than ``bound``."""
    return bound.numerator // bound.denominator + 1


def least_even_strictly_greater(bound: Fraction) -> int:
    candidate = strict_integer_lower(bound)
    return candidate if candidate % 2 == 0 else candidate + 1


class InputError(ValueError):
    pass


def valuation(obj: dict[str, Any], key: str, where: str) -> Optional[int]:
    if key not in obj:
        raise InputError(f"{where}: missing valuation '{key}'")
    value = obj[key]
    if value is not None and (not isinstance(value, int) or isinstance(value, bool)):
        raise InputError(f"{where}.{key}: expected an integer or null")
    return value


@dataclass(frozen=True)
class Slot:
    number: int
    values: dict[str, Optional[int]]
    terms: dict[str, dict[str, Optional[int]]]
    factor_valuations: dict[str, int]
    product_valuation: int


def factor_terms(mu: int, v: dict[str, Optional[int]]) -> dict[str, dict[str, Optional[int]]]:
    # These are the four displayed V22 factors, with v(c)=-mu.
    return {
        "F0": {
            "1": 0,
            "c^5*N^4": add(-5 * mu, mul(4, v["N"])),
            "c^2*B1^2": add(-2 * mu, mul(2, v["B1"])),
            "-c^7*E1^4": add(-7 * mu, mul(4, v["E1"])),
            "c^4*DH^4": add(-4 * mu, mul(4, v["DH"])),
        },
        "F1": {
            "1": 0,
            "c^5*E4^4": add(-5 * mu, mul(4, v["E4"])),
            "c^2*A3^2": add(-2 * mu, mul(2, v["A3"])),
            "-c^7*H^4": add(-7 * mu, mul(4, v["H"])),
            "c^4*B2^4": add(-4 * mu, mul(4, v["B2"])),
        },
        "F2": {
            "1": 0,
            "c^5*E3^4": add(-5 * mu, mul(4, v["E3"])),
            "c^2*B4^2": add(-2 * mu, mul(2, v["B4"])),
            "-c^11*E2_star^4": add(-11 * mu, mul(4, v["E2_star"])),
            "c^4*A2^4": add(-4 * mu, mul(4, v["A2"])),
        },
        "F3": {
            "1": 0,
            "c*A1^2": add(-mu, mul(2, v["A1"])),
            "c^2*B3^2": add(-2 * mu, mul(2, v["B3"])),
            "-c^3*A4^2": add(-3 * mu, mul(2, v["A4"])),
            "c^4*B0^4": add(-4 * mu, mul(4, v["B0"])),
        },
    }


def unique_finite_minimum(terms: dict[str, Optional[int]], label: str) -> int:
    finite = [(name, value) for name, value in terms.items() if value is not None]
    minimum = min(value for _, value in finite)
    winners = [name for name, value in finite if value == minimum]
    if len(winners) != 1:
        raise InputError(f"{label}: non-unique minimum {minimum} at {', '.join(winners)}")
    return minimum


def read_slot(raw: Any, number: int, mu: int) -> Slot:
    if not isinstance(raw, dict):
        raise InputError(f"slots[{number - 1}]: expected an object")
    values = {key: valuation(raw, key, f"slots[{number - 1}]") for key in REQUIRED}
    for key in RECIPROCALS:
        value = values[key]
        if value is not None and value % 2:
            raise InputError(f"slots[{number - 1}].{key}: finite reciprocal valuation must be even")
    terms = factor_terms(mu, values)
    factors = {name: unique_finite_minimum(data, f"slot {number} {name}") for name, data in terms.items()}
    return Slot(number, values, terms, factors, sum(factors.values()))


def required_bounds(mu: int) -> dict[str, Any]:
    threshold = -Fraction(mu, 4)
    # If v(F)>threshold, every displayed term has valuation >threshold.
    arbitrary = {
        "N": Fraction(19 * mu, 16),
        "E1": Fraction(27 * mu, 16),
        "E3": Fraction(19 * mu, 16),
        "E4": Fraction(19 * mu, 16),
        "H": Fraction(27 * mu, 16),
        "E2_star": Fraction(43 * mu, 16),
    }
    reciprocal = {
        "DH": Fraction(3 * mu, 4), "B1": Fraction(7 * mu, 8),
        "A3": Fraction(7 * mu, 8), "B2": Fraction(3 * mu, 4),
        "B4": Fraction(7 * mu, 8), "A2": Fraction(3 * mu, 4),
        "A1": Fraction(3 * mu, 8), "B3": Fraction(7 * mu, 8),
        "A4": Fraction(11 * mu, 8), "B0": Fraction(15 * mu, 16),
    }
    return {
        "factor_threshold": str(threshold),
        "integer_lower_bounds": {key: strict_integer_lower(bound) for key, bound in arbitrary.items()},
        "positive_even_reciprocal_lower_bounds": {
            key: least_even_strictly_greater(bound) for key, bound in reciprocal.items()
        },
        "source_consequences_at_mu_at_least_1": {
            "E2_star": ">= 3", "E1_E3_E4_H_N": ">= 2",
            "all_reciprocal_tests": "positive even",
        },
    }


def check(payload: dict[str, Any]) -> dict[str, Any]:
    mu = payload.get("mu")
    if not isinstance(mu, int) or isinstance(mu, bool) or mu <= 0 or mu % 2 != 1:
        raise InputError("mu must be a positive odd integer")
    if payload.get("source_norm_trace_gate") is not True:
        raise InputError(
            "source_norm_trace_gate must be true: caller must separately establish the V22 norm/trace gate"
        )
    d = valuation(payload, "D_valuation", "input")
    cmq = valuation(payload, "c_minus_q_valuation", "input")
    if d is not None and not Fraction(d, 1) > -Fraction(mu, 4):
        raise InputError("D_valuation must satisfy v(D)>-mu/4 (source pole-obstruction premise)")
    if cmq is not None and not Fraction(cmq, 1) > -Fraction(3 * mu, 4):
        raise InputError("c_minus_q_valuation must satisfy v(c-q)>-3mu/4 (source pole-obstruction premise)")
    raw_slots = payload.get("slots")
    if not isinstance(raw_slots, list) or len(raw_slots) != 2:
        raise InputError("slots must contain exactly two supplied shared-product slots")
    slots = [read_slot(raw, index + 1, mu) for index, raw in enumerate(raw_slots)]
    # V22 has v(F_i)<=0; these are additional source-side premises, checkable on supplied terms.
    for slot in slots:
        bad = {name: value for name, value in slot.factor_valuations.items() if value > 0}
        if bad:
            raise InputError(f"slot {slot.number}: source factor gate v(F_i)<=0 fails: {bad}")
    winner = max(slots, key=lambda slot: slot.product_valuation)
    threshold = -Fraction(mu, 4)
    if not Fraction(winner.product_valuation, 1) > threshold:
        raise InputError(
            f"no shared-slot witness: max v(W)={winner.product_valuation} is not > -mu/4={threshold}"
        )
    # Since each factor has valuation <=0 and their sum is > threshold, each is > threshold.
    lower = required_bounds(mu)
    violations: dict[str, str] = {}
    for key, bound in lower["integer_lower_bounds"].items():
        value = winner.values[key]
        if value is not None and value < bound:
            violations[key] = f"{value} < required {bound}"
    for key, bound in lower["positive_even_reciprocal_lower_bounds"].items():
        value = winner.values[key]
        if value is not None and value < bound:
            violations[key] = f"{value} < required even {bound}"
    if violations:
        raise InputError("selected witness violates derived term bounds: " + json.dumps(violations, sort_keys=True))
    return {
        "status": "conditional-pass",
        "claim_scope": (
            "Exact consequence of supplied valuations plus caller-certified V22 pole, reciprocal, and norm/trace premises; "
            "not a verification of an elliptic point, source hypotheses, or a general irrationality theorem."
        ),
        "mu": mu,
        "source_premises_recorded": {
            "source_norm_trace_gate": True,
            "D_valuation": json_value(d),
            "c_minus_q_valuation": json_value(cmq),
        },
        "slots": [
            {
                "slot": slot.number,
                "factor_term_valuations": slot.terms,
                "factor_valuations_by_unique_minimum": slot.factor_valuations,
                "W_valuation_as_sum": slot.product_valuation,
            }
            for slot in slots
        ],
        "selected_max_slot": winner.number,
        "selected_W_valuation": winner.product_valuation,
        "strict_witness_test": f"{winner.product_valuation} > {-Fraction(mu, 4)}",
        "derived_orders": lower,
        "selected_slot_values": winner.values,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input with exactly two slots")
    parser.add_argument("--pretty", action="store_true", help="indent JSON output")
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8") as handle:
            payload = json.load(handle)
        if not isinstance(payload, dict):
            raise InputError("top-level JSON value must be an object")
        result = check(payload)
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2 if args.pretty else None, sort_keys=args.pretty))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
