#!/usr/bin/env python3
"""Exact finite fibre-overlay ledger for Round 321 shared source mass.

The input is a finite atomic model of P and finite decompositions Q_j=sum_i
Q_{ji}.  It checks Q_j <= P separately for each j, lays each Q_{ji} into
consecutive intervals of the fibre [0,1], and measures selected fibres once.
Different j may deliberately reuse the same source mass.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


Q = Fraction
RATIONAL = re.compile(r"[+-]?\d+(?:/\d+)?\Z")


def qtext(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def rational(value: Any, field: str) -> Q:
    """Require a JSON string for a finite, exact rational number."""
    if not isinstance(value, str) or not RATIONAL.fullmatch(value):
        raise ValueError(f"{field} must be an integer or a/b rational string")
    try:
        return Q(value)
    except ZeroDivisionError as exc:
        raise ValueError(f"{field} has zero denominator") from exc


def object_with_only(raw: Any, allowed: set[str], field: str) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError(f"{field} must be an object")
    unknown = set(raw) - allowed
    if unknown:
        raise ValueError(f"{field} has unknown keys: {', '.join(sorted(unknown))}")
    return raw


def identifier(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{field} must be a nonempty string")
    return value


def merge_length(intervals: list[tuple[Q, Q]]) -> Q:
    """Return the exact Lebesgue length of a finite family of intervals."""
    end: Q | None = None
    length = Q(0)
    for left, right in sorted(intervals):
        if right < left:
            raise AssertionError("interval endpoints reversed")
        if end is None:
            end = right
            length += right - left
        elif right > end:
            length += right - max(left, end)
            end = right
    return length


def check(data: Any) -> tuple[dict[str, Any], int]:
    data = object_with_only(
        data,
        {"sources", "families", "selected", "claimed_selected_union_mass"},
        "input",
    )
    raw_sources = data.get("sources")
    if not isinstance(raw_sources, list) or not raw_sources:
        raise ValueError("sources must be a nonempty list")
    masses: dict[str, Q] = {}
    for index, raw in enumerate(raw_sources):
        source = object_with_only(raw, {"id", "mass"}, f"sources[{index}]")
        if set(source) != {"id", "mass"}:
            raise ValueError(f"sources[{index}] must have exactly id and mass")
        source_id = identifier(source["id"], f"sources[{index}].id")
        if source_id in masses:
            raise ValueError(f"duplicate source id {source_id!r}")
        mass = rational(source["mass"], f"sources[{index}].mass")
        if mass <= 0:
            raise ValueError(f"sources[{index}].mass must be positive")
        masses[source_id] = mass

    raw_families = data.get("families")
    if not isinstance(raw_families, list) or not raw_families:
        raise ValueError("families must be a nonempty list")
    # allocation[family][cluster][source] is a half-open fibre interval.
    allocation: dict[str, dict[str, dict[str, tuple[Q, Q]]]] = {}
    family_mass: dict[str, Q] = {}
    for family_index, raw in enumerate(raw_families):
        family = object_with_only(raw, {"id", "clusters"}, f"families[{family_index}]")
        if set(family) != {"id", "clusters"}:
            raise ValueError(f"families[{family_index}] must have exactly id and clusters")
        family_id = identifier(family["id"], f"families[{family_index}].id")
        if family_id in allocation:
            raise ValueError(f"duplicate family id {family_id!r}")
        raw_clusters = family["clusters"]
        if not isinstance(raw_clusters, list) or not raw_clusters:
            raise ValueError(f"families[{family_index}].clusters must be a nonempty list")
        offsets = {source_id: Q(0) for source_id in masses}
        clusters: dict[str, dict[str, tuple[Q, Q]]] = {}
        total = Q(0)
        for cluster_index, raw_cluster in enumerate(raw_clusters):
            cluster = object_with_only(
                raw_cluster,
                {"id", "masses"},
                f"families[{family_index}].clusters[{cluster_index}]",
            )
            if set(cluster) != {"id", "masses"}:
                raise ValueError(
                    f"families[{family_index}].clusters[{cluster_index}] must have exactly id and masses"
                )
            cluster_id = identifier(
                cluster["id"], f"families[{family_index}].clusters[{cluster_index}].id"
            )
            if cluster_id in clusters:
                raise ValueError(f"duplicate cluster id {cluster_id!r} in family {family_id!r}")
            raw_cluster_masses = cluster["masses"]
            if not isinstance(raw_cluster_masses, dict) or not raw_cluster_masses:
                raise ValueError(
                    f"families[{family_index}].clusters[{cluster_index}].masses must be a nonempty object"
                )
            if not set(raw_cluster_masses) <= set(masses):
                unknown = sorted(set(raw_cluster_masses) - set(masses))
                raise ValueError(f"cluster {cluster_id!r} names unknown sources: {', '.join(unknown)}")
            pieces: dict[str, tuple[Q, Q]] = {}
            cluster_total = Q(0)
            for source_id, raw_mass in raw_cluster_masses.items():
                amount = rational(
                    raw_mass,
                    f"families[{family_index}].clusters[{cluster_index}].masses[{source_id!r}]",
                )
                if amount < 0:
                    raise ValueError(f"cluster {cluster_id!r} has negative mass at source {source_id!r}")
                if amount == 0:
                    continue
                left = offsets[source_id]
                right = left + amount / masses[source_id]
                if right > 1:
                    raise ValueError(
                        f"family {family_id!r} exceeds P at source {source_id!r}: "
                        f"partial load {qtext(right * masses[source_id])} > {qtext(masses[source_id])}"
                    )
                pieces[source_id] = (left, right)
                offsets[source_id] = right
                cluster_total += amount
            if cluster_total == 0:
                raise ValueError(f"cluster {cluster_id!r} must have positive total mass")
            clusters[cluster_id] = pieces
            total += cluster_total
        allocation[family_id] = clusters
        family_mass[family_id] = total

    raw_selected = data.get("selected")
    if not isinstance(raw_selected, list) or not raw_selected:
        raise ValueError("selected must be a nonempty list")
    selected_ids: set[str] = set()
    intervals: dict[str, list[tuple[Q, Q]]] = {source_id: [] for source_id in masses}
    interval_records: dict[str, list[tuple[str, Q, Q]]] = {source_id: [] for source_id in masses}
    contributions: list[dict[str, Any]] = []
    naive_total = Q(0)
    for index, raw in enumerate(raw_selected):
        line = object_with_only(raw, {"id", "kind", "family", "cluster", "sources"}, f"selected[{index}]")
        line_id = identifier(line.get("id"), f"selected[{index}].id")
        if line_id in selected_ids:
            raise ValueError(f"duplicate selected line id {line_id!r}")
        selected_ids.add(line_id)
        kind = line.get("kind")
        selected_intervals: dict[str, tuple[Q, Q]] = {}
        if kind == "cluster":
            if set(line) != {"id", "kind", "family", "cluster"}:
                raise ValueError(f"selected[{index}] cluster line must have exactly id, kind, family, cluster")
            family_id = identifier(line["family"], f"selected[{index}].family")
            cluster_id = identifier(line["cluster"], f"selected[{index}].cluster")
            if family_id not in allocation or cluster_id not in allocation[family_id]:
                raise ValueError(f"selected cluster {family_id!r}/{cluster_id!r} does not exist")
            selected_intervals = allocation[family_id][cluster_id]
        elif kind == "diameter":
            if set(line) != {"id", "kind", "sources"}:
                raise ValueError(f"selected[{index}] diameter line must have exactly id, kind, sources")
            source_ids = line["sources"]
            if not isinstance(source_ids, list) or not source_ids:
                raise ValueError(f"selected[{index}].sources must be a nonempty list")
            if len(set(source_ids)) != len(source_ids) or not all(isinstance(x, str) and x in masses for x in source_ids):
                raise ValueError(f"selected[{index}].sources must be distinct known source ids")
            selected_intervals = {source_id: (Q(0), Q(1)) for source_id in source_ids}
        else:
            raise ValueError(f"selected[{index}].kind must be cluster or diameter")
        line_mass = Q(0)
        for source_id, interval in selected_intervals.items():
            intervals[source_id].append(interval)
            interval_records[source_id].append((line_id, interval[0], interval[1]))
            line_mass += masses[source_id] * (interval[1] - interval[0])
        naive_total += line_mass
        contributions.append({"id": line_id, "kind": kind, "mass": qtext(line_mass)})

    per_source: list[dict[str, Any]] = []
    union_total = Q(0)
    for source_id, base_mass in masses.items():
        union_fraction = merge_length(intervals[source_id])
        naive_fraction = sum((right - left for left, right in intervals[source_id]), Q(0))
        union_mass = base_mass * union_fraction
        union_total += union_mass
        per_source.append(
            {
                "id": source_id,
                "base_mass": qtext(base_mass),
                "selected_fibre_union_fraction": qtext(union_fraction),
                "selected_union_mass": qtext(union_mass),
                "naive_selected_mass": qtext(base_mass * naive_fraction),
                "mass_saved_by_single_count": qtext(base_mass * (naive_fraction - union_fraction)),
                "selected_fibre_intervals": [
                    {"line": line_id, "left": qtext(left), "right": qtext(right)}
                    for line_id, left, right in sorted(interval_records[source_id], key=lambda row: (row[1], row[2], row[0]))
                ],
            }
        )

    claim = None
    failures: list[dict[str, str]] = []
    if "claimed_selected_union_mass" in data:
        claim = rational(data["claimed_selected_union_mass"], "claimed_selected_union_mass")
        if claim != union_total:
            failures.append({"reason": "claimed_selected_union_mass_mismatch", "claimed": qtext(claim), "actual": qtext(union_total)})
    accepted = not failures
    total_source_mass = sum(masses.values(), Q(0))
    result = {
        "status": "accepted" if accepted else "rejected",
        "claim_verified": accepted,
        "scope": "Exact finite atomic fibre overlay only. It checks the bookkeeping step Q_j <= P separately and does not certify the geometric witness, thinness, degeneracy, exceptional-set, or level-set hypotheses of Round 321.",
        "source_total_mass_W": qtext(total_source_mass),
        "family_total_masses_W_j": {family_id: qtext(value) for family_id, value in family_mass.items()},
        "sum_family_masses_S": qtext(sum(family_mass.values(), Q(0))),
        "cross_family_budget_required": False,
        "selected_contributions_before_overlay": contributions,
        "naive_selected_mass_with_multiplicity": qtext(naive_total),
        "selected_fibre_union_mass": qtext(union_total),
        "mass_saved_by_counting_each_source_fibre_once": qtext(naive_total - union_total),
        "per_source": per_source,
        "claimed_selected_union_mass": None if claim is None else qtext(claim),
        "failures": failures,
        "not_certified": "A pass is not a proof of Round 321 equation (1), nor a claim that arbitrary maximal-function level-set points have a diameter or thin-cluster witness. It only gives an exact finite realization of the shared-source overlay used after those analytic hypotheses are supplied.",
    }
    return result, 0 if accepted else 1


def read_case(path: Path) -> Any:
    try:
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted, accepted_code = check(read_case(examples / "shared-thin-cluster-mass-accepted.json"))
    rejected, rejected_code = check(read_case(examples / "shared-thin-cluster-mass-rejected-claim.json"))
    try:
        check(read_case(examples / "shared-thin-cluster-mass-invalid-family-load.json"))
    except ValueError as exc:
        invalid_rejected = "exceeds P" in str(exc)
    else:
        invalid_rejected = False
    return {
        "status": "exact-rational-self-test",
        "accepted_exit": accepted_code,
        "rejected_claim_exit": rejected_code,
        "accepted_union_mass": accepted["selected_fibre_union_mass"],
        "accepted_naive_mass": accepted["naive_selected_mass_with_multiplicity"],
        "independent_expected_union_mass": "3",
        "independent_expected_naive_mass": "5",
        "invalid_family_load_rejected": invalid_rejected,
        "all_checks_passed": accepted_code == 0 and rejected_code == 1 and invalid_rejected
        and accepted["selected_fibre_union_mass"] == "3"
        and accepted["naive_selected_mass_with_multiplicity"] == "5",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--input", type=Path, help="finite shared-source overlay JSON")
    mode.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, exit_code = check(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(exit_code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
