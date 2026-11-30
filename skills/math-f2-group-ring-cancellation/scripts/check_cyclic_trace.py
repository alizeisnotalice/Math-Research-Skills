#!/usr/bin/env python3
"""Verify finite exact cyclic tuple identities for a group-ring idempotent."""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys


ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def mul(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def parse_scalar(value):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError("a coefficient must be [real, imaginary]")
    return Fraction(str(value[0])), Fraction(str(value[1]))


def fail(message):
    raise ValueError(message)


def load_group(data):
    elements = data.get("elements")
    identity = data.get("identity")
    if not isinstance(elements, list) or not elements or len(set(elements)) != len(elements):
        fail("elements must be a nonempty list of distinct names")
    if identity not in elements:
        fail("identity must be an element")
    group = set(elements)
    table = {}
    rows = data.get("products")
    if not isinstance(rows, list):
        fail("products must list every product")
    for row in rows:
        if not isinstance(row, list) or len(row) != 3 or any(item not in group for item in row):
            fail("products rows must be [left,right,value] in elements")
        key = row[0], row[1]
        if key in table:
            fail(f"duplicate product {key!r}")
        table[key] = row[2]
    if set(table) != set(product(elements, repeat=2)):
        fail("products must give every ordered pair exactly once")
    for item in elements:
        if table[identity, item] != item or table[item, identity] != item:
            fail("identity law fails")
        if not any(table[item, other] == identity and table[other, item] == identity
                   for other in elements):
            fail(f"missing two-sided inverse for {item!r}")
    for left, middle, right in product(elements, repeat=3):
        if table[table[left, middle], right] != table[left, table[middle, right]]:
            fail("product table is not associative")
    inverse = {item: next(other for other in elements
                          if table[item, other] == identity and table[other, item] == identity)
               for item in elements}
    return elements, table, inverse


def load_matrix(data, elements):
    raw = data.get("matrix")
    if not isinstance(raw, list) or not raw or any(not isinstance(row, list) for row in raw):
        fail("matrix must be a nonempty square list")
    size = len(raw)
    if any(len(row) != size for row in raw):
        fail("matrix must be square")
    matrix = []
    for row in raw:
        converted = []
        for entry in row:
            if not isinstance(entry, dict) or any(label not in elements for label in entry):
                fail("matrix entries must map group elements to coefficients")
            coefficient = {}
            for label, value in entry.items():
                scalar = parse_scalar(value)
                if scalar != ZERO:
                    coefficient[label] = scalar
            converted.append(coefficient)
        matrix.append(converted)
    return matrix


def group_ring_product(left, right, elements, table):
    result = defaultdict(lambda: ZERO)
    for x, x_value in left.items():
        for y, y_value in right.items():
            label = table[x, y]
            result[label] = add(result[label], mul(x_value, y_value))
    return {label: value for label, value in result.items() if value != ZERO}


def matrix_product(left, right, elements, table):
    size = len(left)
    answer = [[{} for _ in range(size)] for _ in range(size)]
    for row in range(size):
        for column in range(size):
            total = {}
            for middle in range(size):
                term = group_ring_product(left[row][middle], right[middle][column], elements, table)
                for label, value in term.items():
                    total[label] = add(total.get(label, ZERO), value)
            answer[row][column] = {label: value for label, value in total.items() if value != ZERO}
    return answer


def matrix_trace_product(factors, increments):
    size = len(factors[0])
    total = ZERO
    for start in range(size):
        states = {start: ONE}
        for factor, increment in zip(factors, increments):
            next_states = defaultdict(lambda: ZERO)
            for row, value in states.items():
                for column in range(size):
                    coefficient = factor[row][column].get(increment, ZERO)
                    if coefficient != ZERO:
                        next_states[column] = add(next_states[column], mul(value, coefficient))
            states = next_states
        total = add(total, states.get(start, ZERO))
    return total


def canonical_tuple(values, centralizer, table):
    orbit = [tuple(table[x, value] for value in values) for x in centralizer]
    return min(orbit)


def representatives(length, centralizer, elements, table):
    return sorted({canonical_tuple(values, centralizer, table)
                   for values in product(elements, repeat=length)})


def weight(values, twist, matrix, table, inverse):
    cyclic = list(values[1:]) + [table[twist, values[0]]]
    increments = [table[inverse[left], right] for left, right in zip(values, cyclic)]
    return matrix_trace_product([matrix] * len(increments), increments)


def verify_twist(twist, elements, table, inverse, matrix, maximum):
    centralizer = [x for x in elements if table[x, twist] == table[twist, x]]
    counts = []
    for dimension in range(maximum + 1):
        tuples = representatives(dimension + 1, centralizer, elements, table)
        weights = {values: weight(values, twist, matrix, table, inverse) for values in tuples}
        total = ZERO
        for value in weights.values():
            total = add(total, value)
        trace = ZERO
        for index in range(len(matrix)):
            for label in {table[table[x, twist], inverse[x]] for x in elements}:
                trace = add(trace, matrix[index][index].get(label, ZERO))
        if total != trace:
            fail(f"total-weight identity fails for twist {twist!r}, dimension {dimension}")
        for values, value in weights.items():
            rotated = tuple(list(values[1:]) + [table[twist, values[0]]])
            rotated = canonical_tuple(rotated, centralizer, table)
            if value != weights[rotated]:
                fail(f"twisted rotation fails for twist {twist!r}, tuple {values!r}")
        if dimension:
            short = representatives(dimension, centralizer, elements, table)
            for values in short:
                short_weight = weight(values, twist, matrix, table, inverse)
                for slot in range(dimension + 1):
                    inserted = ZERO
                    for item in elements:
                        expanded = values[:slot] + (item,) + values[slot:]
                        inserted = add(inserted, weight(expanded, twist, matrix, table, inverse))
                    if inserted != short_weight:
                        fail(f"insertion identity fails for twist {twist!r}, dimension {dimension}, slot {slot}")
        counts.append(len(tuples))
    return counts


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    elements, table, inverse = load_group(data)
    matrix = load_matrix(data, elements)
    if matrix_product(matrix, matrix, elements, table) != matrix:
        fail("matrix is not an idempotent in the supplied group algebra")
    twists = data.get("twists")
    maximum = data.get("max_dimension")
    if not isinstance(twists, list) or not twists or any(twist not in elements for twist in twists):
        fail("twists must be a nonempty list of group elements")
    if not isinstance(maximum, int) or not 0 <= maximum <= 6:
        fail("max_dimension must be an integer from 0 through 6")
    tuple_counts = {twist: verify_twist(twist, elements, table, inverse, matrix, maximum)
                    for twist in twists}
    print(f"ACCEPT group_order={len(elements)} matrix_size={len(matrix)} max_dimension={maximum} tuple_counts={tuple_counts}")


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: check_cyclic_trace.py CERTIFICATE.json")
        main(sys.argv[1])
    except (OSError, ValueError, json.JSONDecodeError, ZeroDivisionError) as error:
        print(f"REJECT {error}")
        sys.exit(2)
