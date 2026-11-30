#!/usr/bin/env python3
"""Exact F_2 rank gates for the maps delta^a in triangular conversion."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def reject(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def rank_f2(rows: list[list[int]]) -> int:
    rows = [sum(bit << j for j, bit in enumerate(row)) for row in rows]
    pivot = 0
    max_bit = max((row.bit_length() for row in rows), default=0)
    for col in range(max_bit):
        hit = next((i for i in range(pivot, len(rows)) if (rows[i] >> col) & 1), None)
        if hit is None:
            continue
        rows[pivot], rows[hit] = rows[hit], rows[pivot]
        for i in range(len(rows)):
            if i != pivot and ((rows[i] >> col) & 1):
                rows[i] ^= rows[pivot]
        pivot += 1
    return pivot


def parse_entry(entry: object) -> tuple[int, int, list[list[int]]]:
    if not isinstance(entry, dict) or set(entry) != {"degree", "h_dimension", "matrix"}:
        reject("every profile needs exactly degree, h_dimension, matrix")
    degree, h, matrix = entry["degree"], entry["h_dimension"], entry["matrix"]
    if not isinstance(degree, int) or isinstance(degree, bool) or degree < 0:
        reject("degree must be a nonnegative integer")
    if not isinstance(h, int) or isinstance(h, bool) or h < 0:
        reject("h_dimension must be a nonnegative integer")
    if not isinstance(matrix, list) or not all(isinstance(row, list) and len(row) == 2 * h for row in matrix):
        reject("matrix must have 2*h_dimension columns")
    if not all(bit in (0, 1) and isinstance(bit, int) and not isinstance(bit, bool) for row in matrix for bit in row):
        reject("matrix entries must be 0 or 1")
    return degree, h, matrix


def main(path: str) -> None:
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, json.JSONDecodeError) as exc:
        reject(f"invalid JSON: {exc}")
    if not isinstance(data, dict) or set(data) != {"field", "profiles"} or data["field"] != "F2":
        reject('need exactly field="F2" and profiles')
    if not isinstance(data["profiles"], list) or not data["profiles"]:
        reject("profiles must be a nonempty list")
    parsed = [parse_entry(entry) for entry in data["profiles"]]
    degrees = [degree for degree, _, _ in parsed]
    if len(set(degrees)) != len(degrees) or sorted(degrees) != list(range(max(degrees) + 1)):
        reject("profiles must contain each degree 0 through a maximum exactly once")
    certificates = []
    for degree, h, matrix in parsed:
        r = rank_f2(matrix)
        domain, codomain = 2 * h, len(matrix)
        if degree == 0:
            if r != codomain or domain - r <= 0:
                reject("degree 0 must be surjective with nonzero kernel")
            verdict = "surjective_with_nonzero_kernel"
        else:
            if domain != codomain or r != domain:
                reject(f"degree {degree} must be an isomorphism")
            verdict = "isomorphism"
        certificates.append({"degree": degree, "domain_dimension": domain, "codomain_dimension": codomain, "rank_over_F2": r, "verdict": verdict})
    top = max(degrees)
    output = {
        "ok": True,
        "source_proposition": "Auslander--Reiten counterexample, Proposition 3.1",
        "field": "F2",
        "profiles": certificates,
        "verified_positive_degrees": list(range(1, top + 1)),
        "finite_scope": f"The Proposition 3.1 delta-gates are checked only through degree {top}.",
        "not_certified": "This finite matrix check does not supply the symmetric algebra, bimodule side-projectivity, stable maps, or the all-positive-degree hypothesis; it therefore proves no global Ext vanishing.",
    }
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check_ar_triangular_profile_f2.py INSTANCE.json", file=sys.stderr)
        raise SystemExit(2)
    main(sys.argv[1])
