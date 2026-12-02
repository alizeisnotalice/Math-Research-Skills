#!/usr/bin/env python3
"""Validate exact signed capture/exclusion ball-envelope certificates."""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import re
import sys

RATIONAL = re.compile(r"[+-]?\d+(?:/\d+)?\Z")


def number(value, label):
    if not isinstance(value, str) or not RATIONAL.fullmatch(value):
        raise ValueError(f"{label} must be an integer or a/b string")
    try:
        return Q(value)
    except ZeroDivisionError as error:
        raise ValueError(f"{label} has zero denominator") from error


def show(value):
    return str(value.numerator) if value.denominator == 1 else str(value)


def vector(value, dimension, label):
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{label} must have {dimension} rational coordinates")
    return tuple(number(entry, f"{label}[{index}]") for index, entry in enumerate(value))


def dot(left, right):
    return sum((a * b for a, b in zip(left, right, strict=True)), Q())


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def squared_norm(value):
    return dot(value, value)


def rank(matrix):
    rows = [list(row) for row in matrix if any(row)]
    columns = len(rows[0]) if rows else 0
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        divisor = rows[pivot_row][column]
        rows[pivot_row] = [entry / divisor for entry in rows[pivot_row]]
        for i, row in enumerate(rows):
            if i != pivot_row and row[column]:
                factor = row[column]
                rows[i] = [entry - factor * basis for entry, basis in zip(row, rows[pivot_row], strict=True)]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def parse_constraint(raw, label, dimension):
    if not isinstance(raw, dict) or set(raw) != {"id", "center", "radius_squared"}:
        raise ValueError(f"{label} needs exactly id, center, radius_squared")
    if not isinstance(raw["id"], str) or not raw["id"]:
        raise ValueError(f"{label}.id must be nonempty")
    center = vector(raw["center"], dimension, f"{label}.center")
    radius_squared = number(raw["radius_squared"], f"{label}.radius_squared")
    if radius_squared < 0:
        raise ValueError(f"{label}.radius_squared must be nonnegative")
    return raw["id"], center, radius_squared


def parse(payload):
    required = {"dimension", "captures", "exclusions", "dual", "claim"}
    optional = {"primal"}
    if not isinstance(payload, dict) or not required <= set(payload) <= required | optional:
        raise ValueError("input must contain dimension, captures, exclusions, dual, claim, and optional primal")
    dimension = payload["dimension"]
    if type(dimension) is not int or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    captures = payload["captures"]
    exclusions = payload["exclusions"]
    if not isinstance(captures, list) or not captures:
        raise ValueError("at least one capture constraint is required")
    if not isinstance(exclusions, list):
        raise ValueError("exclusions must be a list")
    captures = [parse_constraint(item, f"captures[{index}]", dimension)
                for index, item in enumerate(captures)]
    exclusions = [parse_constraint(item, f"exclusions[{index}]", dimension)
                  for index, item in enumerate(exclusions)]
    identifiers = [item[0] for item in captures + exclusions]
    if len(set(identifiers)) != len(identifiers):
        raise ValueError("constraint ids must be globally distinct")
    dual = payload["dual"]
    if not isinstance(dual, dict) or set(dual) != {"capture_multipliers", "exclusion_multipliers"}:
        raise ValueError("dual needs capture_multipliers and exclusion_multipliers")
    alpha = [number(value, f"dual.capture_multipliers[{index}]")
             for index, value in enumerate(dual["capture_multipliers"])]
    beta = [number(value, f"dual.exclusion_multipliers[{index}]")
            for index, value in enumerate(dual["exclusion_multipliers"])]
    if len(alpha) != len(captures) or len(beta) != len(exclusions):
        raise ValueError("dual multiplier lengths must match the constraint lists")
    if any(value < 0 for value in alpha + beta) or sum(alpha, Q()) - sum(beta, Q()) != 1:
        raise ValueError("multipliers must be nonnegative and sum(alpha)-sum(beta) must equal one")
    claim = payload["claim"]
    if claim not in {"envelope", "empty"}:
        raise ValueError("claim must be envelope or empty")
    primal = payload.get("primal")
    if claim == "envelope":
        if not isinstance(primal, dict) or set(primal) != {"u", "z"}:
            raise ValueError("an envelope claim needs primal u and z")
        primal = vector(primal["u"], dimension, "primal.u"), number(primal["z"], "primal.z")
    elif primal is not None:
        raise ValueError("an empty claim cannot include a primal witness")
    return dimension, captures, exclusions, alpha, beta, claim, primal


def certificate(payload):
    dimension, captures, exclusions, alpha, beta, claim, primal = parse(payload)
    center = tuple(
        sum((weight * point[axis] for weight, (_, point, _) in zip(alpha, captures, strict=True)), Q())
        - sum((weight * point[axis] for weight, (_, point, _) in zip(beta, exclusions, strict=True)), Q())
        for axis in range(dimension)
    )
    constant = (
        sum((weight * (radius - squared_norm(point))
             for weight, (_, point, radius) in zip(alpha, captures, strict=True)), Q())
        + sum((weight * (squared_norm(point) - radius)
               for weight, (_, point, radius) in zip(beta, exclusions, strict=True)), Q())
    )
    D = constant + squared_norm(center)
    rows = [("capture", *row, weight) for row, weight in zip(captures, alpha, strict=True)]
    rows += [("exclusion", *row, weight) for row, weight in zip(exclusions, beta, strict=True)]
    all_centers = [point for _, _, point, _, _ in rows]
    affine_rank = rank([subtract(point, all_centers[0]) for point in all_centers[1:]])
    if claim == "empty":
        if D >= 0:
            raise ValueError("an empty certificate requires D < 0")
        return {
            "status": "empty-certified", "dimension": dimension, "affine_rank": affine_rank,
            "dual_center": [show(value) for value in center],
            "envelope_radius_squared_D": show(D),
            "scope": "The dual envelope has negative squared radius, so the capture/exclusion intersection is empty.",
        }
    u, z = primal
    feasibility = []
    for kind, identifier, point, radius, weight in rows:
        if kind == "capture":
            lhs, rhs = z - 2 * dot(point, u), radius - squared_norm(point)
        else:
            lhs, rhs = 2 * dot(point, u) - z, squared_norm(point) - radius
        if lhs > rhs:
            raise ValueError(f"primal violates {kind} constraint {identifier}")
        if weight > 0 and lhs != rhs:
            raise ValueError(f"positive multiplier requires active constraint {identifier}")
        feasibility.append({"id": identifier, "kind": kind, "active": lhs == rhs,
                            "multiplier": show(weight), "slack": show(rhs - lhs)})
    primal_value = z - squared_norm(u)
    if u != center or primal_value != D:
        raise ValueError("primal and dual witnesses do not attain the same envelope maximum")
    if D < 0:
        raise ValueError("a feasible primal witness cannot have negative D")
    sharp = affine_rank < dimension
    return {
        "status": "envelope-certified", "dimension": dimension, "affine_rank": affine_rank,
        "dual_center": [show(value) for value in center],
        "envelope_radius_squared_D": show(D), "primal_u": [show(value) for value in u],
        "primal_z": show(z), "constraint_certificates": feasibility,
        "lower_dimensional_sharpness": sharp,
        "sharpness_reason": (
            "The centres have affine rank below the ambient dimension. Orthogonal lifts at squared distance D from the dual centre satisfy the same constraints."
            if sharp else
            "The centres span the ambient affine dimension. This certificate gives the exact envelope and does not infer a diameter-realising lift."
        ),
        "scope": (
            "Exact KKT certificate for a finite capture/exclusion ball intersection. It proves the enclosing ball and, only in lower affine dimension, its sharp radius. "
            "It does not count capture patterns or prove a maximal-operator bound."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        output = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(output, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
