#!/usr/bin/env python3
"""Exact finite verifier for a supplied reflection-order path ledger.

The input remains finite combinatorial data.  It checks the algebraic identity
in Theorem 2.2 after the caller has independently supplied a Bruhat interval
and a genuine reflection order.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path


def fail(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def parse_polynomial(raw: object) -> dict[int, int]:
    if not isinstance(raw, dict):
        raise ValueError("expected_r must map nonnegative exponents to integer coefficients")
    result: dict[int, int] = {}
    for exponent, coefficient in raw.items():
        if not isinstance(exponent, str) or not exponent.isdecimal():
            raise ValueError("expected_r exponents must be nonnegative decimal strings")
        if not isinstance(coefficient, int) or isinstance(coefficient, bool):
            raise ValueError("expected_r coefficients must be integers")
        if coefficient:
            result[int(exponent)] = coefficient
    return result


def add(target: dict[int, int], source: dict[int, int], scale: int = 1) -> dict[int, int]:
    for exponent, coefficient in source.items():
        target[exponent] = target.get(exponent, 0) + scale * coefficient
        if not target[exponent]:
            del target[exponent]
    return target


def multiply(left: dict[int, int], right: dict[int, int]) -> dict[int, int]:
    result: dict[int, int] = {}
    for a, x in left.items():
        for b, y in right.items():
            result[a + b] = result.get(a + b, 0) + x * y
    return {exponent: coefficient for exponent, coefficient in result.items() if coefficient}


def display(poly: dict[int, int], variable: str) -> str:
    if not poly:
        return "0"
    parts: list[str] = []
    for exponent in sorted(poly, reverse=True):
        coefficient = poly[exponent]
        if exponent == 0:
            atom = str(abs(coefficient))
        elif exponent == 1:
            atom = variable if abs(coefficient) == 1 else f"{abs(coefficient)}*{variable}"
        else:
            atom = f"{variable}^{exponent}" if abs(coefficient) == 1 else f"{abs(coefficient)}*{variable}^{exponent}"
        if not parts:
            parts.append(atom if coefficient > 0 else "-" + atom)
        else:
            parts.append((" + " if coefficient > 0 else " - ") + atom)
    return "".join(parts)


def main(path: str) -> None:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"invalid JSON: {exc}")
    allowed = {"lengths", "label_order", "edges", "source", "target", "expected_r"}
    required = allowed
    if not isinstance(data, dict) or set(data) != required:
        fail("need exactly lengths, label_order, edges, source, target, expected_r")
    lengths, label_order, raw_edges = data["lengths"], data["label_order"], data["edges"]
    if (not isinstance(lengths, dict) or not lengths or
            not all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in lengths.values()) or
            not all(isinstance(k, str) and k for k in lengths)):
        fail("lengths must map nonempty vertex names to nonnegative integers")
    if (not isinstance(label_order, dict) or not label_order or
            not all(isinstance(k, str) and k and isinstance(v, int) and not isinstance(v, bool) for k, v in label_order.items()) or
            len(set(label_order.values())) != len(label_order)):
        fail("label_order must map labels injectively to integer positions")
    source, target = data["source"], data["target"]
    if source not in lengths or target not in lengths:
        fail("source and target must be listed vertices")
    if not isinstance(raw_edges, list):
        fail("edges must be a list")
    edges: list[tuple[str, str, int]] = []
    outgoing: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for raw in raw_edges:
        if not isinstance(raw, dict) or set(raw) != {"from", "to", "label"}:
            fail("each edge needs exactly from, to, label")
        x, y, label = raw["from"], raw["to"], raw["label"]
        if x not in lengths or y not in lengths or label not in label_order:
            fail("each edge must use listed vertices and a listed label")
        if lengths[y] <= lengths[x]:
            fail(f"edge {x}->{y} does not strictly increase supplied length")
        outgoing[x].append((y, label_order[label]))
        edges.append((x, y, label_order[label]))
    try:
        expected = parse_polynomial(data["expected_r"])
    except ValueError as exc:
        fail(str(exc))
    distance = lengths[target] - lengths[source]
    if distance < 0:
        fail("target length is smaller than source length")

    # Dynamic programming by increasing length computes the number of paths of
    # each edge count whose labels are strictly increasing.
    states: dict[tuple[str, int | None], dict[int, int]] = {(source, None): {0: 1}}
    for level in sorted(set(lengths.values())):
        for (vertex, previous), counts in list(states.items()):
            if lengths[vertex] != level:
                continue
            for successor, label in outgoing[vertex]:
                if previous is None or label > previous:
                    destination = states.setdefault((successor, label), {})
                    for count, multiplicity in counts.items():
                        destination[count + 1] = destination.get(count + 1, 0) + multiplicity
    tilde: dict[int, int] = {}
    for (vertex, _), counts in states.items():
        if vertex == target:
            add(tilde, counts)

    # Substitute T = s - s^{-1}; then q=s^2 and R(q)=s^d * tilde(T).
    in_s: dict[int, int] = {}
    atom = {1: 1, -1: -1}
    for count, multiplicity in tilde.items():
        power = {0: 1}
        for _ in range(count):
            power = multiply(power, atom)
        add(in_s, power, multiplicity)
    r_from_paths: dict[int, int] = {}
    for s_exponent, coefficient in in_s.items():
        shifted = s_exponent + distance
        if shifted < 0 or shifted % 2:
            fail("path transform does not produce a polynomial in q; verify interval and reflection-order data")
        r_from_paths[shifted // 2] = r_from_paths.get(shifted // 2, 0) + coefficient
    r_from_paths = {exponent: coefficient for exponent, coefficient in r_from_paths.items() if coefficient}
    if r_from_paths != expected:
        fail("expected_r mismatch: computed " + display(r_from_paths, "q") +
             "; supplied " + display(expected, "q"))
    print(json.dumps({
        "ok": True,
        "source": source,
        "target": target,
        "length_difference": distance,
        "edge_count": len(edges),
        "strictly_increasing_path_counts": {str(k): tilde[k] for k in sorted(tilde)},
        "tilde_r": display(tilde, "T"),
        "r": display(r_from_paths, "q"),
        "scope": "exact identity for supplied finite labelled DAG; Coxeter/Bruhat and reflection-order hypotheses are caller obligations",
    }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check_reflection_order_paths.py INSTANCE.json", file=sys.stderr)
        raise SystemExit(2)
    main(sys.argv[1])
