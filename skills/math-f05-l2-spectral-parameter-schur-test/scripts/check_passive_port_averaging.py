#!/usr/bin/env python3
"""Exact finite two-port replay of the closure/averaging algebra on source pp. 6--7.

The input is deliberately restricted to a real symmetric 2-by-2 unitary
scattering matrix.  It checks the algebra after the passive-resolvent setup;
it is not a checker for that setup, nor for localization.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def q(x):
    return Q(str(x))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def conj(x):
    return (x[0], -x[1])


def abs2(x):
    return x[0] * x[0] + x[1] * x[1]


def div(x, y):
    d = abs2(y)
    if d == 0:
        raise ValueError("a required closing denominator is zero")
    z = mul(x, conj(y))
    return (z[0] / d, z[1] / d)


def fmt(x):
    return f"{x[0]}{'+' if x[1] >= 0 else ''}{x[1]}i"


def main(path):
    data = json.loads(Path(path).read_text())
    s = [[q(v) for v in row] for row in data["S"]]
    if len(s) != 2 or any(len(row) != 2 for row in s):
        raise ValueError("S must be a 2-by-2 real matrix")
    if s[0][1] != s[1][0]:
        raise ValueError("S must be symmetric")
    if any(sum(s[i][k] * s[j][k] for k in range(2)) != (1 if i == j else 0)
           for i in range(2) for j in range(2)):
        raise ValueError("S must be exactly unitary (real orthogonal in this replay)")
    values = [q(v) for v in data["closing_values"]]
    probs = [q(v) for v in data["probabilities"]]
    if len(values) == 0 or len(values) != len(probs) or any(p <= 0 for p in probs):
        raise ValueError("closing values require equally many positive probabilities")
    if sum(probs) != 1:
        raise ValueError("probabilities must sum to one")
    f = q(data["retained_value"])
    a, u, b = s[0][0], s[0][1], s[1][1]
    open_energy = u * u * f * f
    gammas = []
    for w in values:
        # Source (3.6), for real w: z=(w+i)/(w-i), gamma=z/(1-z b).
        z = div((w, Q(1)), (w, Q(-1)))
        if abs2(z) != 1:
            raise ValueError("Cayley closing parameter did not lie on the unit circle")
        gamma = div(z, sub((Q(1), Q(0)), (z[0] * b, z[1] * b)))
        closed_s = add((a, Q(0)), (gamma[0] * u * u, gamma[1] * u * u))
        if abs2(closed_s) != 1:
            raise ValueError("closed one-port scattering amplitude is not unitary")
        closed_energy = Q(0)  # A one-port Dirichlet energy is identically zero.
        # The exact scalar specialization of the identity in the proof of (3.7).
        source_rhs = -2 * gamma[0] * u * u * a * f * f - abs2(gamma) * (u * u * f) ** 2
        if closed_energy - open_energy != source_rhs:
            raise ValueError("the exact (3.7) energy identity failed")
        gammas.append(gamma)
    mu = (sum(p * g[0] for p, g in zip(probs, gammas)),
          sum(p * g[1] for p, g in zip(probs, gammas)))
    mean_closed = Q(0)
    # The source bound has an absolute value of the conditional mean.  To keep
    # the checker wholly rational, it certifies the useful zero-mean branch.
    if mu != (Q(0), Q(0)):
        raise ValueError("this exact replay is restricted to a zero conditional mean")
    if mean_closed > open_energy:
        raise ValueError("zero-mean conditional comparison failed")
    print("verified: exact two-port passive closure/averaging replay")
    print(f"open_energy={open_energy}; mean_closed_energy={mean_closed}; mu={fmt(mu)}")


try:
    raise SystemExit(main(sys.argv[1]))
except (IndexError, KeyError, TypeError, ValueError) as exc:
    print(f"rejected: {exc}", file=sys.stderr)
    raise SystemExit(2)
