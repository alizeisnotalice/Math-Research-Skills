#!/usr/bin/env python3
"""Certify one exact finite Hattori--Stallings class coefficient."""
from __future__ import annotations

from pathlib import Path
import json
import sys

from check_cyclic_trace import (ZERO, add, load_group, load_matrix, matrix_product,
                                parse_scalar)


def fail(message):
    raise ValueError(message)


def conjugacy_class(element, elements, table, inverse):
    return {table[table[x, element], inverse[x]] for x in elements}


def class_coefficient(matrix, conjugacy):
    total = ZERO
    for index in range(len(matrix)):
        for label in conjugacy:
            total = add(total, matrix[index][index].get(label, ZERO))
    return total


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    elements, table, inverse = load_group(data)
    matrix = load_matrix(data, elements)
    if matrix_product(matrix, matrix, elements, table) != matrix:
        fail("matrix is not an idempotent in the supplied group algebra")
    element = data.get("class_representative")
    if element not in elements:
        fail("class_representative must be a group element")
    expected = parse_scalar(data.get("expected_class_coefficient"))
    conjugacy = conjugacy_class(element, elements, table, inverse)
    actual = class_coefficient(matrix, conjugacy)
    if actual != expected:
        fail(f"Hattori--Stallings coefficient for {element!r} is {actual!r}, expected {expected!r}")
    print("ACCEPT "
          f"group_order={len(elements)} class_size={len(conjugacy)} "
          f"class_representative={element!r} class_coefficient={actual!r}")


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: check_hattori_stallings_coefficient.py CERTIFICATE.json")
        main(sys.argv[1])
    except (OSError, ValueError, json.JSONDecodeError, ZeroDivisionError) as error:
        print(f"REJECT {error}")
        sys.exit(2)
