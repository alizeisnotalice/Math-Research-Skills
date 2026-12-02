#!/usr/bin/env python3
"""Check one finite R343 source-neighbourhood budget exactly.

The input gives marked source portions for a finite list of strict open-ball
witnesses.  It verifies the first recursive routing step of R343.  It does
not construct marks, compact cores, or a covering family of all level-set
centres.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


def q(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must have {dimension} rational coordinates")
    return tuple(q(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def squared_distance(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum(((x - y) ** 2 for x, y in zip(left, right, strict=True)), Q(0))


def positive_overlap(left: dict[str, Q], right: dict[str, Q]) -> bool:
    return any(left[source] > 0 and right[source] > 0 for source in left)


def certify(data: Any) -> tuple[dict[str, Any], int]:
    if not isinstance(data, dict) or data.get("mode") != "source-neighbourhood-budget-r343":
        raise ValueError("mode must be source-neighbourhood-budget-r343")
    dimension = data.get("dimension")
    if type(dimension) is not int or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    tau, h = q(data.get("tau"), "tau"), q(data.get("h"), "h")
    if tau <= 0 or not Q(0) <= h < 1:
        raise ValueError("require tau>0 and 0<=h<1")

    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms: dict[str, tuple[Q, tuple[Q, ...]]] = {}
    position_owner: dict[tuple[Q, ...], str] = {}
    for index, item in enumerate(raw_atoms):
        if not isinstance(item, dict) or set(item) != {"id", "mass", "point"}:
            raise ValueError(f"atoms[{index}] must have id, mass, point")
        source = item["id"]
        if not isinstance(source, str) or not source or source in atoms:
            raise ValueError(f"atoms[{index}].id must be unique and nonempty")
        mass = q(item["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        point = vector(item["point"], dimension, f"atoms[{index}].point")
        if point in position_owner:
            raise ValueError(
                f"atoms[{index}].point duplicates the physical support of {position_owner[point]!r}"
            )
        position_owner[point] = source
        atoms[source] = mass, point
    total_mass = sum((mass for mass, _ in atoms.values()), Q(0))

    raw_tasks = data.get("tasks")
    if not isinstance(raw_tasks, list) or not raw_tasks:
        raise ValueError("tasks must be a nonempty list")
    tasks: dict[str, dict[str, Any]] = {}
    failures: list[dict[str, str]] = []
    for index, item in enumerate(raw_tasks):
        required = {"id", "center", "radius", "mark", "core_atoms", "core_width_over_radius_upper"}
        if not isinstance(item, dict) or set(item) != required:
            raise ValueError(f"tasks[{index}] must have {sorted(required)}")
        task_id = item["id"]
        if not isinstance(task_id, str) or not task_id or task_id in tasks:
            raise ValueError(f"tasks[{index}].id must be unique and nonempty")
        center = vector(item["center"], dimension, f"tasks[{index}].center")
        radius = q(item["radius"], f"tasks[{index}].radius")
        width = q(item["core_width_over_radius_upper"], f"tasks[{index}].core_width_over_radius_upper")
        if radius <= 0 or width < 0:
            raise ValueError(f"tasks[{index}] has an invalid radius or core-width ratio")
        if not isinstance(item["mark"], dict) or not set(item["mark"]).issubset(atoms):
            raise ValueError(f"tasks[{index}].mark has an unknown source")
        mark = {source: q(item["mark"].get(source, "0"), f"tasks[{index}].mark[{source}]") for source in atoms}
        if any(value < 0 or value > 1 for value in mark.values()):
            raise ValueError(f"tasks[{index}].mark densities must lie in [0,1]")
        core = item["core_atoms"]
        if (not isinstance(core, list) or not core or not all(isinstance(source, str) for source in core)
                or len(set(core)) != len(core) or not set(core).issubset(atoms)):
            raise ValueError(f"tasks[{index}].core_atoms must be a nonempty list of source ids")
        outside = [source for source, value in mark.items()
                   if value > 0 and squared_distance(atoms[source][1], center) >= radius ** 2]
        mark_mass = sum((atoms[source][0] * value for source, value in mark.items()), Q(0))
        actual_capture = sum((mass for mass, point in atoms.values() if squared_distance(point, center) < radius ** 2), Q(0))
        if outside:
            failures.append({"task": task_id, "reason": "mark_is_not_supported_in_the_open_witness_ball", "sources": ",".join(sorted(outside))})
        if mark_mass == 0:
            failures.append({"task": task_id, "reason": "marked_demand_has_zero_mass"})
        if mark_mass <= tau * radius ** dimension:
            failures.append({"task": task_id, "reason": "marked_demand_is_not_a_strict_tau_witness", "marked_mass": text(mark_mass), "threshold": text(tau * radius ** dimension)})
        tasks[task_id] = {"center": center, "radius": radius, "width": width, "mark": mark,
                          "core": set(core), "mark_mass": mark_mass, "actual_capture": actual_capture}

    ordered = sorted(tasks, key=lambda name: (-tasks[name]["radius"], name))
    neighbours: dict[str, list[str]] = {}
    envelopes: dict[str, dict[str, Q]] = {}
    for name, task in tasks.items():
        adjacent = [other for other in ordered if tasks[other]["radius"] <= task["radius"]
                    and positive_overlap(task["mark"], tasks[other]["mark"])]
        neighbours[name] = adjacent
        envelopes[name] = {
            source: max((tasks[other]["mark"][source] for other in adjacent), default=Q(0))
            for source in atoms
        }
        outer_mass = sum((atoms[source][0] * density for source, density in envelopes[name].items()
                          if source not in task["core"]), Q(0))
        if outer_mass > h * task["mark_mass"]:
            failures.append({"task": name, "reason": "minimum_neighbourhood_envelope_exceeds_h_budget", "outer_mass": text(outer_mass), "h_times_mark_mass": text(h * task["mark_mass"])})

    representatives: list[str] = []
    assignments: dict[str, str | None] = {}
    for name in ordered:
        if tasks[name]["mark_mass"] == 0:
            assignments[name] = None
            continue
        representative = next((chosen for chosen in representatives if positive_overlap(tasks[name]["mark"], tasks[chosen]["mark"])), None)
        if representative is None:
            representative = name
            representatives.append(name)
        assignments[name] = representative
    representative_mass = sum((tasks[name]["mark_mass"] for name in representatives), Q(0))
    if representative_mass > total_mass:
        failures.append({"reason": "selected_representative_marks_are_not_mutually_singular", "selected_mass": text(representative_mass), "total_source_mass": text(total_mass)})

    child_checks: list[dict[str, Any]] = []
    for name in ordered:
        representative = assignments[name]
        if representative is None:
            child_checks.append({"task": name, "representative": None, "dominated": False,
                                 "skipped_zero_mark": True, "residual_mark_mass": "0"})
            continue
        core = tasks[representative]["core"]
        residual = {source: Q(0) if source in core else density for source, density in tasks[name]["mark"].items()}
        envelope = envelopes[representative]
        dominated = all(residual[source] <= envelope[source] for source in atoms)
        if not dominated:
            failures.append({"task": name, "reason": "core_removed_child_mark_not_dominated_by_representative_envelope"})
        child_checks.append({"task": name, "representative": representative, "dominated": dominated,
                             "residual_mark_mass": text(sum((atoms[source][0] * density for source, density in residual.items()), Q(0)))})

    task_results = []
    for name in ordered:
        task = tasks[name]
        outer_mass = sum((atoms[source][0] * density for source, density in envelopes[name].items()
                          if source not in task["core"]), Q(0))
        task_results.append({
            "id": name,
            "strict_marked_witness_excess": text(task["mark_mass"] - tau * task["radius"] ** dimension),
            "actual_open_ball_P_capture": text(task["actual_capture"]),
            "marked_mass": text(task["mark_mass"]),
            "core_width_over_radius_upper_attested": text(task["width"]),
            "neighbours_with_radius_at_most_this_one": neighbours[name],
            "minimum_outer_envelope_mass": text(outer_mass),
            "h_times_mark_mass": text(h * task["mark_mass"]),
            "assigned_representative": assignments[name],
        })
    accepted = not failures
    return {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": "Exact finite atomic first-step ledger. Core membership and width bounds are supplied attestations. The finite list has no nontrivial outer-volume conclusion. The R343 all-centre bound requires a whole witness family, compact cores, their true width bounds, and recursive use of the stated analytic selection proof.",
        "dimension": dimension,
        "tau": text(tau),
        "h": text(h),
        "source_total_mass": text(total_mass),
        "selected_representatives": representatives,
        "selected_representative_mark_mass": text(representative_mass),
        "representatives_fit_source_mass": representative_mass <= total_mass,
        "tasks": task_results,
        "child_dominations": child_checks,
        "failures": failures,
    }, 0 if accepted else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    arguments = parser.parse_args()
    try:
        result, status = certify(json.loads(arguments.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "invalid", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
