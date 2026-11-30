#!/usr/bin/env python3
"""Audit whether an exact finite lifted plan has the graph form J(pi)."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from typing import Any


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not an exact rational") from error


def probability(values: Any, label: str) -> list[Fraction]:
    if not isinstance(values, list) or not values:
        raise ValueError(f"{label} must be a nonempty probability vector")
    result = [rational(value, f"{label}[{index}]") for index, value in enumerate(values)]
    if any(value < 0 for value in result) or sum(result) != 1:
        raise ValueError(f"{label} must be a nonnegative probability vector")
    return result


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def audit(data: object) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    required = {"source_weights", "target_weights", "lifted_atoms", "claim_ordinary_reconstruction"}
    if set(data) != required:
        raise ValueError(f"input must contain exactly {sorted(required)}")
    source = probability(data["source_weights"], "source_weights")
    target = probability(data["target_weights"], "target_weights")
    raw_atoms = data["lifted_atoms"]
    claimed = data["claim_ordinary_reconstruction"]
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("lifted_atoms must be a nonempty list")
    if type(claimed) is not bool:
        raise ValueError("claim_ordinary_reconstruction must be Boolean")

    atoms: dict[tuple[int, tuple[Fraction, ...]], Fraction] = {}
    plan = [[Fraction() for _ in target] for _ in source]
    source_mass = [Fraction() for _ in source]
    for atom_index, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict) or set(raw) != {"source", "mass", "law"}:
            raise ValueError("each lifted atom must have source, mass, and law")
        point = raw["source"]
        if type(point) is not int or point < 0 or point >= len(source):
            raise ValueError(f"lifted_atoms[{atom_index}].source is outside source support")
        mass = rational(raw["mass"], f"lifted_atoms[{atom_index}].mass")
        if mass <= 0:
            raise ValueError("every listed lifted atom must have positive mass")
        law = tuple(probability(raw["law"], f"lifted_atoms[{atom_index}].law"))
        if len(law) != len(target):
            raise ValueError("every lifted law must have target support length")
        key = point, law
        atoms[key] = atoms.get(key, Fraction()) + mass
        source_mass[point] += mass
        for target_index, value in enumerate(law):
            plan[point][target_index] += mass * value
    if source_mass != source:
        raise ValueError("the first marginal of the lifted plan is not source_weights")
    barycentre = [sum(plan[source_index][target_index] for source_index in range(len(source)))
                  for target_index in range(len(target))]
    if barycentre != target:
        raise ValueError("the intensity of the lifted plan is not target_weights")

    fibres = []
    reconstructible = True
    for source_index, mass in enumerate(source):
        laws = [(law, atom_mass) for (point, law), atom_mass in atoms.items() if point == source_index]
        conditional = tuple(value / mass for value in plan[source_index]) if mass else tuple()
        graph_fibre = not mass or (len(laws) == 1 and laws[0][1] == mass and laws[0][0] == conditional)
        reconstructible = reconstructible and graph_fibre
        fibres.append({
            "source": source_index,
            "source_mass": show(mass),
            "barycentric_conditional_law": [show(value) for value in conditional],
            "distinct_lifted_laws": [
                {"law": [show(value) for value in law], "mass": show(atom_mass)}
                for law, atom_mass in sorted(laws)
            ],
            "is_graph_fibre": graph_fibre,
        })
    return {
        "certificate_kind": "finite lifted transport-plan graph audit",
        "ordinary_coupling_from_barycentre": [[show(value) for value in row] for row in plan],
        "intensity": [show(value) for value in barycentre],
        "fibres": fibres,
        "ordinary_reconstruction": reconstructible,
        "claim_ordinary_reconstruction": claimed,
        "claim_verified": reconstructible == claimed,
        "boundary": (
            "This checks only whether the displayed lifted plan is J(pi) under equation (2.17). "
            "A valid lifted plan may fail this graph condition. No cost, duality, or optimality claim is checked."
        ),
    }


def self_test() -> dict[str, int]:
    laws = (("1", "0"), ("1/2", "1/2"), ("0", "1"))
    checked = 0
    for first in range(3):
        for second in range(first, 3):
            data = {
                "source_weights": ["1"],
                "target_weights": [str((Fraction(laws[first][0]) + Fraction(laws[second][0])) / 2),
                                   str((Fraction(laws[first][1]) + Fraction(laws[second][1])) / 2)],
                "lifted_atoms": [
                    {"source": 0, "mass": "1/2", "law": list(laws[first])},
                    {"source": 0, "mass": "1/2", "law": list(laws[second])},
                ],
                "claim_ordinary_reconstruction": first == second,
            }
            assert audit(data)["claim_verified"]
            checked += 1
    zero_source = {
        "source_weights": ["1", "0"],
        "target_weights": ["1", "0"],
        "lifted_atoms": [{"source": 0, "mass": "1", "law": ["1", "0"]}],
        "claim_ordinary_reconstruction": True,
    }
    assert audit(zero_source)["claim_verified"]
    return {"one_source_two_atom_lifts_checked": checked, "zero_mass_source_fibres_checked": 1}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if bool(args.input) == args.self_test:
        parser.error("supply one JSON input or --self-test")
    try:
        result = self_test() if args.self_test else audit(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if args.self_test or result["claim_verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
