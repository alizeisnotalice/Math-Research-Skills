#!/usr/bin/env python3
"""Check the quadratic determinant formula on a finite integral group algebra."""

import json
import sys
from pathlib import Path


def add_poly(left, right):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + coefficient
        if result[monomial] == 0:
            del result[monomial]
    return result


def scale_poly(poly, scalar):
    return {monomial: scalar * coefficient for monomial, coefficient in poly.items() if scalar * coefficient}


def mul_poly(left, right):
    result = {}
    for first, first_coefficient in left.items():
        for second, second_coefficient in right.items():
            monomial = tuple(x + y for x, y in zip(first, second))
            result[monomial] = result.get(monomial, 0) + first_coefficient * second_coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def quadratic(form, linear_forms):
    result = {}
    for index, coefficient in enumerate(form["diagonal"]):
        result = add_poly(result, scale_poly(mul_poly(linear_forms[index], linear_forms[index]), coefficient))
    for (left, right), coefficient in form["off_diagonal"].items():
        result = add_poly(result, scale_poly(mul_poly(linear_forms[left], linear_forms[right]), coefficient))
    return result


def parse(data):
    elements = data.get("elements")
    multiplication = data.get("multiplication")
    trace = data.get("trace")
    determinant = data.get("determinant")
    unit = data.get("unit")
    if not isinstance(elements, list) or not elements or len(set(elements)) != len(elements):
        raise ValueError("elements must be a nonempty list of distinct labels")
    size = len(elements)
    if not isinstance(unit, int) or unit not in range(size):
        raise ValueError("unit must be an element index")
    if not (isinstance(multiplication, list) and len(multiplication) == size and all(isinstance(row, list) and len(row) == size for row in multiplication)):
        raise ValueError("multiplication must be a square index table")
    if any(not isinstance(entry, int) or entry not in range(size) for row in multiplication for entry in row):
        raise ValueError("multiplication entries must be element indices")
    if multiplication[unit] != list(range(size)) or [row[unit] for row in multiplication] != list(range(size)):
        raise ValueError("unit must act as a two-sided identity")
    if any(
        multiplication[multiplication[left][right]][third] != multiplication[left][multiplication[right][third]]
        for left in range(size)
        for right in range(size)
        for third in range(size)
    ):
        raise ValueError("multiplication must be associative")
    if not (isinstance(trace, list) and isinstance(determinant, list) and len(trace) == size and len(determinant) == size):
        raise ValueError("trace and determinant must have one integer per element")
    if any(not isinstance(value, int) or isinstance(value, bool) for value in trace + determinant):
        raise ValueError("this exact checker accepts integer trace and determinant values")
    if determinant[unit] != 1 or trace[unit] != 2:
        raise ValueError("normalization requires trace(unit)=2 and determinant(unit)=1")
    if any(trace[multiplication[left][right]] != trace[multiplication[right][left]] for left in range(size) for right in range(size)):
        raise ValueError("trace must be symmetric on products")
    return size, multiplication, trace, determinant, unit


def verify(data):
    size, multiplication, trace, determinant, unit = parse(data)
    off_diagonal = {}
    for left in range(size):
        for right in range(left + 1, size):
            off_diagonal[left, right] = trace[left] * trace[right] - trace[multiplication[left][right]]
    form = {"diagonal": determinant, "off_diagonal": off_diagonal}
    dimension = 2 * size
    x_forms = [{tuple(1 if position == index else 0 for position in range(dimension)): 1} for index in range(size)]
    y_forms = [{tuple(1 if position == size + index else 0 for position in range(dimension)): 1} for index in range(size)]
    product_forms = [{} for _ in range(size)]
    for left in range(size):
        for right in range(size):
            product_index = multiplication[left][right]
            product_forms[product_index] = add_poly(product_forms[product_index], mul_poly(x_forms[left], y_forms[right]))
    left = quadratic(form, product_forms)
    right = mul_poly(quadratic(form, x_forms), quadratic(form, y_forms))
    # The symbolic multiplicativity check is the certificate.  The displayed
    # formula evaluated at the group-algebra unit is checked directly below.
    unit_value = determinant[unit]
    return {
        "verified": left == right and unit_value == 1,
        "elements": size,
        "multiplicativity_left_terms": len(left),
        "multiplicativity_right_terms": len(right),
        "unit_determinant": unit_value,
    }


def main():
    if len(sys.argv) != 2:
        print("usage: check_two_dimensional_determinant.py INPUT.json", file=sys.stderr)
        return 2
    try:
        result = verify(json.loads(Path(sys.argv[1]).read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
