#!/usr/bin/env python3
"""Certify a scalar boundary saddle for one explicit cone augmented Lagrangian."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any

Q = Fraction


def rational(value: Any, name: str) -> Q:
    if type(value) is int:
        return Q(value)
    if isinstance(value, str):
        try:
            return Q(value)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{name} must be an integer or rational string") from error
    raise ValueError(f"{name} must be an integer or rational string")


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def coefficient(data: dict[str, Any], key: str) -> Q:
    if key not in data:
        raise ValueError(f"objective.{key} is required")
    return rational(data[key], f"objective.{key}")


def verify(data: dict[str, Any]) -> dict[str, Any]:
    expected = {"constraint_upper", "objective", "candidate_x", "candidate_multiplier", "penalty_parameter"}
    if not isinstance(data, dict) or set(data) != expected:
        raise ValueError("input needs constraint_upper, objective, candidate_x, candidate_multiplier and penalty_parameter")
    objective = data["objective"]
    if not isinstance(objective, dict) or set(objective) != {"quadratic", "linear", "constant"}:
        raise ValueError("objective needs quadratic, linear and constant")
    r = rational(data["constraint_upper"], "constraint_upper")
    x_star = rational(data["candidate_x"], "candidate_x")
    multiplier = rational(data["candidate_multiplier"], "candidate_multiplier")
    penalty = rational(data["penalty_parameter"], "penalty_parameter")
    quadratic = coefficient(objective, "quadratic")
    linear = coefficient(objective, "linear")
    constant = coefficient(objective, "constant")
    expected_linear = -2 * quadratic * r - multiplier
    value_at_boundary = quadratic * r * r + linear * r + constant
    checks = {
        "active_boundary": x_star == r,
        "strict_quadratic_curvature": quadratic > 0,
        "dual_cone_membership_mu_nonnegative": multiplier >= 0,
        "positive_penalty_parameter": penalty > 0,
        "stationarity_at_boundary": linear == expected_linear,
    }
    result: dict[str, Any] = {
        "model": "minimize a*x^2+b*x+d subject to x<=r with L_c=f+mu*(x-r)+c*max(x-r,0)^2",
        "candidate": {"x": show(x_star), "multiplier": show(multiplier), "penalty_parameter": show(penalty)},
        "checks": checks,
        "source_scope": "finite scalar specialization of Dolgopolik Proposition 1, with A1-A3 proved directly for this displayed kernel",
    }
    if not all(checks.values()):
        result.update({"status": "rejected-scalar-cone-saddle", "certifies": None})
        return result
    result.update({
        "status": "verified-scalar-cone-saddle",
        "constraint": "x<=r is feasible and the multiplier cone is R_+",
        "objective_value": show(value_at_boundary),
        "factorization": {
            "objective_on_feasible_side": f"f(r)+{show(quadratic)}*(x-r)^2-{show(multiplier)}*(x-r)",
            "augmented_lagrangian": f"f(r)+{show(quadratic)}*(x-r)^2+{show(penalty)}*max(x-r,0)^2",
        },
        "a1_a2_a3_direct_checks": {
            "feasible_kernel_upper_bound": "for y<=0 and mu>=0, mu*y+c*max(y,0)^2<=0",
            "zero_multiplier_at_feasible_point": "the kernel is zero at mu=0",
            "infeasible_multiplier_blow_up": "for y>0, Phi(y,t,c)=t*y+c*y^2 tends to +infinity as t tends to +infinity",
        },
        "certifies": "the displayed pair is a global saddle for this L_c and x=r is a global optimum of the stated scalar constrained problem",
        "scope_limit": "This verifies a supplied scalar quadratic kernel. It does not verify an arbitrary augmented-Lagrangian saddle certificate, multiplier localization, KKT regularity, or a duality theorem.",
    })
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        result = verify(raw)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"].startswith("verified-") else 1


if __name__ == "__main__":
    raise SystemExit(main())
