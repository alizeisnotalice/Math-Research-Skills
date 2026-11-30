#!/usr/bin/env python3
"""Check the finite boundary-colouring tail arithmetic from Lemma 8.1."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

REQUIRED = {
    "dimension", "slot_multiplicity", "inverse_temperature", "pin_failure_probability",
    "boundary_sites", "conditional_magnetization_lower", "claimed_tail_given_boundary_lower",
    "claimed_unconditional_tail_base2_exponent",
}

def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error

def natural(value, name, lower=1):
    if isinstance(value, bool) or not isinstance(value, int) or value < lower:
        raise ValueError(f"{name} must be an integer at least {lower}")
    return value

def check(data):
    if set(data) != REQUIRED:
        raise ValueError(f"expected exactly {sorted(REQUIRED)}")
    dimension = natural(data["dimension"], "dimension", 3)
    slots = natural(data["slot_multiplicity"], "slot_multiplicity")
    boundary_sites = natural(data["boundary_sites"], "boundary_sites")
    claimed_exponent = natural(data["claimed_unconditional_tail_base2_exponent"], "claimed_unconditional_tail_base2_exponent")
    beta = rational(data["inverse_temperature"], "inverse_temperature")
    pin_failure = rational(data["pin_failure_probability"], "pin_failure_probability")
    conditional_mean = rational(data["conditional_magnetization_lower"], "conditional_magnetization_lower")
    claimed_tail = rational(data["claimed_tail_given_boundary_lower"], "claimed_tail_given_boundary_lower")
    if beta <= 0:
        raise ValueError("inverse_temperature must be positive")
    if not 0 <= pin_failure < Fraction(1, 4):
        raise ValueError("pin_failure_probability must lie in [0, 1/4)")
    if not 0 <= claimed_tail <= 1:
        raise ValueError("claimed_tail_given_boundary_lower must lie in [0, 1]")
    spin = Fraction(slots, 2)
    required_mean = spin * (1 - pin_failure)
    if not required_mean <= conditional_mean <= spin:
        raise ValueError("conditional_magnetization_lower must lie between S(1-p) and S")
    tail_lower = 1 - 2 * pin_failure
    if claimed_tail > tail_lower:
        raise ValueError(f"claimed conditional tail lower bound {claimed_tail} exceeds the derived {tail_lower}")
    mark_expectation_upper = 2 * dimension * beta * slots * slots * boundary_sites
    cycle_budget = slots * boundary_sites + 2 * mark_expectation_upper
    required_exponent = cycle_budget + 1
    if claimed_exponent < required_exponent:
        raise ValueError(f"claimed base-2 exponent {claimed_exponent} is smaller than the derived {required_exponent}")
    return {
        "status": "accepted", "spin": str(spin), "required_conditional_mean": str(required_mean),
        "conditional_tail_lower": str(tail_lower), "expected_boundary_marks_upper": str(mark_expectation_upper),
        "expected_boundary_cycles_upper": str(cycle_budget),
        "derived_unconditional_tail_lower": f"2^(-{required_exponent})",
        "claimed_unconditional_tail_lower": f"2^(-{claimed_exponent})",
        "scope": "Finite arithmetic of Lemma 8.1 only. Loop-colouring, pin, and conditional-independence hypotheses are supplied.",
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.certificate.read_text())
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
