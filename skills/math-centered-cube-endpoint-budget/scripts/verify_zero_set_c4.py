#!/usr/bin/env python3
"""Evaluate the zero-set C4 reduction for a supplied rational spline kernel.

This is a finite exact-arithmetic check of K(x)=0 and selected nonnegative
second-difference summands.  It does not certify C1 or the full C4 integral.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def q(value: str | int) -> Fraction:
    return Fraction(value)


def spline(value: Fraction) -> Fraction:
    radius = abs(value)
    if radius <= 1:
        return (4 - 6 * radius * radius + 3 * radius**3) / 6
    if radius <= 2:
        return (2 - radius) ** 3 / 6
    return Fraction()


def coefficient(spec: dict, i: int, j: int) -> Fraction:
    return q(spec["a"].get(f"{max(abs(i), abs(j))},{min(abs(i), abs(j))}", "0"))


def zero_set_second_difference(center: Fraction, values: list[Fraction]) -> Fraction:
    """Check the C1 premise behind the zero-set reduction."""
    if center != 0:
        raise ValueError(f"zero-set reduction requires K(x)=0, received {center}")
    if min(values) < 0:
        raise ValueError(f"C1 premise fails for sampled values: {values}")
    return sum(values)


def kernel(spec: dict, u: Fraction, v: Fraction) -> Fraction:
    radius = abs(u) + abs(v)
    if radius < q(spec["R"]):
        # This script deliberately handles the exact rational, zero-set part.
        # The supplied certificate has nonintegral alpha, so the singular term
        # cannot be represented by Fraction when it is nonzero.
        raise ValueError("point lies in the non-rational singular support")
    total = Fraction()
    h = q(spec["h"])
    n = int(spec["N"])
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            total += coefficient(spec, i, j) * spline(u / h - i) * spline(v / h - j)
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--u", default="3")
    parser.add_argument("--v", default="1")
    parser.add_argument("--step", action="append")
    parser.add_argument("--self-test", action="store_true",
                        help="exercise the exact positive and negative premise checks")
    args = parser.parse_args()
    spec = json.loads(args.certificate.read_text(encoding="utf-8"))
    u, v = q(args.u), q(args.v)
    center = kernel(spec, u, v)
    if center != 0:
        raise SystemExit(f"expected a zero-set point, obtained K={center}")
    checks = []
    for step_text in args.step or ["1/32", "1/4", "1/2", "1"]:
        step = q(step_text)
        if step <= 0:
            parser.error("each step must be positive")
        values = [
            kernel(spec, u + step, v), kernel(spec, u - step, v),
            kernel(spec, u, v + step), kernel(spec, u, v - step),
        ]
        second_difference_sum = zero_set_second_difference(center, values)
        checks.append({"step": str(step), "values": [str(value) for value in values],
                       "second_difference_sum": str(second_difference_sum)})
    result = {"point": [str(u), str(v)], "K": str(center), "checks": checks}
    if args.self_test:
        assert zero_set_second_difference(Fraction(), [Fraction(2), Fraction(3)]) == 5
        try:
            zero_set_second_difference(Fraction(), [Fraction(1), Fraction(-1)])
        except ValueError:
            result["negative_premise_rejected"] = True
        else:
            raise AssertionError("negative C1 sample was accepted")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
