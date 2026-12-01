#!/usr/bin/env python3
"""Verify an exact finite CILP outer-truncation lower certificate.

The finite LP is the paper's L_r outer approximation.  The script checks only
finite rational arithmetic.  Its infinite-state conclusion is conditional on
the explicitly declared global hypotheses in the input.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


ASSUMPTIONS = {
    "metzler_on_full_state_space",
    "g_nonnegative_on_full_state_space",
    "a_r_is_global_tail_bound",
    "w_is_norm_like_and_truncation_is_its_sublevel_set",
    "each_h_column_has_finite_support",
    "infinite_feasible_set_is_nonempty",
    "moment_bound_holds_for_every_infinite_feasible_point",
    "interior_rows_have_no_omitted_incoming_coefficients",
    "objective_is_in_W",
    "objective_tail_bound_is_global",
}
REQUIRED = {
    "schema",
    "truncation_level",
    "moment_bound",
    "tail_g_over_w_bound",
    "tail_abs_f_over_w_bound",
    "states",
    "interior_rows",
    "declared_global_assumptions",
    "dual",
    "claimed_finite_primal_objective",
}


def rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def exact_keys(mapping: object, expected: set[str], name: str) -> dict:
    if not isinstance(mapping, dict) or set(mapping) != expected:
        raise ValueError(f"{name} must have exactly {sorted(expected)}")
    return mapping


def check(document: object) -> dict:
    document = exact_keys(document, REQUIRED, "certificate")
    if document["schema"] != "cilp-outer-truncation-v1":
        raise ValueError("schema must be cilp-outer-truncation-v1")
    level = rational(document["truncation_level"], "truncation_level")
    if level.denominator != 1 or level <= 0:
        raise ValueError("truncation_level must be a positive integer")
    moment = rational(document["moment_bound"], "moment_bound")
    tail_g = rational(document["tail_g_over_w_bound"], "tail_g_over_w_bound")
    tail_f = rational(document["tail_abs_f_over_w_bound"], "tail_abs_f_over_w_bound")
    if min(moment, tail_g, tail_f) < 0:
        raise ValueError("moment and tail bounds must be nonnegative")

    raw_assumptions = exact_keys(
        document["declared_global_assumptions"], ASSUMPTIONS, "declared_global_assumptions"
    )
    if any(value is not True for value in raw_assumptions.values()):
        raise ValueError("every global assumption must be explicitly true")

    raw_states = document["states"]
    if not isinstance(raw_states, list) or not raw_states:
        raise ValueError("states must be a nonempty list")
    states: dict[str, dict[str, Fraction]] = {}
    for index, raw in enumerate(raw_states):
        raw = exact_keys(raw, {"id", "w", "g", "f", "primal"}, f"states[{index}]")
        state = raw["id"]
        if not isinstance(state, str) or not state or state in states:
            raise ValueError("state ids must be distinct nonempty strings")
        values = {key: rational(raw[key], f"states[{index}].{key}") for key in ("w", "g", "f", "primal")}
        if values["w"] < 0 or values["g"] < 0 or values["primal"] < 0:
            raise ValueError("state w, g, and primal values must be nonnegative")
        states[state] = values
    state_ids = set(states)

    raw_rows = document["interior_rows"]
    if not isinstance(raw_rows, list):
        raise ValueError("interior_rows must be a list")
    rows: dict[str, tuple[Fraction, dict[str, Fraction]]] = {}
    for index, raw in enumerate(raw_rows):
        raw = exact_keys(raw, {"id", "rhs", "coefficients"}, f"interior_rows[{index}]")
        row_id = raw["id"]
        if not isinstance(row_id, str) or not row_id or row_id in rows:
            raise ValueError("interior row ids must be distinct nonempty strings")
        coefficients = raw["coefficients"]
        if not isinstance(coefficients, dict) or set(coefficients) != state_ids:
            raise ValueError("every interior row must list exactly the finite state coefficients")
        rows[row_id] = (
            rational(raw["rhs"], f"interior_rows[{index}].rhs"),
            {state: rational(value, f"interior_rows[{index}].coefficients[{state}]") for state, value in coefficients.items()},
        )

    primal_g = sum((state["primal"] * state["g"] for state in states.values()), Fraction())
    primal_w = sum((state["primal"] * state["w"] for state in states.values()), Fraction())
    primal_f = sum((state["primal"] * state["f"] for state in states.values()), Fraction())
    lower_mass = 1 - moment * tail_g
    if primal_g < lower_mass or primal_g > 1:
        raise ValueError("finite primal violates 1-c*a_r <= rho(g) <= 1")
    if primal_w > moment:
        raise ValueError("finite primal violates the moment bound")
    for row_id, (rhs, coefficients) in rows.items():
        if sum((states[state]["primal"] * coefficients[state] for state in states), Fraction()) != rhs:
            raise ValueError(f"finite primal violates interior row {row_id}")
    claimed_primal = rational(document["claimed_finite_primal_objective"], "claimed_finite_primal_objective")
    if claimed_primal != primal_f:
        raise ValueError("claimed_finite_primal_objective disagrees with the finite primal")

    dual = exact_keys(
        document["dual"],
        {"equality_multipliers", "lower_mass_multiplier", "upper_mass_multiplier", "moment_multiplier"},
        "dual",
    )
    equality_multipliers = dual["equality_multipliers"]
    if not isinstance(equality_multipliers, dict) or set(equality_multipliers) != set(rows):
        raise ValueError("dual equality multipliers must match the interior rows")
    y = {row_id: rational(value, f"dual.equality_multipliers[{row_id}]") for row_id, value in equality_multipliers.items()}
    z_lower = rational(dual["lower_mass_multiplier"], "dual.lower_mass_multiplier")
    z_upper = rational(dual["upper_mass_multiplier"], "dual.upper_mass_multiplier")
    z_moment = rational(dual["moment_multiplier"], "dual.moment_multiplier")
    if max(z_lower, z_upper, z_moment) > 0:
        raise ValueError("dual inequality multipliers must be nonpositive for this minimization LP")
    for state_id, state in states.items():
        left = sum((y[row_id] * rows[row_id][1][state_id] for row_id in rows), Fraction())
        left += z_lower * (-state["g"]) + z_upper * state["g"] + z_moment * state["w"]
        if left > state["f"]:
            raise ValueError(f"dual reduced-cost inequality fails at state {state_id}")
    dual_value = sum((y[row_id] * rows[row_id][0] for row_id in rows), Fraction())
    dual_value += z_lower * (-lower_mass) + z_upper + z_moment * moment
    if dual_value > primal_f:
        raise ValueError("finite primal/dual inequality fails")

    tail_error = moment * tail_f
    return {
        "status": "accepted-conditional-cilp-outer-lower-certificate",
        "finite_primal_objective": str(primal_f),
        "finite_dual_lower_bound": str(dual_value),
        "finite_primal_dual_gap": str(primal_f - dual_value),
        "global_lower_bound": str(dual_value - tail_error),
        "global_tail_error": str(tail_error),
        "assumptions_status": "declared global assumptions; not inferred from finite rows",
        "scope": "Under the declared Assumption 2.2 data and f in W, global_lower_bound <= inf_{rho in L} rho(f). This does not certify an infinite-state feasible primal point or an upper bound.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
