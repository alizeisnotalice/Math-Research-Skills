#!/usr/bin/env python3
"""Exact finite leading-exponent/Hilbert-profile certificate.

The input is a list of homogeneous polynomial generators over Q, represented
in monomial coordinates.  The program builds their monomial multiples through
the declared cutoff, then performs Fraction-exact elimination degree by degree.
It certifies only this truncated calculation.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def fail(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def rat(value: object) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("Boolean is not a rational coefficient")
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError("coefficient must be an integer or rational string")


def weak_compositions(total: int, n: int) -> list[tuple[int, ...]]:
    if n == 1:
        return [(total,)]
    return [(a,) + tail for a in range(total + 1)
            for tail in weak_compositions(total - a, n - 1)]


def rref_pivots(rows: list[list[Fraction]]) -> list[int]:
    a = [row[:] for row in rows]
    if not a:
        return []
    pivots: list[int] = []
    pivot_row = 0
    for col in range(len(a[0])):
        source = next((i for i in range(pivot_row, len(a)) if a[i][col]), None)
        if source is None:
            continue
        a[pivot_row], a[source] = a[source], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [entry / scale for entry in a[pivot_row]]
        for i, row in enumerate(a):
            if i != pivot_row and row[col]:
                factor = row[col]
                a[i] = [entry - factor * pivot for entry, pivot in zip(row, a[pivot_row])]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivots


def parse_generator(raw: object, n: int) -> dict[tuple[int, ...], Fraction]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("each generator must be a nonempty list of terms")
    result: dict[tuple[int, ...], Fraction] = {}
    degree: int | None = None
    for term in raw:
        if not isinstance(term, dict) or set(term) != {"exponent", "coefficient"}:
            raise ValueError("each term needs exactly exponent and coefficient")
        exponent = term["exponent"]
        if (not isinstance(exponent, list) or len(exponent) != n or
                not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in exponent)):
            raise ValueError("invalid exponent vector")
        term_degree = sum(exponent)
        if degree is None:
            degree = term_degree
        elif degree != term_degree:
            raise ValueError("each generator must be homogeneous")
        coefficient = rat(term["coefficient"])
        key = tuple(exponent)
        result[key] = result.get(key, Fraction(0)) + coefficient
        if not result[key]:
            del result[key]
    if not result:
        raise ValueError("a generator cannot cancel to zero")
    return result


def main(path: str) -> None:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"invalid JSON: {exc}")
    allowed = {"variables", "max_degree", "generators", "required_initial_exponents"}
    required = {"variables", "max_degree", "generators"}
    if not isinstance(data, dict) or set(data) - allowed or not required <= set(data):
        fail("need variables, max_degree, generators, and optional required_initial_exponents only")
    n, cutoff = data["variables"], data["max_degree"]
    if (not isinstance(n, int) or isinstance(n, bool) or n < 1 or
            not isinstance(cutoff, int) or isinstance(cutoff, bool) or cutoff < 0):
        fail("variables must be a positive integer and max_degree a nonnegative integer")
    try:
        generators = [parse_generator(raw, n) for raw in data["generators"]]
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        fail(str(exc))
    if not generators:
        fail("at least one generator is required")

    components: dict[int, list[dict[tuple[int, ...], Fraction]]] = {d: [] for d in range(cutoff + 1)}
    for generator in generators:
        degree = sum(next(iter(generator)))
        if degree <= cutoff:
            for extra_degree in range(cutoff - degree + 1):
                for extra in weak_compositions(extra_degree, n):
                    target_degree = degree + extra_degree
                    multiple = {tuple(a + b for a, b in zip(exp, extra)): coefficient
                                for exp, coefficient in generator.items()}
                    components[target_degree].append(multiple)

    initial: dict[int, list[tuple[int, ...]]] = {}
    hilbert: dict[int, int] = {}
    for degree in range(cutoff + 1):
        # The source compares (alpha_n,...,alpha_1) lexicographically.
        monomials = sorted(weak_compositions(degree, n), key=lambda exp: tuple(reversed(exp)))
        index = {exp: i for i, exp in enumerate(monomials)}
        rows = [[poly.get(exp, Fraction(0)) for exp in monomials] for poly in components[degree]]
        pivots = rref_pivots(rows)
        initial[degree] = [monomials[i] for i in pivots]
        hilbert[degree] = len(monomials) - len(pivots)

    initial_set = {exp for exps in initial.values() for exp in exps}
    for exponent in initial_set:
        if sum(exponent) == cutoff:
            continue
        for variable in range(n):
            successor = list(exponent)
            successor[variable] += 1
            if tuple(successor) not in initial_set:
                fail("initial exponents are not closed under multiplication within the cutoff")

    raw_required = data.get("required_initial_exponents", [])
    if not isinstance(raw_required, list):
        fail("required_initial_exponents must be a list")
    required_exponents: list[tuple[int, ...]] = []
    for exponent in raw_required:
        if (not isinstance(exponent, list) or len(exponent) != n or
                not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in exponent)):
            fail("invalid required initial exponent")
        if sum(exponent) > cutoff:
            fail("a required initial exponent exceeds max_degree")
        required_exponents.append(tuple(exponent))
    missing = [list(exp) for exp in required_exponents if exp not in initial_set]
    if missing:
        fail("required initial exponents missing: " + repr(missing))

    print(json.dumps({
        "ok": True,
        "coefficient_field": "Q",
        "monomial_order": "lexicographic on (alpha_n,...,alpha_1), ascending",
        "max_degree": cutoff,
        "initial_exponents_by_degree": {str(d): [list(exp) for exp in initial[d]] for d in range(cutoff + 1)},
        "quotient_hilbert_profile_through_cutoff": {str(d): hilbert[d] for d in range(cutoff + 1)},
        "closure_checked_through_degree": cutoff,
        "scope": "finite homogeneous ideal calculation through the stated cutoff",
    }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check_truncated_initial_ideal.py INSTANCE.json", file=sys.stderr)
        raise SystemExit(2)
    main(sys.argv[1])
