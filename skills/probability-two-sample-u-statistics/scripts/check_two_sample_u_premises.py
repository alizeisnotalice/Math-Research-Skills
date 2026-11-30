#!/usr/bin/env python3
"""Certify finite-support s1=s2=1 premises of Chang--Shao--Zhou Theorem 2.2."""

from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path


def q(value):
    return Fraction(str(value))


def display(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def expectation(weights, values):
    return sum((weight * value for weight, value in zip(weights, values)), Fraction())


def variance(weights, values, mean):
    return expectation(weights, [(value - mean) ** 2 for value in values])


def population(payload):
    x = payload["x_distribution"]
    y = payload["y_distribution"]
    labels_x, labels_y = x["support"], y["support"]
    wx, wy = [q(value) for value in x["weights"]], [q(value) for value in y["weights"]]
    if not labels_x or not labels_y or len(labels_x) != len(wx) or len(labels_y) != len(wy):
        raise ValueError("each support must be nonempty and match its weights")
    if len(set(labels_x)) != len(labels_x) or len(set(labels_y)) != len(labels_y):
        raise ValueError("support labels must be distinct")
    if any(weight <= 0 for weight in [*wx, *wy]) or sum(wx) != 1 or sum(wy) != 1:
        raise ValueError("weights must be strictly positive and sum to one")
    table = payload["kernel"]
    if len(table) != len(labels_x) or any(len(row) != len(labels_y) for row in table):
        raise ValueError("kernel shape must equal the two support sizes")
    h = [[q(value) for value in row] for row in table]
    theta = sum((wx[i] * wy[j] * h[i][j] for i in range(len(wx)) for j in range(len(wy))), Fraction())
    h1 = [expectation(wy, row) for row in h]
    h2 = [expectation(wx, [h[i][j] for i in range(len(wx))]) for j in range(len(wy))]
    sigma1, sigma2 = variance(wx, h1, theta), variance(wy, h2, theta)
    if sigma1 <= 0 or sigma2 <= 0:
        raise ValueError("both first-projection variances must be positive")
    return labels_x, labels_y, wx, wy, h, theta, h1, h2, sigma1, sigma2


def sample_ledger(labels_x, labels_y, h, sample_x, sample_y, theta):
    x_index, y_index = {label: i for i, label in enumerate(labels_x)}, {label: j for j, label in enumerate(labels_y)}
    try:
        ix, iy = [x_index[label] for label in sample_x], [y_index[label] for label in sample_y]
    except KeyError as error:
        raise ValueError(f"sample label is absent from its support: {error.args[0]}") from error
    n1, n2 = len(ix), len(iy)
    if n1 < 2 or n2 < 2:
        raise ValueError("both samples need at least two observations for jackknife variances")
    observed = [[h[i][j] for j in iy] for i in ix]
    u = sum((value for row in observed for value in row), Fraction()) / (n1 * n2)
    qi = [sum(row, Fraction()) / n2 for row in observed]
    pj = [sum((observed[i][j] for i in range(n1)), Fraction()) / n1 for j in range(n2)]
    mean_q, mean_p = sum(qi, Fraction()) / n1, sum(pj, Fraction()) / n2
    hat_sigma1 = sum(((value - mean_q) ** 2 for value in qi), Fraction()) / (n1 - 1)
    hat_sigma2 = sum(((value - mean_p) ** 2 for value in pj), Fraction()) / (n2 - 1)
    hat_sigma = hat_sigma1 / n1 + hat_sigma2 / n2
    if hat_sigma <= 0:
        raise ValueError("leave-one-out jackknife variance is zero")
    return dict(n1=n1, n2=n2, u=u, qi=qi, pj=pj, hat_sigma1=hat_sigma1,
                hat_sigma2=hat_sigma2, hat_sigma=hat_sigma,
                studentized_square=(u - theta) ** 2 / hat_sigma)


def encode(item):
    if isinstance(item, Fraction):
        return display(item)
    if isinstance(item, list):
        return [encode(value) for value in item]
    if isinstance(item, dict):
        return {name: encode(value) for name, value in item.items()}
    return item


def certify(payload):
    labels_x, labels_y, wx, wy, h, theta, h1, h2, sigma1, sigma2 = population(payload)
    c0, kappa = q(payload["condition_2_7"]["c0"]), q(payload["condition_2_7"]["kappa"])
    if c0 < 1 or kappa < 0:
        raise ValueError("condition (2.7) requires c0 >= 1 and kappa >= 0")
    sigma_total = sigma1 + sigma2
    violations = []
    for i, j in itertools.product(range(len(labels_x)), range(len(labels_y))):
        left = (h[i][j] - theta) ** 2
        right = c0 * (kappa * sigma_total + (h1[i] - theta) ** 2 + (h2[j] - theta) ** 2)
        if left > right:
            violations.append({"x": labels_x[i], "y": labels_y[j], "left": display(left), "right": display(right)})
    if violations:
        return {"accepted": False, "reason": "condition (2.7) fails on finite support", "violations": violations}, 2
    v1cubed = expectation(wx, [abs(value - theta) ** 3 for value in h1])
    v2cubed = expectation(wy, [abs(value - theta) ** 3 for value in h2])
    sample = sample_ledger(labels_x, labels_y, h, payload["x_sample"], payload["y_sample"], theta)
    as_value = max(c0 * kappa, c0 + 1)
    range_sixths = {
        "x_projection": sigma1 ** 3 * sample["n1"] / v1cubed ** 2,
        "y_projection": sigma2 ** 3 * sample["n2"] / v2cubed ** 2,
        "jackknife": Fraction(sample["n1"] * sample["n2"], sample["n1"] + sample["n2"]) / as_value,
    }
    return encode({
        "accepted": True,
        "scope": "finite-support s1=s2=1 premise and sample ledger only",
        "source": "Chang--Shao--Zhou (2016), Theorem 2.2, equations (2.3)--(2.8), physical pp. 5--7",
        "theta": theta,
        "projection_variance_x": sigma1,
        "projection_variance_y": sigma2,
        "third_absolute_moment_x": v1cubed,
        "third_absolute_moment_y": v2cubed,
        "condition_2_7": "verified on every finite-support pair",
        "a_s": as_value,
        "range_term_sixth_powers": range_sixths,
        "sample": sample,
        "not_certified": "The universal constants C,c, arbitrary kernel orders, population inference from a sample, and a Cramer relative-tail approximation."
    }), 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result, code = certify(json.loads(args.input.read_text()))
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        result, code = {"accepted": False, "reason": str(error)}, 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    raise SystemExit(code)


if __name__ == "__main__":
    main()
