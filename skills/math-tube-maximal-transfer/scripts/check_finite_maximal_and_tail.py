#!/usr/bin/env python3
"""Check explicit positive averaging and analytic norm-transfer inputs."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
import json
from math import factorial
from pathlib import Path


def q(value):
    if type(value) not in (int, str):
        raise ValueError("numeric inputs must be integers or exact rational strings")
    return Fraction(value)


def exact_layer_cake_cubic(observations):
    masses = Counter()
    for value, weight in observations:
        masses[value] += weight
    live = sum((weight for value, weight in masses.items() if value > 0), Fraction())
    last = Fraction()
    integral = Fraction()
    for level in sorted(value for value in masses if value > 0):
        integral += live * (level**3 - last**3)
        live -= masses[level]
        last = level
    return integral


def positive_averaging(data):
    measure = [q(weight) for weight in data["atom_weights"]]
    field = [abs(q(value)) for value in data["field"]]
    if not measure or len(measure) != len(field) or any(weight <= 0 for weight in measure):
        raise ValueError("require positive atom weights and a matching nonempty field")

    observations = []
    load = [Fraction() for _ in measure]
    for group in data["directions"]:
        weight = q(group["measure"])
        tubes = [[q(value) for value in row] for row in group["tubes"]]
        if weight < 0:
            raise ValueError("direction measure must be nonnegative")
        for row in tubes:
            if len(row) != len(measure) or any(value < 0 for value in row) or sum(row) != 1:
                raise ValueError("each tube must be a nonnegative probability row on the atoms")
        maximum = max((sum(value*field[i] for i, value in enumerate(row)) for row in tubes), default=Fraction())
        observations.append((maximum, weight))
        for i in range(len(measure)):
            load[i] += weight * max((row[i] for row in tubes), default=Fraction())

    load_ratios = [mass / weight for mass, weight in zip(load, measure, strict=True)]
    bound = max(load_ratios)
    input_cube = sum((value**3 * weight for value, weight in zip(field, measure, strict=True)), Fraction())
    output_cube = sum((value**3 * weight for value, weight in observations), Fraction())
    by_layers = exact_layer_cake_cubic(observations)
    if output_cube != by_layers or output_cube > bound * input_cube:
        raise ArithmeticError("positive averaging or layer-cake certificate failed")
    return {
        "input_norm_cubed": str(input_cube),
        "output_norm_cubed": str(output_cube),
        "layer_integral": str(by_layers),
        "operator_norm_cubed_bound": str(bound),
        "direction_maxima": [str(value) for value, _ in observations],
    }


def log_tail(data):
    output = q(data["output_exponent"])
    growth = q(data["power_growth"])
    profile = [q(value) for value in data["log_coefficients"]]
    gap = output - growth
    if output <= 0 or gap <= 0 or not profile or any(value < 0 for value in profile):
        raise ValueError("require a positive output exponent, positive gap and nonnegative log coefficients")
    integrals = [value * factorial(j) / gap**(j+1) for j, value in enumerate(profile)]
    raw = sum(integrals, Fraction())
    return {"exponent_gap": str(gap), "profile_integral": str(raw), "layer_cake_bound": str(output * raw)}


def mixed_exponents(data):
    b = q(data["output_exponent"])
    a = None if data["input_exponent"] == "infinity" else q(data["input_exponent"])
    if b <= 3 or (a is not None and a <= 1):
        raise ValueError("require output exponent b > 3 and input exponent a > 1")
    conjugate = Fraction(1) if a is None else a / (a-1)
    if b <= 2*conjugate:
        raise ValueError("require the strict inequality b > 2a'")
    if a is None or a >= b:
        return {"route": "diagonal-and-finite-measure", "diagonal_exponent": str(b)}
    r = 1 + b / conjugate
    theta = r / b
    if not (r > 3 and 0 < theta < 1 and theta/r == 1/b and 1-theta+theta/r == 1/a):
        raise ArithmeticError("interpolation identities failed")
    return {"route": "interpolation", "diagonal_exponent": str(r), "interpolation_weight": str(theta)}


MODES = {"positive-averaging": positive_averaging, "log-tail": log_tail, "mixed-exponents": mixed_exponents}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        result = MODES[data["mode"]](data)
    except (OSError, TypeError, KeyError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
