#!/usr/bin/env python3
"""Certify the finite two-through-arc postcondition used in FK occupation coupling."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def pairs(value: object, name: str) -> list[tuple[str, str]]:
    if not isinstance(value, list):
        raise ValueError(f"{name} must be a list of two-element lists")
    result: list[tuple[str, str]] = []
    for item in value:
        if not isinstance(item, list) or len(item) != 2 or not all(isinstance(x, str) for x in item):
            raise ValueError(f"each {name} entry must be a two-element list of strings")
        if item[0] == item[1]:
            raise ValueError(f"{name} cannot pair a port with itself")
        result.append((item[0], item[1]))
    return result


def matching(pair_list: list[tuple[str, str]], ports: set[str], name: str) -> dict[str, str]:
    mate: dict[str, str] = {}
    for left, right in pair_list:
        if left not in ports or right not in ports:
            raise ValueError(f"{name} uses a port outside its declared rim set")
        if left in mate or right in mate:
            raise ValueError(f"{name} is not a matching")
        mate[left] = right
        mate[right] = left
    if set(mate) != ports:
        raise ValueError(f"{name} does not cover every declared port")
    return mate


def read_ports(value: object, name: str) -> set[str]:
    if not isinstance(value, list) or not value or not all(isinstance(x, str) and x for x in value):
        raise ValueError(f"{name} must be a nonempty list of nonempty strings")
    ports = set(value)
    if len(ports) != len(value):
        raise ValueError(f"{name} contains duplicate ports")
    return ports


def start_ports(value: object, name: str, transmitted: set[str]) -> set[str]:
    if not isinstance(value, dict) or set(value) != {"primal_port", "dual_port"}:
        raise ValueError(f"{name} must have exactly primal_port and dual_port")
    selected = {value["primal_port"], value["dual_port"]}
    if not all(isinstance(port, str) for port in selected) or len(selected) != 2:
        raise ValueError(f"{name} must name two distinct string ports")
    if selected != transmitted:
        raise ValueError(f"{name} does not contact both transmitted color regions")
    return selected


def outer_partner(first_outer: str, band: dict[str, str], interior: dict[str, str], inner: set[str]) -> str:
    current = first_outer
    use_band = True
    seen: set[tuple[str, bool]] = set()
    while True:
        state = (current, use_band)
        if state in seen:
            raise ValueError("pairing composition has an unexpected cycle")
        seen.add(state)
        current = band[current] if use_band else interior[current]
        use_band = not use_band
        if current not in inner and not use_band:
            return current


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("input must be an object")
        inner = read_ports(data.get("inner_ports"), "inner_ports")
        outer = read_ports(data.get("outer_ports"), "outer_ports")
        if inner & outer:
            raise ValueError("inner_ports and outer_ports must be disjoint")
        band = matching(pairs(data.get("band_pairs"), "band_pairs"), inner | outer, "band_pairs")
        cross = sorted((port, band[port]) for port in inner if band[port] in outer)
        if len(cross) != 2:
            print(json.dumps({"status": "rejected", "reason": "expected exactly two inner-to-outer through arcs", "through_arc_count": len(cross)}, indent=2, sort_keys=True))
            return 1
        transmitted = {port for port, _ in cross}
        segment = start_ports(data.get("segment_start"), "segment_start", transmitted)
        disk = start_ports(data.get("disk_start"), "disk_start", transmitted)
        completions = data.get("inner_completions")
        if not isinstance(completions, list) or not completions:
            raise ValueError("inner_completions must be a nonempty list of matchings")
        outer_ends = sorted(outer_port for _, outer_port in cross)
        outcomes: list[list[str]] = []
        for number, completion in enumerate(completions, 1):
            inside = matching(pairs(completion, f"inner_completions[{number}]"), inner, f"inner_completions[{number}]")
            partner = outer_partner(outer_ends[0], band, inside, inner)
            if partner != outer_ends[1]:
                raise ValueError("two-through band did not force the two outer ends to pair")
            outcomes.append([outer_ends[0], partner])
        certificate = {
            "status": "passed",
            "through_arc_count": 2,
            "transmitted_inner_ports": sorted(transmitted),
            "forced_outer_pair": outer_ends,
            "checked_inner_completions": len(completions),
            "completion_outcomes": outcomes,
            "segment_contacts": sorted(segment),
            "disk_contacts": sorted(disk),
            "occupation_transfer": "The two starts contact the same primal and dual transmitted regions; conditional on the source coupling success and its common exterior law, an exterior distinguished-strand selector therefore has the same hit verdict.",
            "boundary": "This is only the finite pairing postcondition. It neither constructs a positive-probability FK reference band nor proves collar localization, conditional redraw, stopping-time opportunities, the power coupling error, or an SLE occupation limit."
        }
        print(json.dumps(certificate, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
