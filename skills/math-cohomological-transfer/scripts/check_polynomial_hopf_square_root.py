#!/usr/bin/env python3
"""Check the finite polynomial Hopf-algebra gate in Lemma 2.9 exactly over F_2.

The input is a finite presentation of a connected graded polynomial algebra.
It checks the displayed generator coproducts, then checks a supplied
decomposable primitive and its forced Frobenius square root.  It does not
establish that a presentation comes from a space or check a Steenrod action.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Iterable

Monomial = tuple[int, ...]
Polynomial = set[Monomial]  # support, with coefficients in F_2
TensorPolynomial = set[tuple[Monomial, Monomial]]
TriplePolynomial = set[tuple[Monomial, Monomial, Monomial]]


def xor_toggle(target: set, item: object) -> None:
    if item in target:
        target.remove(item)
    else:
        target.add(item)


def monomial_add(left: Monomial, right: Monomial) -> Monomial:
    return tuple(a + b for a, b in zip(left, right))


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    result: Polynomial = set()
    for a in left:
        for b in right:
            xor_toggle(result, monomial_add(a, b))
    return result


def tensor_product(left: TensorPolynomial, right: TensorPolynomial) -> TensorPolynomial:
    result: TensorPolynomial = set()
    for a0, a1 in left:
        for b0, b1 in right:
            xor_toggle(result, (monomial_add(a0, b0), monomial_add(a1, b1)))
    return result


def tensor_for_monomial(monomial: Monomial, deltas: list[TensorPolynomial], unit: Monomial) -> TensorPolynomial:
    result: TensorPolynomial = {(unit, unit)}
    for index, exponent in enumerate(monomial):
        for _ in range(exponent):
            result = tensor_product(result, deltas[index])
    return result


def tensor_for_polynomial(poly: Polynomial, deltas: list[TensorPolynomial], unit: Monomial) -> TensorPolynomial:
    result: TensorPolynomial = set()
    for monomial in poly:
        for term in tensor_for_monomial(monomial, deltas, unit):
            xor_toggle(result, term)
    return result


def left_coassociate(poly: TensorPolynomial, deltas: list[TensorPolynomial], unit: Monomial) -> TriplePolynomial:
    result: TriplePolynomial = set()
    for left, right in poly:
        for a, b in tensor_for_monomial(left, deltas, unit):
            xor_toggle(result, (a, b, right))
    return result


def right_coassociate(poly: TensorPolynomial, deltas: list[TensorPolynomial], unit: Monomial) -> TriplePolynomial:
    result: TriplePolynomial = set()
    for left, right in poly:
        for b, c in tensor_for_monomial(right, deltas, unit):
            xor_toggle(result, (left, b, c))
    return result


def parse_monomial(raw: object, count: int, label: str) -> Monomial:
    if not isinstance(raw, list) or len(raw) != count or any(type(x) is not int or x < 0 for x in raw):
        raise ValueError(f"{label} must be a length-{count} list of nonnegative integers")
    return tuple(raw)


def parse_polynomial(raw: object, count: int, label: str) -> Polynomial:
    if not isinstance(raw, list):
        raise ValueError(f"{label} must be a list of exponent vectors")
    result: Polynomial = set()
    for index, term in enumerate(raw):
        xor_toggle(result, parse_monomial(term, count, f"{label}[{index}]"))
    return result


def parse_tensor_polynomial(raw: object, count: int, label: str) -> TensorPolynomial:
    if not isinstance(raw, list):
        raise ValueError(f"{label} must be a list of [left_monomial, right_monomial] terms")
    result: TensorPolynomial = set()
    for index, term in enumerate(raw):
        if not isinstance(term, list) or len(term) != 2:
            raise ValueError(f"{label}[{index}] must be a pair")
        xor_toggle(result, (
            parse_monomial(term[0], count, f"{label}[{index}][0]"),
            parse_monomial(term[1], count, f"{label}[{index}][1]"),
        ))
    return result


def degree(monomial: Monomial, degrees: list[int]) -> int:
    return sum(exponent * weight for exponent, weight in zip(monomial, degrees))


def primitive(poly: Polynomial, deltas: list[TensorPolynomial], unit: Monomial) -> bool:
    expected: TensorPolynomial = set()
    for monomial in poly:
        xor_toggle(expected, (monomial, unit))
        xor_toggle(expected, (unit, monomial))
    return tensor_for_polynomial(poly, deltas, unit) == expected


def validate(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValueError("certificate must be a JSON object")
    allowed = {"variables", "coproducts", "candidate"}
    if set(data) != allowed:
        raise ValueError("certificate must contain exactly variables, coproducts, and candidate")
    variables = data["variables"]
    if not isinstance(variables, list) or not variables:
        raise ValueError("variables must be a nonempty list")
    names: list[str] = []
    degrees: list[int] = []
    for index, item in enumerate(variables):
        if not isinstance(item, dict) or set(item) != {"name", "degree"}:
            raise ValueError(f"variables[{index}] must contain exactly name and degree")
        name, weight = item["name"], item["degree"]
        if not isinstance(name, str) or not name:
            raise ValueError(f"variables[{index}].name must be nonempty")
        if type(weight) is not int or weight <= 0:
            raise ValueError(f"variables[{index}].degree must be a positive integer")
        names.append(name)
        degrees.append(weight)
    if len(set(names)) != len(names):
        raise ValueError("variable names must be distinct")
    count = len(names)
    unit = (0,) * count
    coproducts = data["coproducts"]
    if not isinstance(coproducts, dict) or set(coproducts) != set(names):
        raise ValueError("coproducts must give exactly one entry for every variable")
    deltas = [parse_tensor_polynomial(coproducts[name], count, f"coproducts.{name}") for name in names]
    for index, delta in enumerate(deltas):
        generator = tuple(1 if j == index else 0 for j in range(count))
        if {(a, b) for a, b in delta if a == unit} != {(unit, generator)}:
            raise ValueError(f"coproducts.{names[index]} fails the left counit condition")
        if {(a, b) for a, b in delta if b == unit} != {(generator, unit)}:
            raise ValueError(f"coproducts.{names[index]} fails the right counit condition")
        if any(degree(a, degrees) + degree(b, degrees) != degrees[index] for a, b in delta):
            raise ValueError(f"coproducts.{names[index]} is not homogeneous of the generator degree")
        if left_coassociate(delta, deltas, unit) != right_coassociate(delta, deltas, unit):
            raise ValueError(f"coproducts.{names[index]} is not coassociative")
    candidate = parse_polynomial(data["candidate"], count, "candidate")
    if not candidate or unit in candidate:
        raise ValueError("candidate must be nonzero and in the positive-degree ideal")
    if any(sum(monomial) < 2 for monomial in candidate):
        raise ValueError("candidate is not decomposable in the augmentation ideal")
    if not primitive(candidate, deltas, unit):
        raise ValueError("candidate is not primitive")
    if any(any(exponent % 2 for exponent in monomial) for monomial in candidate):
        raise ValueError("a primitive decomposable candidate violates the asserted square-root conclusion")
    root: Polynomial = {tuple(exponent // 2 for exponent in monomial) for monomial in candidate}
    if len(root) != len(candidate):
        raise ValueError("candidate has duplicate square-root monomials after F_2 cancellation")
    if not primitive(root, deltas, unit):
        raise ValueError("square root is not primitive")
    return {
        "status": "PASS",
        "variables": names,
        "candidate_term_count": len(candidate),
        "square_root": [list(monomial) for monomial in sorted(root)],
        "square_root_primitive": True,
        "verified_scope": "finite connected graded polynomial Hopf presentation over F_2; no Steenrod or realization claim",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = validate(json.loads(args.certificate.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
