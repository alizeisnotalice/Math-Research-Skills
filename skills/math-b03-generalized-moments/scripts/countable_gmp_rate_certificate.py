#!/usr/bin/env python3
"""Check the arithmetic portion of the effective countable-GMP rate proof.

This is deliberately *not* a GMP, SDP, or Positivstellensatz solver.  It checks
the exact rational algebra on pp. 8--10 of Gamertsfelder--Mourrain after the
caller has separately certified the source assumptions, the dual optimiser, and
the effective Positivstellensatz constants.  To retain exact arithmetic, the
supported exponents ``theta_i`` are positive integers (the box and unit-ball
specialisations in Theorem 2.3 have theta 1 or 2).

Input schema::

  {
    "certified_source_gates": {
      "assumption_1_3_s_fullness": true,
      "assumption_1_9_dual_attainment": true,
      "assumption_2_1_archimedean": true,
      "proposition_1_8_strong_duality": true,
      "effective_positivstellensatz_constants": true
    },
    "ell": 16,
    "support_degrees": [1],
    "components": [{
      "ell_i0": 1, "theta_i": 2, "gamma_i": "1",
      "f_i_max": "1", "hstar_i_max": "1",
      "h_w_min": "1", "h_w_max": "1"
    }],
    "t_dot_w": "1", "vstar_l1": "1"
  }

The program returns an exact witness epsilon and verifies both inequalities used
in (2.11)--(2.13), the degree threshold, and the resulting value-gap upper
bound.  A rejected result only says that this displayed arithmetic certificate
is incomplete; it does not refute the source theorem or the underlying GMP.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


REQUIRED_GATES = (
    "assumption_1_3_s_fullness",
    "assumption_1_9_dual_attainment",
    "assumption_2_1_archimedean",
    "proposition_1_8_strong_duality",
    "effective_positivstellensatz_constants",
)


def rational(value: Any, name: str) -> Fraction:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a rational number, not a Boolean")
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError(f"{name} must be an integer or a rational string")


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def integer(value: Any, name: str, *, minimum: int = 0) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < minimum:
        raise ValueError(f"{name} must be an integer at least {minimum}")
    return value


def rejected(reason: str, *, missing: list[str] | None = None) -> dict[str, Any]:
    result: dict[str, Any] = {
        "status": "rejected_incomplete_certificate",
        "arithmetic": "exact rational (fractions.Fraction)",
        "reason": reason,
        "scope": "This rejects only the displayed rate-certificate input; it is not a counterexample to the GMP or source theorem.",
    }
    if missing:
        result["missing_or_false_gates"] = missing
    return result


def analyse(raw: dict[str, Any]) -> dict[str, Any]:
    gates = raw.get("certified_source_gates")
    if not isinstance(gates, dict):
        return rejected("certified_source_gates must be an object containing all five source gates", missing=list(REQUIRED_GATES))
    missing = [name for name in REQUIRED_GATES if gates.get(name) is not True]
    if missing:
        return rejected("the source hypotheses are caller assertions and all must be explicitly certified", missing=missing)

    try:
        ell = integer(raw.get("ell"), "ell", minimum=1)
        support_degrees = raw.get("support_degrees")
        if not isinstance(support_degrees, list):
            raise ValueError("support_degrees must be a list")
        support_floor = max((integer(item, "support_degrees entry", minimum=0) for item in support_degrees), default=0)
        components = raw.get("components")
        if not isinstance(components, list) or not components:
            raise ValueError("components must be a nonempty list")
        t_dot_w = rational(raw.get("t_dot_w"), "t_dot_w")
        vstar_l1 = rational(raw.get("vstar_l1"), "vstar_l1")
        if t_dot_w <= 0 or vstar_l1 < 0:
            return rejected("t_dot_w must be positive and vstar_l1 must be nonnegative")
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return rejected(str(exc))

    rows: list[dict[str, Any]] = []
    kappas: list[Fraction] = []
    degree_floors: list[int] = []
    epsilons: list[Fraction] = []
    thetas: list[int] = []
    try:
        for index, component in enumerate(components):
            if not isinstance(component, dict):
                raise ValueError(f"component {index} must be an object")
            ell_i0 = integer(component.get("ell_i0"), f"components[{index}].ell_i0", minimum=0)
            theta_i = integer(component.get("theta_i"), f"components[{index}].theta_i", minimum=1)
            gamma_i = rational(component.get("gamma_i"), f"components[{index}].gamma_i")
            f_i_max = rational(component.get("f_i_max"), f"components[{index}].f_i_max")
            hstar_i_max = rational(component.get("hstar_i_max"), f"components[{index}].hstar_i_max")
            h_w_min = rational(component.get("h_w_min"), f"components[{index}].h_w_min")
            h_w_max = rational(component.get("h_w_max"), f"components[{index}].h_w_max")
            if min(gamma_i, f_i_max, hstar_i_max, h_w_min, h_w_max) <= 0:
                return rejected(f"component {index} needs strictly positive gamma_i, f_i_max, hstar_i_max, h_w_min and h_w_max")
            numerator_bound = 2 * f_i_max + vstar_l1 * hstar_i_max
            kappa_i = t_dot_w * numerator_bound * gamma_i ** theta_i / h_w_min
            epsilon_i = numerator_bound * gamma_i ** theta_i / (h_w_min * ell ** theta_i)
            # The construction makes the displayed threshold equal to ``ell``.
            # Compare its theta_i-th powers, avoiding any floating-point root.
            threshold_verified = ell ** theta_i >= gamma_i ** theta_i * numerator_bound / (epsilon_i * h_w_min)
            perturbation_cap = f_i_max / h_w_max
            rows.append({
                "component": index,
                "numerator_cap_2f_plus_normv_hstar": show(numerator_bound),
                "epsilon_i": show(epsilon_i),
                "q_min_lower_bound_epsilon_h_w_min": show(epsilon_i * h_w_min),
                "q_max_upper_bound": show(numerator_bound),
                "epsilon_i_leq_fmax_over_h_w_max": epsilon_i <= perturbation_cap,
                "fmax_over_h_w_max": show(perturbation_cap),
                "degree_threshold_verified_by_integer_power": threshold_verified,
                "threshold_rhs_formal": f"{show(gamma_i)} * ({show(numerator_bound)}/({show(epsilon_i)}*{show(h_w_min)}))^(1/{theta_i})",
                "kappa_i": show(kappa_i),
                "theta_i": theta_i,
                "ell_i0": ell_i0,
            })
            kappas.append(kappa_i)
            degree_floors.append(ell_i0)
            epsilons.append(epsilon_i)
            thetas.append(theta_i)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return rejected(str(exc))

    required_ell = max([support_floor, *degree_floors])
    if ell < required_ell:
        return rejected(f"ell={ell} is below source degree floor {required_ell} from ell_i0 and support_degrees")
    if not all(row["epsilon_i_leq_fmax_over_h_w_max"] and row["degree_threshold_verified_by_integer_power"] for row in rows):
        return rejected("at least one component fails the perturbation cap or degree-threshold arithmetic")

    theta = min(thetas)
    kappa = max(kappas)
    epsilon = max(epsilons)
    value_gap = kappa / ell ** theta
    return {
        "status": "accepted_conditional_rate_certificate",
        "arithmetic": "exact rational (fractions.Fraction); positive-integer theta_i only",
        "source": "Gamertsfelder--Mourrain, arXiv:2501.09385v4, Theorem 2.4 and Corollary 2.5, physical pp. 8--10",
        "certified_source_gates_are_caller_assertions": list(REQUIRED_GATES),
        "ell": ell,
        "required_ell_floor": required_ell,
        "components": rows,
        "selected_epsilon": show(epsilon),
        "theta": theta,
        "kappa": show(kappa),
        "certified_value_gap_upper_bound_kappa_ell_minus_theta": show(value_gap),
        "conclusion": f"Conditional on the asserted source gates, 0 <= p* - p*_ell <= {show(value_gap)} at ell={ell}.",
        "boundary": "The program neither proves S-fullness, dual attainment, strong duality, membership in the countable cone, nor an effective Positivstellensatz. It certifies no optimizer convergence; uniqueness is an additional source hypothesis for that separate conclusion.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON certificate input")
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("top-level JSON value must be an object")
        result = analyse(raw)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        result = rejected(f"invalid input: {exc}")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
