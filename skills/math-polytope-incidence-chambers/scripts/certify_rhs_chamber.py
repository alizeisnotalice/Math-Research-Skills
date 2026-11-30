#!/usr/bin/env python3
"""Certify simple-polytope incidences along a rational right-hand-side perturbation."""

import argparse
from collections import defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, count
import json
from math import comb
from pathlib import Path


def rational(value):
    if type(value) not in (str, int):
        raise ValueError("provide integers or rational strings")
    return Fraction(value)


def vector(items, length):
    if not isinstance(items, list) or len(items) != length:
        raise ValueError(f"expected a vector of length {length}")
    return tuple(map(rational, items))


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def inverse(matrix):
    n = len(matrix)
    rows = [list(row) + [Fraction(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        value = rows[j][j]
        rows[j] = [entry / value for entry in rows[j]]
        for i, row in enumerate(rows):
            if i != j and row[j]:
                multiplier = row[j]
                rows[i] = [entry - multiplier * other for entry, other in zip(row, rows[j])]
    return tuple(tuple(row[n:]) for row in rows)


@dataclass(frozen=True)
class Basis:
    active: tuple
    inverse: tuple
    origin: tuple
    outside: tuple
    origin_slacks: tuple

    def vector_for(self, rhs):
        selected = tuple(rhs[i] for i in self.active)
        return tuple(dot(row, selected) for row in self.inverse)


def collect_bases(normals, rhs, dimension, limit):
    possible = comb(len(normals), dimension)
    if possible > limit:
        raise ValueError(f"basis enumeration needs {possible} subsets, exceeding limit {limit}")
    result = []
    rows = range(len(normals))
    for chosen in combinations(rows, dimension):
        inv = inverse([normals[i] for i in chosen])
        if inv is None:
            continue
        outside = tuple(i for i in rows if i not in chosen)
        base_rhs = tuple(rhs[i] for i in chosen)
        point = tuple(dot(row, base_rhs) for row in inv)
        result.append(Basis(chosen, inv, point, outside,
                            tuple(rhs[i] - dot(normals[i], point) for i in outside)))
    if not result:
        raise ValueError("constraint normals do not have full column rank")
    return result


def directional_slacks(basis, normals, direction):
    velocity = basis.vector_for(direction)
    return tuple(direction[i] - dot(normals[i], velocity) for i in basis.outside)


def feasible_interval(offsets, slopes):
    lower = upper = None
    for start, rate in zip(offsets, slopes):
        if rate == 0:
            if start < 0:
                return None
            continue
        root = -start / rate
        if rate > 0 and (lower is None or root > lower):
            lower = root
        if rate < 0 and (upper is None or root < upper):
            upper = root
    if lower is not None and upper is not None and lower > upper:
        return None
    return lower, upper


def inside_closed(t, bounds):
    return bounds is not None and (bounds[0] is None or bounds[0] <= t) and (
        bounds[1] is None or t <= bounds[1]
    )


def incidence_walls(ledger):
    lower = upper = None
    for basis, slopes, bounds in ledger:
        if bounds is None:
            continue
        lo, hi = bounds
        if inside_closed(0, bounds):
            if any(s <= 0 for s in basis.origin_slacks):
                raise ValueError("a baseline vertex has extra tight rows; use regularize for a generic one-sided perturbation")
        for candidate in (lo, hi):
            if candidate is None:
                continue
            row = (candidate, basis.active)
            if candidate < 0 and (lower is None or candidate > lower[0]):
                lower = row
            if candidate > 0 and (upper is None or candidate < upper[0]):
                upper = row
    return lower, upper


def regular_direction(bases, normals):
    for base in count(2):
        direction = tuple(Fraction(base**i) for i in range(len(normals)))
        if all(offset or rate for basis in bases for offset, rate in zip(
                basis.origin_slacks, directional_slacks(basis, normals, direction))):
            return direction


def regular_step(ledger, direction, bound):
    next_zero = min(
        (-offset / rate for basis, slopes, _ in ledger
         for offset, rate in zip(basis.origin_slacks, slopes)
         if offset * rate < 0),
        default=None,
    )
    step = bound / (2 * max(map(abs, direction)))
    return step if next_zero is None else min(step, next_zero / 2)


def walk(vertices, dimension, request):
    def basis_label(key):
        raw = request[key]
        if not isinstance(raw, list) or len(raw) != dimension or any(type(i) is not int for i in raw):
            raise ValueError("walk endpoints must be lists of active row indices")
        item = tuple(sorted(raw))
        if item not in vertex_set:
            raise ValueError("walk endpoint must be a verified vertex basis")
        return item

    vertex_set = {basis for basis, _ in vertices}
    start, end = basis_label("start"), basis_label("end")
    maximum = request["max_face_dimension"]
    if type(maximum) is not int or not 0 <= maximum <= dimension:
        raise ValueError("max_face_dimension must be an integer in [0, dimension]")
    common = dimension - maximum
    buckets = defaultdict(list)
    for basis in vertex_set:
        for key in combinations(basis, common):
            buckets[key].append(basis)
    previous = {start: None}
    pending = deque([start])
    while pending and end not in previous:
        point = pending.popleft()
        for key in combinations(point, common):
            for candidate in sorted(buckets.pop(key, ())):
                if candidate not in previous:
                    previous[candidate] = point
                    pending.append(candidate)
    if end not in previous:
        return {"distance": None, "path": [], "face_dimensions": []}
    path = [end]
    while previous[path[-1]] is not None:
        path.append(previous[path[-1]])
    path.reverse()
    dimensions = [dimension - len(set(a) & set(b)) for a, b in zip(path, path[1:])]
    return {"distance": len(path) - 1, "path": path, "face_dimensions": dimensions}


def render_wall(item):
    return None if item is None else {"t": str(item[0]), "basis": item[1]}


def run(payload, limit):
    if not isinstance(payload, dict):
        raise ValueError("expected a JSON object")
    raw = payload["normals"]
    if not isinstance(raw, list) or not raw or not isinstance(raw[0], list) or not raw[0]:
        raise ValueError("normals must be a nonempty matrix")
    dimension = len(raw[0])
    normals = [vector(row, dimension) for row in raw]
    if any(not any(row) for row in normals):
        raise ValueError("each normal must be nonzero")
    size = len(normals)
    rhs = vector(payload["rhs"], size)
    witness = vector(payload["strict_point"], dimension)
    balance = vector(payload["positive_balance"], size)
    if any(s <= 0 for s in balance) or any(dot(col, balance) != 0 for col in zip(*normals)):
        raise ValueError("positive_balance must be strictly positive and annihilate all columns")
    if any(dot(row, witness) >= value for row, value in zip(normals, rhs)):
        raise ValueError("strict_point must strictly satisfy the baseline inequalities")
    bases = collect_bases(normals, rhs, dimension, limit)
    mode = payload["mode"]
    if mode == "preserve":
        direction = vector(payload["direction"], size)
    elif mode == "regularize":
        direction = regular_direction(bases, normals)
    else:
        raise ValueError("mode must be preserve or regularize")

    ledger = []
    for basis in bases:
        slopes = directional_slacks(basis, normals, direction)
        ledger.append((basis, slopes, feasible_interval(basis.origin_slacks, slopes)))

    result = {"dimension": dimension, "independent_bases": len(bases)}
    if mode == "preserve":
        lower, upper = incidence_walls(ledger)
        t = rational(payload["t"])
        result.update(negative_wall=render_wall(lower), positive_wall=render_wall(upper))
        if (lower is not None and t <= lower[0]) or (upper is not None and t >= upper[0]):
            return {**result, "status": "outside-initial-chamber", "t": str(t)}, 1
    else:
        bound = rational(payload["max_rhs_change"])
        if bound <= 0:
            raise ValueError("max_rhs_change must be positive")
        t = regular_step(ledger, direction, bound)

    perturbed = tuple(value + t * rate for value, rate in zip(rhs, direction))
    vertices = []
    for basis, slopes, bounds in ledger:
        if not inside_closed(t, bounds):
            continue
        if any(s + t * r <= 0 for s, r in zip(basis.origin_slacks, slopes)):
            raise ValueError("perturbed system has a vertex with additional tight rows")
        vertices.append((basis.active, basis.vector_for(perturbed)))
    if not vertices:
        raise ValueError("no perturbed vertex found")
    result.update(status="certified-simple",
                  t=str(t),
                  direction=list(map(str, direction)),
                  max_abs_rhs_change=str(max(abs(t*d) for d in direction)),
                  rhs=list(map(str, perturbed)),
                  active_facets=sorted({index for basis, _ in vertices for index in basis}),
                  vertices=[{"basis": basis, "coordinates": list(map(str, point))}
                            for basis, point in vertices])
    if "walk" in payload:
        result["face_walk"] = walk(vertices, dimension, payload["walk"])
    return result, 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--max-bases", type=int, default=50000)
    args = parser.parse_args()
    try:
        if args.max_bases <= 0:
            raise ValueError("--max-bases must be positive")
        result, status = run(json.loads(args.input.read_text()), args.max_bases)
    except (OSError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
