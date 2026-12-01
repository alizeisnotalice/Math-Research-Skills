#!/usr/bin/env python3
"""Exact finite verifier for the Neumann split and min-gluing certificate.

All scalar inputs are parsed as fractions.Fraction, so no floating-point
calculation is used.  See references/discrete-neumann-boundary-gluing.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path
from typing import Any


class CertificateError(ValueError):
    """The supplied finite certificate does not meet its stated contract."""


def rational(value: Any, label: str) -> Fraction:
    if not isinstance(value, str):
        raise CertificateError(f"{label} must be a rational string, got {value!r}")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{label} is not a rational: {value!r}") from exc


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def required_rational_map(raw: Any, keys: set[str], label: str) -> dict[str, Fraction]:
    if not isinstance(raw, dict):
        raise CertificateError(f"{label} must be an object")
    actual = set(raw)
    if actual != keys:
        raise CertificateError(
            f"{label} keys must be exactly {sorted(keys)}, got {sorted(actual)}"
        )
    return {key: rational(raw[key], f"{label}[{key!r}]") for key in keys}


def interior_components(interior: set[str], neighbours: dict[str, set[str]]) -> list[list[str]]:
    unseen = set(interior)
    components: list[list[str]] = []
    while unseen:
        start = min(unseen)
        queue: deque[str] = deque([start])
        unseen.remove(start)
        component: list[str] = []
        while queue:
            x = queue.popleft()
            component.append(x)
            for z in neighbours[x] & interior:
                if z in unseen:
                    unseen.remove(z)
                    queue.append(z)
        components.append(sorted(component))
    return sorted(components, key=lambda component: component[0])


def check_instance(raw: Any) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise CertificateError("top-level JSON value must be an object")
    required = {"vertices", "interior", "edges", "f", "g", "u"}
    missing = required - set(raw)
    if missing:
        raise CertificateError(f"missing required fields: {sorted(missing)}")
    if not isinstance(raw["vertices"], list) or not all(
        isinstance(vertex, str) for vertex in raw["vertices"]
    ):
        raise CertificateError("vertices must be a list of strings")
    vertices = raw["vertices"]
    if not vertices or len(set(vertices)) != len(vertices):
        raise CertificateError("vertices must be a nonempty list without duplicates")
    vertex_set = set(vertices)
    if not isinstance(raw["interior"], list) or not all(
        isinstance(vertex, str) for vertex in raw["interior"]
    ):
        raise CertificateError("interior must be a list of strings")
    interior = set(raw["interior"])
    if not interior or len(interior) != len(raw["interior"]) or not interior <= vertex_set:
        raise CertificateError("interior must be a nonempty duplicate-free subset of vertices")
    if not isinstance(raw["edges"], list):
        raise CertificateError("edges must be a list")

    neighbours: dict[str, set[str]] = {vertex: set() for vertex in vertices}
    lengths: dict[frozenset[str], Fraction] = {}
    for index, edge in enumerate(raw["edges"]):
        if not isinstance(edge, dict) or set(edge) != {"x", "y", "A"}:
            raise CertificateError(f"edge {index} must have exactly x, y, A")
        x, y = edge["x"], edge["y"]
        if not isinstance(x, str) or not isinstance(y, str) or x not in vertex_set or y not in vertex_set:
            raise CertificateError(f"edge {index} has an unknown endpoint")
        if x == y:
            raise CertificateError(f"edge {index} is a loop; graph must be simple")
        key = frozenset((x, y))
        if key in lengths:
            raise CertificateError(f"edge {index} repeats undirected edge {sorted(key)}")
        length = rational(edge["A"], f"edge {index}.A")
        if length <= 0:
            raise CertificateError(f"edge {index}.A must be positive")
        lengths[key] = length
        neighbours[x].add(y)
        neighbours[y].add(x)

    boundary = {
        y for x in interior for y in neighbours[x] if y not in interior
    }
    f = required_rational_map(raw["f"], interior, "f")
    u = required_rational_map(raw["u"], interior, "u")
    g = required_rational_map(raw["g"], boundary, "g")
    components = interior_components(interior, neighbours)

    boundary_edges = [
        (x, y, lengths[frozenset((x, y))])
        for x in sorted(interior)
        for y in sorted(neighbours[x] - interior)
    ]
    component_report: list[dict[str, Any]] = []
    for component in components:
        component_set = set(component)
        source = sum((f[x] for x in component), Fraction())
        flux = sum(
            (g[y] for x, y, _ in boundary_edges if x in component_set), Fraction()
        )
        component_report.append(
            {
                "vertices": component,
                "source": fraction_text(source),
                "boundary_flux": fraction_text(flux),
            }
        )
        if source != flux:
            raise CertificateError(
                "component compatibility failed for "
                f"{component}: sum f={fraction_text(source)} != "
                f"incident sum g={fraction_text(flux)}"
            )

    laplacian: dict[str, Fraction] = {}
    for x in sorted(interior):
        laplacian[x] = sum(
            ((u[z] - u[x]) / lengths[frozenset((x, z))] for z in neighbours[x] & interior),
            Fraction(),
        )
        required_value = f[x] - sum(
            (g[y] for y in neighbours[x] - interior), Fraction()
        )
        if laplacian[x] != required_value:
            raise CertificateError(
                f"Neumann split failed at {x}: internal Laplacian "
                f"{fraction_text(laplacian[x])} != f - incident g "
                f"{fraction_text(required_value)}"
            )

    glued: dict[str, Fraction] = {}
    contacts: list[tuple[str, str]] = []
    for y in sorted(boundary):
        candidates = [
            (u[x] + length * g[y], x, length)
            for x, neighbour, length in boundary_edges
            if neighbour == y
        ]
        glued[y] = min(value for value, _, _ in candidates)
        y_contacts = []
        for candidate, x, length in candidates:
            normal_difference = (glued[y] - u[x]) / length
            if normal_difference > g[y]:
                raise CertificateError(
                    f"upper boundary inequality failed on {x}--{y}: "
                    f"{fraction_text(normal_difference)} > {fraction_text(g[y])}"
                )
            if normal_difference == g[y]:
                y_contacts.append(x)
                contacts.append((x, y))
        if not y_contacts:
            raise CertificateError(f"no genuine contact produced at outer neighbour {y}")

    expected = raw.get("expected")
    if expected is not None:
        if not isinstance(expected, dict):
            raise CertificateError("expected must be an object when supplied")
        if "glued" in expected:
            expected_glued = required_rational_map(expected["glued"], boundary, "expected.glued")
            if expected_glued != glued:
                raise CertificateError(
                    f"expected glued values {expected_glued} do not match {glued}"
                )
        if "contacts" in expected:
            if not isinstance(expected["contacts"], list):
                raise CertificateError("expected.contacts must be a list")
            expected_contacts = sorted(
                tuple(pair) for pair in expected["contacts"]
                if isinstance(pair, list) and len(pair) == 2 and all(isinstance(x, str) for x in pair)
            )
            if len(expected_contacts) != len(expected["contacts"]):
                raise CertificateError("expected.contacts entries must be two-string lists")
            if expected_contacts != sorted(contacts):
                raise CertificateError(
                    f"expected contacts {expected_contacts} do not match {sorted(contacts)}"
                )

    return {
        "status": "ok",
        "components": component_report,
        "internal_laplacian": {x: fraction_text(laplacian[x]) for x in sorted(laplacian)},
        "glued": {y: fraction_text(glued[y]) for y in sorted(glued)},
        "contacts": [[x, y] for x, y in sorted(contacts)],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, help="path to certificate JSON")
    parser.add_argument(
        "--expect-reject", action="store_true", help="succeed only when the certificate is rejected"
    )
    args = parser.parse_args()
    try:
        raw = json.loads(args.certificate.read_text(encoding="utf-8"))
        report = check_instance(raw)
    except (OSError, json.JSONDecodeError, CertificateError) as exc:
        if args.expect_reject:
            print(f"rejected as expected: {exc}")
            return 0
        print(f"rejected: {exc}", file=sys.stderr)
        return 1
    if args.expect_reject:
        print("unexpected acceptance", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
