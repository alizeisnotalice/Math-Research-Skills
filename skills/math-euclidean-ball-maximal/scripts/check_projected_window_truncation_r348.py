#!/usr/bin/env python3
"""Exact finite R348 projected-window/truncation checks on one hyperplane.

This is a bounded certificate for one rational base point.  It does not
integrate bases, prove the R348 theorem, or estimate the remaining windows.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from typing import Any


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an exact rational, not a float")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not an exact rational") from error


def show(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def root_square_dyadic(mass: Q, tau: Q, dimension: int, bits: int) -> tuple[Q, Q]:
    """Enclose (mass/tau)^(2/dimension) by adjacent dyadics, exactly."""
    scale = 1 << bits
    left = mass.numerator * tau.denominator
    right = mass.denominator * tau.numerator
    # k/scale <= (mass/tau)^(2/n) iff k^n right^2 <= left^2 scale^n.
    target = left * left * pow(scale, dimension)
    divisor = right * right
    lo, hi = 0, 1
    while pow(hi, dimension) * divisor <= target:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if pow(mid, dimension) * divisor <= target:
            lo = mid
        else:
            hi = mid
    lower = Q(lo, scale)
    exact = pow(lo, dimension) * divisor == target
    return lower, lower if exact else Q(lo + 1, scale)


def sqrt_dyadic(value: Q, bits: int) -> tuple[Q, Q]:
    """Enclose sqrt(value) with dyadic endpoints using integer arithmetic."""
    if value <= 0:
        return Q(0), Q(0)
    scale = 1 << bits
    floor_square = (value.numerator * scale * scale) // value.denominator
    lo = isqrt(floor_square)
    lower = Q(lo, scale)
    exact = lo * lo * value.denominator == value.numerator * scale * scale
    return lower, lower if exact else Q(lo + 1, scale)


def read(data: Any) -> tuple[int, Q, Q, int, list[dict[str, Any]], bool, dict[str, Any]]:
    allowed = {"mode", "dimension", "tau", "L", "dyadic_bits", "atoms", "require_nonempty_active", "expect"}
    if not isinstance(data, dict) or data.get("mode") != "projected-window-truncation-r348":
        raise ValueError("mode must be projected-window-truncation-r348")
    if set(data) - allowed:
        raise ValueError("input contains an unknown field")
    dimension = data.get("dimension")
    if type(dimension) is not int or dimension < 2:
        raise ValueError("dimension must be an integer at least 2")
    tau, factor = rational(data.get("tau"), "tau"), rational(data.get("L"), "L")
    if tau <= 0 or factor <= 1:
        raise ValueError("require tau>0 and L>1")
    bits = data.get("dyadic_bits", 48)
    if type(bits) is not int or not 4 <= bits <= 256:
        raise ValueError("dyadic_bits must be an integer in [4,256]")
    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms: list[dict[str, Any]] = []
    ids: set[str] = set()
    for index, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict) or set(raw) != {"id", "mass", "squared_horizontal_distance"}:
            raise ValueError(f"atoms[{index}] must have exactly id, mass, squared_horizontal_distance")
        atom_id = raw["id"]
        if not isinstance(atom_id, str) or not atom_id or atom_id in ids:
            raise ValueError(f"atoms[{index}].id must be nonempty and unique")
        mass = rational(raw["mass"], f"atoms[{index}].mass")
        distance = rational(raw["squared_horizontal_distance"], f"atoms[{index}].squared_horizontal_distance")
        if mass <= 0 or distance < 0:
            raise ValueError(f"atoms[{index}] requires positive mass and nonnegative squared distance")
        ids.add(atom_id)
        atoms.append({"id": atom_id, "mass": mass, "distance": distance})
    nonempty = data.get("require_nonempty_active", False)
    if type(nonempty) is not bool:
        raise ValueError("require_nonempty_active must be boolean")
    expect = data.get("expect", {})
    if not isinstance(expect, dict) or set(expect) - {"active_prefix_count", "retained_prefix_count", "pruned_prefix_count"}:
        raise ValueError("expect has an unknown field")
    for key, value in expect.items():
        if type(value) is not int or value < 0:
            raise ValueError(f"expect.{key} must be a nonnegative integer")
    return dimension, tau, factor, bits, atoms, nonempty, expect


def certify(data: Any) -> tuple[dict[str, Any], int]:
    dimension, tau, factor, bits, atoms, require_nonempty, expect = read(data)
    atoms.sort(key=lambda atom: (atom["distance"], atom["id"]))
    groups: list[tuple[Q, list[dict[str, Any]]]] = []
    for atom in atoms:
        if not groups or groups[-1][0] != atom["distance"]:
            groups.append((atom["distance"], [atom]))
        else:
            groups[-1][1].append(atom)
    prefixes: list[dict[str, Any]] = []
    mass = Q(0)
    all_ids: list[str] = []
    for number, (distance, group) in enumerate(groups, start=1):
        mass += sum((atom["mass"] for atom in group), Q(0))
        all_ids.extend(atom["id"] for atom in group)
        # d^(2n)<(w/tau)^2, with d^2 supplied as ``distance``.
        active = pow(distance, dimension) * tau * tau < mass * mass
        t2_lo, t2_hi = root_square_dyadic(mass, tau, dimension, bits)
        h_lo, _ = sqrt_dyadic(max(Q(0), t2_lo - distance), bits)
        _, h_hi = sqrt_dyadic(max(Q(0), t2_hi - distance), bits)
        prefixes.append({"prefix": number, "furthest_squared_distance": show(distance), "new_atom_ids": [atom["id"] for atom in group],
                         "captured_atom_ids": all_ids[:], "captured_mass": show(mass), "active_strictly": active,
                         "t_squared_dyadic_enclosure": {"lower": show(t2_lo), "upper": show(t2_hi)},
                         "slice_height_dyadic_enclosure": {"lower": show(h_lo), "upper": show(h_hi)}})
    active = [entry for entry in prefixes if entry["active_strictly"]]
    w_star = max((rational(entry["captured_mass"], "captured_mass") for entry in active), default=Q(0))
    l_power = factor ** dimension
    for entry in prefixes:
        prefix_mass = rational(entry["captured_mass"], "captured_mass")
        entry["retained_after_L_trimming"] = bool(entry["active_strictly"] and prefix_mass * l_power > w_star)
    retained = [entry for entry in active if entry["retained_after_L_trimming"]]
    pruned = [entry for entry in active if not entry["retained_after_L_trimming"]]
    counts = {"prefixes": len(prefixes), "active_prefixes": len(active), "retained_prefixes": len(retained), "pruned_active_prefixes": len(pruned)}
    result: dict[str, Any] = {"status": "accepted", "claim_verified": True,
        "scope": "One fixed rational base point and finite atoms supported on one hyperplane. The exact prefix reduction, strict activity gate, L-trimming gate, and dyadic slice-height enclosures are checked. This does not integrate over bases, prove the R348 global loss inequality, control the retained-window multiplicity, or prove any Euclidean-ball weak-type bound.",
        "dimension": dimension, "tau": show(tau), "L": show(factor), "dyadic_bits": bits, "prefix_reduction": "At a fixed furthest squared distance, the whole distance prefix has at least the mass of every subset and therefore dominates its strict activity and retention tests.",
        "max_active_mass_w_star": show(w_star), "prefixes": prefixes, "counts": counts}
    failures: list[str] = []
    if require_nonempty and not active:
        failures.append("no strict active prefix: equality at the capture/root boundary is excluded")
    aliases = {"active_prefix_count": "active_prefixes", "retained_prefix_count": "retained_prefixes", "pruned_prefix_count": "pruned_active_prefixes"}
    for key, wanted in expect.items():
        if counts[aliases[key]] != wanted:
            failures.append(f"expect.{key}={wanted}, found {counts[aliases[key]]}")
    if failures:
        result.update(status="rejected", claim_verified=False, failures=failures)
        return result, 1
    return result, 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        result, code = certify(data)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "invalid-input", "claim_verified": False, "error": str(error)}, indent=2, sort_keys=True))
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
