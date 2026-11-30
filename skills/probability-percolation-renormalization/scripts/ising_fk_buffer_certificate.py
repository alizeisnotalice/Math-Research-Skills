#!/usr/bin/env python3
"""Certify a finite Ising/FK buffered-comparison instance with exact rationals.

The input uses ``same_weight = exp(2 K_e)`` and ``plus_weight = exp(2 h_v)``
directly, so all enumeration remains in ``fractions.Fraction``.  This checks a
finite instance of Theorem 1.1 / Lemma 2.2 in the cited Ising source.  It does
not construct an RSW collar or prove any mesh-limit assertion.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path


def fraction(value: object, label: str) -> Fraction:
    if not isinstance(value, (str, int)):
        raise ValueError(f"{label} must be an integer or rational string")
    answer = Fraction(value)
    if answer <= 0:
        raise ValueError(f"{label} must be positive")
    return answer


class DSU:
    def __init__(self, size: int) -> None:
        self.parent = list(range(size))

    def find(self, value: int) -> int:
        while self.parent[value] != value:
            self.parent[value] = self.parent[self.parent[value]]
            value = self.parent[value]
        return value

    def join(self, left: int, right: int) -> None:
        left, right = self.find(left), self.find(right)
        if left != right:
            self.parent[right] = left

    def components(self) -> int:
        return len({self.find(i) for i in range(len(self.parent))})


def parse(data: object) -> tuple[int, list[int], list[int], dict[int, int], list[tuple[int, int, Fraction]], dict[int, Fraction]]:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    size = data.get("vertices")
    if type(size) is not int or not 2 <= size <= 16:
        raise ValueError("vertices must be an integer between 2 and 16")

    def subset(name: str) -> list[int]:
        values = data.get(name)
        if not isinstance(values, list) or not values or len(set(values)) != len(values):
            raise ValueError(f"{name} must be a nonempty list of distinct vertices")
        if not all(type(v) is int and 0 <= v < size for v in values):
            raise ValueError(f"{name} has an invalid vertex")
        return values

    target, source = subset("target"), subset("source")
    pins_raw = data.get("pins", {})
    if not isinstance(pins_raw, dict):
        raise ValueError("pins must be an object mapping vertex indices to -1 or 1")
    pins: dict[int, int] = {}
    for key, sign in pins_raw.items():
        try:
            vertex = int(key)
        except (TypeError, ValueError) as error:
            raise ValueError("pin keys must be vertex indices") from error
        if str(vertex) != key or not 0 <= vertex < size or sign not in (-1, 1):
            raise ValueError("invalid pin")
        pins[vertex] = sign
    if set(target) & set(source) or (set(target) | set(source)) & set(pins):
        raise ValueError("target, source, and pins must be pairwise disjoint")

    edges_raw = data.get("edges")
    if not isinstance(edges_raw, list) or not edges_raw or len(edges_raw) > 24:
        raise ValueError("edges must be a nonempty list of at most 24 edges")
    edges: list[tuple[int, int, Fraction]] = []
    for entry in edges_raw:
        if not isinstance(entry, list) or len(entry) != 3:
            raise ValueError("each edge is [u, v, same_weight]")
        u, v = entry[:2]
        if type(u) is not int or type(v) is not int or not 0 <= u < size or not 0 <= v < size or u == v:
            raise ValueError("invalid edge endpoints")
        weight = fraction(entry[2], "same_weight")
        if weight < 1:
            raise ValueError("same_weight must be at least 1 (ferromagnetic)")
        edges.append((u, v, weight))
    fields_raw = data.get("plus_weights", {})
    if not isinstance(fields_raw, dict):
        raise ValueError("plus_weights must be an object")
    fields = {v: Fraction(1) for v in range(size)}
    for key, value in fields_raw.items():
        try:
            vertex = int(key)
        except (TypeError, ValueError) as error:
            raise ValueError("field keys must be vertex indices") from error
        if str(vertex) != key or not 0 <= vertex < size:
            raise ValueError("invalid field vertex")
        fields[vertex] = fraction(value, "plus_weight")
    return size, target, source, pins, edges, fields


def ising_weight(spins: tuple[int, ...], pins: dict[int, int], edges: list[tuple[int, int, Fraction]], fields: dict[int, Fraction]) -> Fraction:
    if any(spins[v] != sign for v, sign in pins.items()):
        return Fraction(0)
    answer = Fraction(1)
    for vertex, spin in enumerate(spins):
        if spin == 1:
            answer *= fields[vertex]
    for u, v, weight in edges:
        if spins[u] == spins[v]:
            answer *= weight
    return answer


def conditional_laws(size: int, target: list[int], source: list[int], pins: dict[int, int], edges: list[tuple[int, int, Fraction]], fields: dict[int, Fraction]) -> dict[tuple[int, ...], dict[tuple[int, ...], Fraction]]:
    tables: dict[tuple[int, ...], dict[tuple[int, ...], Fraction]] = {}
    for source_signs in itertools.product((-1, 1), repeat=len(source)):
        numerators = {target_signs: Fraction(0) for target_signs in itertools.product((-1, 1), repeat=len(target))}
        for spins in itertools.product((-1, 1), repeat=size):
            if tuple(spins[v] for v in source) != source_signs:
                continue
            value = ising_weight(spins, pins, edges, fields)
            if value:
                numerators[tuple(spins[v] for v in target)] += value
        normalizer = sum(numerators.values(), Fraction(0))
        if normalizer == 0:
            raise ValueError("a source assignment has zero mass")
        tables[source_signs] = {key: value / normalizer for key, value in numerators.items()}
    return tables


def fk_connection(size: int, target: list[int], source: list[int], pins: dict[int, int], edges: list[tuple[int, int, Fraction]]) -> Fraction:
    keep = [v for v in range(size) if v not in pins]
    remap = {vertex: index for index, vertex in enumerate(keep)}
    dsu0 = DSU(len(keep))
    for group in (target, source):
        for vertex in group[1:]:
            dsu0.join(remap[group[0]], remap[vertex])
    target_root, source_root = dsu0.find(remap[target[0]]), dsu0.find(remap[source[0]])
    retained = [(remap[u], remap[v], Fraction(1) - Fraction(1, weight)) for u, v, weight in edges if u not in pins and v not in pins]
    numerator = denominator = Fraction(0)
    for open_bits in itertools.product((False, True), repeat=len(retained)):
        dsu = DSU(len(keep))
        for group in (target, source):
            for vertex in group[1:]:
                dsu.join(remap[group[0]], remap[vertex])
        mass = Fraction(1)
        for (u, v, probability), is_open in zip(retained, open_bits):
            mass *= probability if is_open else 1 - probability
            if is_open:
                dsu.join(u, v)
        mass *= 2 ** dsu.components()
        denominator += mass
        if dsu.find(target_root) == dsu.find(source_root):
            numerator += mass
    return numerator / denominator


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        size, target, source, pins, edges, fields = parse(json.loads(args.input.read_text(encoding="utf-8")))
        laws = conditional_laws(size, target, source, pins, edges, fields)
        connection = fk_connection(size, target, source, pins, edges)
        if connection >= 1:
            raise ValueError("comparator terminals connect with probability one; no finite ratio bound")
        bound = ((1 + connection) / (1 - connection)) ** 2
        max_ratio = Fraction(1)
        for target_signs in next(iter(laws.values())):
            values = [law[target_signs] for law in laws.values()]
            max_ratio = max(max_ratio, max(values) / min(values))
        certificate = {
            "status": "passed" if max_ratio <= bound else "failed",
            "model": "finite ferromagnetic Ising with rational exp(2K) and exp(2h) weights",
            "target": target,
            "source": source,
            "pins": pins,
            "fk_cluster_weight": 2,
            "fk_connection_probability": str(connection),
            "ratio_upper_bound": str(bound),
            "maximum_enumerated_target_conditional_ratio": str(max_ratio),
            "checked_source_assignments": len(laws),
            "checked_target_assignments": len(next(iter(laws.values()))),
            "boundary": "Finite exact instance only. No RSW/collar construction, stopping-band resolution, or scaling-limit claim is certified."
        }
        print(json.dumps(certificate, indent=2, sort_keys=True))
        return 0 if max_ratio <= bound else 1
    except (OSError, ValueError, ZeroDivisionError, json.JSONDecodeError) as error:
        parser.error(str(error))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
