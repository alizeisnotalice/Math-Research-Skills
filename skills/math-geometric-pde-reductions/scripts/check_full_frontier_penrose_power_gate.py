#!/usr/bin/env python3
"""Exact finite numerical gate for the Family-260 Riemannian endpoint."""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def rational(value: object, field: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{field} must be an integer or rational string")
    return Fraction(value)


def positive(value: Fraction, field: str) -> Fraction:
    if value <= 0:
        raise ValueError(f"{field} must be positive")
    return value


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def power_gate(mass: Fraction, normalized_area: Fraction, dimension: int) -> tuple[Fraction, Fraction]:
    """Clear the fractional exponent in 2m >= (A/omega)^((n-2)/(n-1))."""
    k = dimension - 1
    d = dimension - 2
    return (2 * mass) ** k, normalized_area**d


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: check_full_frontier_penrose_power_gate.py INPUT.json", file=sys.stderr)
        return 2
    try:
        raw = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        if raw.get("scope") != "family260_full_frontier_penrose_power_gate":
            raise ValueError("scope must be family260_full_frontier_penrose_power_gate")
        dimension = raw["dimension"]
        if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 3:
            raise ValueError("dimension must be an integer at least 3")
        mode = raw.get("mode", "endpoint")
        if mode == "endpoint":
            mass = positive(rational(raw["adm_mass"], "adm_mass"), "adm_mass")
            area = positive(rational(raw["area_over_unit_sphere_area"], "area_over_unit_sphere_area"), "area_over_unit_sphere_area")
            note = "exact numerical endpoint only"
        elif mode == "transfer_necessary":
            source_mass = positive(rational(raw["source_energy"], "source_energy"), "source_energy")
            loss = rational(raw["additive_energy_loss"], "additive_energy_loss")
            if loss < 0:
                raise ValueError("additive_energy_loss must be nonnegative")
            source_area = positive(rational(raw["source_area_over_unit_sphere_area"], "source_area_over_unit_sphere_area"), "source_area_over_unit_sphere_area")
            retention = rational(raw["area_retention"], "area_retention")
            if not 0 < retention <= 1:
                raise ValueError("area_retention must lie in (0, 1]")
            mass = source_mass + loss
            area = retention * source_area
            note = "necessary numerical compatibility of stated transfer bounds with the endpoint"
        else:
            raise ValueError("mode must be endpoint or transfer_necessary")
        left, right = power_gate(mass, area, dimension)
    except (OSError, json.JSONDecodeError, KeyError, ValueError, ZeroDivisionError) as exc:
        print(f"input rejected: {exc}", file=sys.stderr)
        return 2
    result = {
        "cleared_endpoint": "(2m)^(n-1) >= (A/omega_(n-1))^(n-2)",
        "dimension": dimension,
        "effective_area_over_unit_sphere_area": display(area),
        "effective_mass": display(mass),
        "left": display(left),
        "mode": mode,
        "right": display(right),
        "scope": "Family 260 exact numerical gate; geometric hypotheses and deformation claims are caller-supplied",
        "status": "pass" if left >= right else "fail",
        "warning": note,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if left >= right else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
