#!/usr/bin/env python3
"""Exact finite certificates for the two integer-spectrum filter templates.

This checks rational polynomial identities on a supplied finite diagonal count
operator.  It deliberately does not attempt the sources' eventual asymptotic
degree, norm, circuit, or product-projection conclusions.
"""

import argparse
import json
from fractions import Fraction


def add(left, right):
    answer = [Fraction(0)] * max(len(left), len(right))
    for index, value in enumerate(left):
        answer[index] += value
    for index, value in enumerate(right):
        answer[index] += value
    return answer


def mul(left, right):
    answer = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i + j] += x * y
    return answer


def scale(poly, factor):
    return [factor * value for value in poly]


def evaluate(poly, value):
    answer = Fraction(0)
    for coefficient in reversed(poly):
        answer = answer * value + coefficient
    return answer


def chebyshev(degree):
    if degree < 0:
        raise ValueError("chebyshev_degree must be nonnegative")
    if degree == 0:
        return [Fraction(1)]
    old, new = [Fraction(1)], [Fraction(0), Fraction(1)]
    for _ in range(1, degree):
        old, new = new, add(scale(mul([Fraction(0), Fraction(1)], new), 2), scale(old, -1))
    return new


def compose_affine(poly, constant, linear):
    answer = [Fraction(0)]
    for coefficient in reversed(poly):
        answer = add(mul(answer, [constant, linear]), [coefficient])
    return answer


def roots(count):
    answer = [Fraction(1)]
    for integer in range(1, count + 1):
        answer = mul(answer, [Fraction(1), Fraction(-1, integer)])
    return answer


def weighted_norm(poly, dimension):
    return sum(abs(coefficient) * dimension**degree for degree, coefficient in enumerate(poly))


def integer(data, key):
    value = data[key]
    if type(value) is not int:
        raise ValueError(f"{key} must be an integer")
    return value


def product_filter(data):
    dimension = integer(data, "N")
    root_count = integer(data, "root_count")
    upper_count = integer(data, "upper_count")
    degree = integer(data, "chebyshev_degree")
    if dimension <= 0 or root_count <= 0 or upper_count < 2 * root_count:
        raise ValueError("require N>0, root_count>0, and upper_count>=2*root_count")
    affine = (Fraction(upper_count + root_count, upper_count - root_count),
              Fraction(-2, upper_count - root_count))
    factor = compose_affine(chebyshev(degree), *affine)
    denominator = evaluate(factor, 0)
    if denominator == 0:
        raise ValueError("the normalized Chebyshev denominator is zero")
    return scale(mul(roots(root_count), factor), 1 / denominator), upper_count, dimension


def regular_filter(data):
    dimension = integer(data, "m")
    root_count = integer(data, "root_count")
    cutoff = integer(data, "R")
    degree = integer(data, "chebyshev_degree")
    if dimension <= 0 or root_count <= 0 or cutoff > dimension or 2 * root_count > cutoff:
        raise ValueError("require m>0, 0<root_count<=R/2, and R<=m")
    affine = (Fraction(cutoff + root_count, cutoff - root_count),
              Fraction(-2, cutoff - root_count))
    factor = compose_affine(chebyshev(degree), *affine)
    denominator = evaluate(factor, 0)
    if denominator == 0:
        raise ValueError("the normalized Chebyshev denominator is zero")
    return scale(mul(roots(root_count), factor), 1 / denominator), cutoff, dimension


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", help="JSON case with template product or regular")
    args = parser.parse_args()
    with open(args.case, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("case must be a JSON object")
    template = data["template"]
    if template == "product":
        polynomial, count_bound, dimension = product_filter(data)
    elif template == "regular":
        polynomial, count_bound, dimension = regular_filter(data)
    else:
        raise ValueError("template must be product or regular")
    spectrum = data.get("spectrum", range(count_bound + 1))
    if not isinstance(spectrum, (list, range)) or any(
        type(value) is not int or value < 0 or value > count_bound for value in spectrum
    ):
        raise ValueError("spectrum must consist of integer counts in the stated finite range")
    values = [evaluate(polynomial, Fraction(value)) for value in spectrum]
    if evaluate(polynomial, 0) != 1:
        raise ValueError("normalization check failed: p(0) is not one")
    if not all(evaluate(polynomial, integer) == 0 for integer in range(1, integer(data, "root_count") + 1)):
        raise ValueError("root check failed at a declared positive integer")
    # For the diagonal count operator H=diag(spectrum), this is exactly the
    # diagonal of p(H), so no floating-point spectral approximation is used.
    diagonal = [str(value) for value in values]
    print("exact finite integer-spectrum filter: PASS")
    print(f"template={template}; degree={len(polynomial) - 1}; count_bound={count_bound}")
    print(f"weighted_coefficient_norm={weighted_norm(polynomial, dimension)}")
    print("p(H)_diagonal=" + ",".join(diagonal))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, ZeroDivisionError) as error:
        raise SystemExit(f"invalid certificate: {error}") from None
