#!/usr/bin/env python3
"""Exact finite endpoint gate for two documented solenoidal-flow interfaces.

This program deliberately verifies only rational affine endpoint data.  It does
not construct a velocity field or prove any PDE statement.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def q(value: Any) -> Fraction:
    return Fraction(str(value))


def rect(value: Any, label: str) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    if not isinstance(value, list) or len(value) != 2 or any(not isinstance(x, list) or len(x) != 2 for x in value):
        raise ValueError(f"{label} must be [[xmin,xmax],[ymin,ymax]]")
    x0, x1 = (q(x) for x in value[0])
    y0, y1 = (q(x) for x in value[1])
    if not x0 < x1 or not y0 < y1:
        raise ValueError(f"{label} must be nondegenerate")
    return x0, x1, y0, y1


def separated(a: tuple[Fraction, Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction, Fraction]) -> bool:
    return a[1] < b[0] or b[1] < a[0] or a[3] < b[2] or b[3] < a[2]


def check_family(rectangles: list[tuple[Fraction, Fraction, Fraction, Fraction]], label: str) -> None:
    for i, first in enumerate(rectangles):
        for j in range(i):
            if not separated(rectangles[j], first):
                raise ValueError(f"{label}[{j}] and {label}[{i}] lack a positive separation gap")


def endpoint(source: tuple[Fraction, Fraction, Fraction, Fraction], scale: tuple[Fraction, Fraction], translation: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    x0, x1, y0, y1 = source
    a, b = scale
    tx, ty = translation
    return a * x0 + tx, a * x1 + tx, b * y0 + ty, b * y1 + ty


def pair(value: Any, label: str) -> tuple[Fraction, Fraction]:
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{label} must have two entries")
    return q(value[0]), q(value[1])


def run(mode: str, document: dict[str, Any]) -> dict[str, Any]:
    if mode not in {"reciprocal_planar", "sheet_normal"}:
        raise ValueError("mode must be reciprocal_planar or sheet_normal")
    sources = [rect(x, f"sources[{i}]") for i, x in enumerate(document.get("sources", []))]
    targets = [rect(x, f"targets[{i}]") for i, x in enumerate(document.get("targets", []))]
    instructions = document.get("instructions")
    if not sources or not targets or not isinstance(instructions, list) or not instructions:
        raise ValueError("sources, targets, and a nonempty instructions list are required")
    check_family(sources, "sources")
    check_family(targets, "targets")
    rows = []
    for i, item in enumerate(instructions):
        if not isinstance(item, dict):
            raise ValueError(f"instructions[{i}] must be an object")
        si, ti = item.get("source"), item.get("target")
        if not isinstance(si, int) or not isinstance(ti, int) or not (0 <= si < len(sources) and 0 <= ti < len(targets)):
            raise ValueError(f"instructions[{i}] has an invalid source or target index")
        scale = pair(item.get("scale"), f"instructions[{i}].scale")
        translation = pair(item.get("translation"), f"instructions[{i}].translation")
        if not scale[0] > 0 or not scale[1] > 0:
            raise ValueError(f"instructions[{i}] needs positive diagonal scales")
        if endpoint(sources[si], scale, translation) != targets[ti]:
            raise ValueError(f"instructions[{i}] does not map its source rectangle exactly to its target rectangle")
        area = scale[0] * scale[1]
        row: dict[str, str | int] = {"instruction": i, "planar_area_multiplier": str(area)}
        if mode == "reciprocal_planar":
            if area != 1:
                raise ValueError(f"instructions[{i}] is not reciprocal: planar scale product is {area}, not 1")
        else:
            normal = q(item.get("normal_scale"))
            if normal != 1 / area:
                raise ValueError(f"instructions[{i}] normal_scale must equal reciprocal planar area {1 / area}")
            row["normal_scale"] = str(normal)
            row["three_dimensional_determinant"] = str(area * normal)
        rows.append(row)
    return {"status": "accepted", "mode": mode, "instructions": rows,
            "boundary": "Exact endpoint and determinant bookkeeping only; no smooth flow, collars, or PDE conclusion."}


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(f"usage: {argv[0]} MODE INPUT.json", file=sys.stderr)
        return 2
    try:
        document = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
        print(json.dumps(run(argv[1], document), indent=2, sort_keys=True))
    except (OSError, json.JSONDecodeError, ValueError, ZeroDivisionError) as exc:
        print(f"rejected: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
