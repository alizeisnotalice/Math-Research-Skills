#!/usr/bin/env python3
"""Check finite orbit-order and invariant-product character certificates."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import sys


class InputError(ValueError):
    pass


def integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int):
        raise InputError(f"{label} must be an integer")
    return value


def fraction(value, label):
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label} must be an exact integer or rational string")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise InputError(f"{label} is not an exact rational") from error


def vector(value, rank, label):
    if not isinstance(value, list) or len(value) != rank:
        raise InputError(f"{label} must have {rank} integer entries")
    return [integer(item, f"{label}[{index}]") for index, item in enumerate(value)]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def lcm(left, right):
    return left * right // math.gcd(left, right)


def order_identity(task):
    needed = ("torus_action_and_linearization_fixed", "generic_orbit_has_declared_source",
              "section_is_nonzero_eigenvector")
    flags = task.get("attestations")
    if not isinstance(flags, dict) or any(flags.get(name) is not True for name in needed):
        raise InputError("missing source-specific orbit-order attestations")
    rank = integer(task.get("rank"), "rank")
    if rank < 1:
        raise InputError("rank must be positive")
    cocharacter = vector(task.get("cocharacter"), rank, "cocharacter")
    fiber = vector(task.get("fiber_character"), rank, "fiber_character")
    section = vector(task.get("section_character"), rank, "section_character")
    reported = integer(task.get("reported_order"), "reported_order")
    expected = dot(cocharacter, fiber) - dot(cocharacter, section)
    if reported != expected:
        raise InputError(f"reported_order is {reported}, but fibre weight minus section weight is {expected}")
    return {"kind": "generic_orbit_order", "valid": True, "order": expected,
            "fiber_weight": dot(cocharacter, fiber), "section_weight": dot(cocharacter, section)}


def invariant_product(task):
    needed = ("torus_action_and_linearization_fixed", "eigensections_are_nonzero",
              "characters_and_degrees_are_exact")
    flags = task.get("attestations")
    if not isinstance(flags, dict) or any(flags.get(name) is not True for name in needed):
        raise InputError("missing source-specific invariant-product attestations")
    rank = integer(task.get("rank"), "rank")
    if rank < 1:
        raise InputError("rank must be positive")
    sections = task.get("sections")
    weights = task.get("convex_weights")
    if not isinstance(sections, list) or not sections or not isinstance(weights, list) or len(weights) != len(sections):
        raise InputError("sections and convex_weights must be nonempty lists of equal length")
    degrees, characters, coefficients = [], [], []
    for index, row in enumerate(sections):
        if not isinstance(row, dict):
            raise InputError(f"sections[{index}] must be an object")
        degree = integer(row.get("degree"), f"sections[{index}].degree")
        if degree <= 0:
            raise InputError("all section degrees must be positive")
        degrees.append(degree)
        characters.append(vector(row.get("character"), rank, f"sections[{index}].character"))
        coefficient = fraction(weights[index], f"convex_weights[{index}]")
        if coefficient < 0:
            raise InputError("convex_weights must be nonnegative")
        coefficients.append(coefficient)
    if sum(coefficients) != 1:
        raise InputError("convex_weights must sum to 1")
    normalized_sum = [sum(coefficients[i] * characters[i][coordinate] / degrees[i]
                          for i in range(len(sections))) for coordinate in range(rank)]
    if any(normalized_sum):
        raise InputError("convex weights do not put zero in the normalized character hull")
    multiplier = 1
    for coefficient, degree in zip(coefficients, degrees):
        multiplier = lcm(multiplier, (coefficient / degree).denominator)
    exponents = [int(multiplier * coefficient / degree) for coefficient, degree in zip(coefficients, degrees)]
    total_character = [sum(exponents[i] * characters[i][coordinate] for i in range(len(sections)))
                       for coordinate in range(rank)]
    total_degree = sum(exponent * degree for exponent, degree in zip(exponents, degrees))
    if total_character != [0] * rank or total_degree != multiplier or not any(exponents):
        raise AssertionError("cleared convex combination did not produce the required product")
    return {"kind": "invariant_product", "valid": True, "product_degree": total_degree,
            "section_exponents": exponents, "product_character": total_character,
            "scope": "This is finite character arithmetic. It assumes the listed nonzero eigensections."}


def check(document):
    tasks = document.get("tasks") if isinstance(document, dict) else None
    if not isinstance(tasks, list) or not tasks:
        raise InputError("input must be an object with a nonempty tasks list")
    result = []
    for task in tasks:
        if not isinstance(task, dict):
            raise InputError("each task must be an object")
        kind = task.get("kind")
        if kind == "generic_orbit_order":
            result.append(order_identity(task))
        elif kind == "invariant_product":
            result.append(invariant_product(task))
        else:
            raise InputError(f"unsupported kind {kind!r}")
    return {"valid": True, "checks": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        answer = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(answer, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
