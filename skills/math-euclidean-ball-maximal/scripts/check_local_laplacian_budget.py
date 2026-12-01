#!/usr/bin/env python3
"""Accumulate a certified finite local-Laplacian witness ledger exactly.

The input is a record of externally proved facts, not evidence from which
those facts can be inferred.  This program verifies the rational mass and
radius arithmetic in the conditional R304 charge.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
from typing import Any


REQUIRED_EXTERNAL_FACTS = {
    "nonnegative_l1_density",
    "finite_signed_laplacian",
    "positive_mass_partition_complete",
    "strict_witness_interval",
    "local_radii_are_upper_bounds",
}


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be a rational string or integer")
    try:
        return Q(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must be a rational string or integer") from error


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def read(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read input: {error}") from error
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    return data


def certify(data: dict[str, Any]) -> dict[str, Any]:
    required = {
        "ambient_dimension", "total_mass", "threshold_normalization",
        "global_radius_upper", "positive_laplacian_mass", "partition", "external_facts",
    }
    if set(data) != required:
        raise ValueError("input must contain exactly the documented ledger fields")
    n = data["ambient_dimension"]
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("ambient_dimension must be a positive integer")
    total_mass = rational(data["total_mass"], "total_mass")
    tau = rational(data["threshold_normalization"], "threshold_normalization")
    global_radius = rational(data["global_radius_upper"], "global_radius_upper")
    positive_mass = rational(data["positive_laplacian_mass"], "positive_laplacian_mass")
    if min(total_mass, tau, global_radius, positive_mass) <= 0:
        raise ValueError("masses, threshold_normalization and global_radius_upper must be positive")
    if tau * global_radius**n < total_mass:
        raise ValueError("global_radius_upper must satisfy threshold_normalization * upper^n >= total_mass")
    facts = data["external_facts"]
    if not isinstance(facts, dict) or set(facts) != REQUIRED_EXTERNAL_FACTS:
        raise ValueError("external_facts must state every documented external premise")
    if any(not isinstance(value, str) or not value.strip() for value in facts.values()):
        raise ValueError("each external fact must have a nonempty proof locator")
    partition = data["partition"]
    if not isinstance(partition, list) or not partition:
        raise ValueError("partition must be a nonempty list")
    rows: list[dict[str, str]] = []
    total_charge = Q()
    summed_mass = Q()
    factor = Q(1, 2 * (n + 2))
    for index, raw in enumerate(partition):
        if not isinstance(raw, dict) or set(raw) != {"positive_laplacian_mass", "local_radius_upper"}:
            raise ValueError(f"partition[{index}] must contain positive_laplacian_mass and local_radius_upper")
        mass = rational(raw["positive_laplacian_mass"], f"partition[{index}].positive_laplacian_mass")
        radius = rational(raw["local_radius_upper"], f"partition[{index}].local_radius_upper")
        if mass <= 0 or radius < 0:
            raise ValueError(f"partition[{index}] mass must be positive and radius nonnegative")
        if radius > global_radius:
            raise ValueError(f"partition[{index}].local_radius_upper exceeds global_radius")
        charge = factor * mass * radius * radius
        rows.append({
            "positive_laplacian_mass": text(mass),
            "local_radius_upper": text(radius),
            "conditional_charge": text(charge),
        })
        summed_mass += mass
        total_charge += charge
    if summed_mass != positive_mass:
        raise ValueError("partition positive_laplacian masses must sum exactly to positive_laplacian_mass")
    global_charge = factor * positive_mass * global_radius * global_radius
    selected = min(total_charge, global_charge)
    return {
        "status": "accepted-conditional-ledger",
        "ambient_dimension": n,
        "threshold_normalization_lambda_times_omega_n": text(tau),
        "total_mass": text(total_mass),
        "global_radius_upper": text(global_radius),
        "positive_laplacian_mass": text(positive_mass),
        "partition": rows,
        "local_laplacian_charge": text(total_charge),
        "global_laplacian_charge": text(global_charge),
        "selected_laplacian_charge": text(selected),
        "conditional_level_set_budget_lambda_times_volume": text(total_mass + selected),
        "local_improves_global": total_charge < global_charge,
        "external_facts": facts,
        "scope": (
            "Exact arithmetic for the conditional bound lambda*|{Mf>lambda}| "
            "<= total_mass + selected_laplacian_charge. The supplied fact locators "
            "are not proved or independently checked by this program."
        ),
    }


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certify(read(examples / "local-laplacian-budget-positive.json"))
    try:
        certify(read(examples / "local-laplacian-budget-rejected.json"))
    except ValueError as error:
        rejected = str(error)
    else:
        raise AssertionError("rejected ledger unexpectedly passed")
    if accepted["selected_laplacian_charge"] != "7/4":
        raise AssertionError("positive fixture charge changed")
    return {
        "status": "self-test",
        "selected_laplacian_charge": accepted["selected_laplacian_charge"],
        "conditional_level_set_budget_lambda_times_volume": accepted["conditional_level_set_budget_lambda_times_volume"],
        "local_improves_global": accepted["local_improves_global"],
        "rejected_reason": rejected,
        "all_checks_passed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group(required=True)
    choices.add_argument("--input", type=Path)
    choices.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        result = self_test() if arguments.self_test else certify(read(arguments.input))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    except (AssertionError, ValueError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
