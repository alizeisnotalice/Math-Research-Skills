#!/usr/bin/env python3
"""Exact cavity-normalization certificate on a finite binary factor tree.

The input has strictly positive rational unary and factor weights.  This is a
finite diagnostic for the local factor messages behind the C_theta/U_theta
terms of the cited diluted-spin-glass paper.  It is deliberately restricted
to a connected acyclic factor graph: on a tree the normalized message product
formula is checked against an independent exhaustive partition-function sum.
"""

from __future__ import annotations

import argparse
import functools
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


SPINS = (-1, 1)


def rat(value: Any, what: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{what} must be an integer or a string rational, not a float/bool")
    if isinstance(value, (int, str)):
        answer = Fraction(value)
    else:
        raise ValueError(f"{what} must be an integer or a string rational")
    if answer <= 0:
        raise ValueError(f"{what} must be strictly positive")
    return answer


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse(document: Any) -> tuple[list[str], dict[str, dict[int, Fraction]], dict[str, tuple[list[str], list[Fraction]]]]:
    if not isinstance(document, dict):
        raise ValueError("top-level JSON value must be an object")
    raw_variables, raw_factors = document.get("variables"), document.get("factors")
    if not isinstance(raw_variables, dict) or not raw_variables:
        raise ValueError("variables must be a nonempty object")
    if not isinstance(raw_factors, list) or not raw_factors:
        raise ValueError("factors must be a nonempty array")
    variables: dict[str, dict[int, Fraction]] = {}
    for name, weights in raw_variables.items():
        if not isinstance(name, str) or not name or not isinstance(weights, dict):
            raise ValueError("each variable name must be a nonempty string with a weight object")
        if set(weights) != {"-1", "+1"}:
            raise ValueError(f"variable {name!r} must have exactly '-1' and '+1' weights")
        variables[name] = {-1: rat(weights["-1"], f"unary weight {name}[-1]"), 1: rat(weights["+1"], f"unary weight {name}[+1]")}
    factors: dict[str, tuple[list[str], list[Fraction]]] = {}
    for raw in raw_factors:
        if not isinstance(raw, dict):
            raise ValueError("every factor must be an object")
        name, members, table = raw.get("id"), raw.get("variables"), raw.get("table")
        if not isinstance(name, str) or not name or name in factors:
            raise ValueError("factor ids must be unique nonempty strings")
        if not isinstance(members, list) or not members or any(not isinstance(v, str) or v not in variables for v in members):
            raise ValueError(f"factor {name!r} must list known variable names")
        if len(set(members)) != len(members):
            raise ValueError(f"factor {name!r} repeats a variable")
        if not isinstance(table, list) or len(table) != 2 ** len(members):
            raise ValueError(f"factor {name!r} table must have 2^arity entries in (-1,+1) lexicographic order")
        factors[name] = (members, [rat(value, f"factor weight {name}") for value in table])
    return list(variables), variables, factors


def table_value(members: list[str], table: list[Fraction], assignment: dict[str, int]) -> Fraction:
    index = 0
    for variable in members:
        index = 2 * index + (1 if assignment[variable] == 1 else 0)
    return table[index]


def certify(document: Any) -> dict[str, Any]:
    names, unary, factors = parse(document)
    # A bipartite graph with factor nodes prefixed by @ is the structural gate.
    vertices = set(names) | {f"@{name}" for name in factors}
    edges = [(variable, f"@{factor}") for factor, (members, _) in factors.items() for variable in members]
    parent = {vertex: vertex for vertex in vertices}
    def find(vertex: str) -> str:
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex
    for left, right in edges:
        a, b = find(left), find(right)
        if a == b:
            raise ValueError("factor incidence graph has a cycle; this exact tree certificate is inapplicable")
        parent[a] = b
    if len(edges) != len(vertices) - 1 or len({find(vertex) for vertex in vertices}) != 1:
        raise ValueError("factor incidence graph must be connected and acyclic")

    incident: dict[str, list[str]] = {name: [] for name in names}
    for factor, (members, _) in factors.items():
        for variable in members:
            incident[variable].append(factor)
    cache: dict[tuple[str, str, str], tuple[Fraction, Fraction]] = {}
    def normalise(pair: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        total = pair[0] + pair[1]
        return pair[0] / total, pair[1] / total
    def v_to_f(variable: str, factor: str) -> tuple[Fraction, Fraction]:
        key = ("v", variable, factor)
        if key not in cache:
            raw = []
            for spin in SPINS:
                value = unary[variable][spin]
                for neighbour in incident[variable]:
                    if neighbour != factor:
                        value *= f_to_v(neighbour, variable)[0 if spin == -1 else 1]
                raw.append(value)
            cache[key] = normalise((raw[0], raw[1]))
        return cache[key]
    def f_to_v(factor: str, variable: str) -> tuple[Fraction, Fraction]:
        key = ("f", factor, variable)
        if key not in cache:
            members, table = factors[factor]
            other = [member for member in members if member != variable]
            raw = []
            for spin in SPINS:
                total = Fraction(0)
                for values in itertools.product(SPINS, repeat=len(other)):
                    assignment = {variable: spin, **dict(zip(other, values))}
                    value = table_value(members, table, assignment)
                    for member in other:
                        value *= v_to_f(member, factor)[0 if assignment[member] == -1 else 1]
                    total += value
                raw.append(total)
            cache[key] = normalise((raw[0], raw[1]))
        return cache[key]

    local_variable: dict[str, Fraction] = {}
    for variable in names:
        local_variable[variable] = sum(unary[variable][spin] * functools.reduce(
            lambda value, factor: value * f_to_v(factor, variable)[0 if spin == -1 else 1], incident[variable], Fraction(1))
            for spin in SPINS)
    local_factor: dict[str, Fraction] = {}
    for factor, (members, table) in factors.items():
        total = Fraction(0)
        for values in itertools.product(SPINS, repeat=len(members)):
            assignment = dict(zip(members, values))
            value = table_value(members, table, assignment)
            for variable in members:
                value *= v_to_f(variable, factor)[0 if assignment[variable] == -1 else 1]
            total += value
        local_factor[factor] = total
    edge_normalizer: dict[str, Fraction] = {}
    for variable, factor_node in edges:
        factor = factor_node[1:]
        message_left, message_right = v_to_f(variable, factor), f_to_v(factor, variable)
        edge_normalizer[f"{variable}--{factor}"] = message_left[0] * message_right[0] + message_left[1] * message_right[1]
    bethe = Fraction(1)
    for value in local_variable.values():
        bethe *= value
    for value in local_factor.values():
        bethe *= value
    for value in edge_normalizer.values():
        bethe /= value
    exhaustive = Fraction(0)
    for values in itertools.product(SPINS, repeat=len(names)):
        assignment = dict(zip(names, values))
        value = Fraction(1)
        for variable in names:
            value *= unary[variable][assignment[variable]]
        for members, table in factors.values():
            value *= table_value(members, table, assignment)
        exhaustive += value
    if bethe != exhaustive:
        raise AssertionError("internal error: tree message product did not match exhaustive partition sum")
    return {
        "certificate_kind": "exact positive rational binary factor-tree cavity normalization",
        "status": "ACCEPT_TREE_EXACT",
        "global_partition_exhaustive": show(exhaustive),
        "global_partition_local_message_product": show(bethe),
        "exact_partition_match": True,
        "local_variable_normalizers": {key: show(value) for key, value in local_variable.items()},
        "local_factor_normalizers": {key: show(value) for key, value in local_factor.items()},
        "edge_normalizers": {key: show(value) for key, value in edge_normalizer.items()},
        "scope": "Finite connected acyclic binary factor graphs with supplied strictly positive rational weights only; no random-graph, Poisson, hierarchy, power-mean, or thermodynamic-limit assertion is made.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input relative to the skill root or an absolute path")
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8") as handle:
            result = certify(json.load(handle))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"REJECT_NON_TREE_FACTOR_GRAPH: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
