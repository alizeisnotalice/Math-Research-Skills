#!/usr/bin/env python3
"""Exact finite weighted Schur certificate in rational arithmetic.

For T f(i)=sum_j K(i,j) f(j) target_mass(j), this verifies the two
absolute-mass bounds used by the finite Schur argument.  It reports the
rigorous squared norm certificate R*C, not a numerical singular value.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def q(x):
    return Q(str(x))


def main(path):
    data = json.loads(Path(path).read_text())
    source = [q(x) for x in data["source_masses"]]
    target = [q(x) for x in data["target_masses"]]
    kernel = [[q(x) for x in row] for row in data["kernel"]]
    if not source or not target or any(x <= 0 for x in source + target):
        raise ValueError("source and target masses must be nonempty and positive")
    if len(kernel) != len(source) or any(len(row) != len(target) for row in kernel):
        raise ValueError("kernel dimensions do not match the two mass lists")
    r_declared, c_declared = q(data["row_bound"]), q(data["column_bound"])
    rows = [sum(abs(kernel[i][j]) * target[j] for j in range(len(target)))
            for i in range(len(source))]
    cols = [sum(abs(kernel[i][j]) * source[i] for i in range(len(source)))
            for j in range(len(target))]
    r, c = max(rows), max(cols)
    if r > r_declared:
        raise ValueError(f"row bound fails: observed {r} > declared {r_declared}")
    if c > c_declared:
        raise ValueError(f"column bound fails: observed {c} > declared {c_declared}")
    print("verified: finite weighted Schur certificate")
    print(f"R={r}; C={c}; rigorous_norm_squared_bound={r*c}")


try:
    raise SystemExit(main(sys.argv[1]))
except (IndexError, KeyError, TypeError, ValueError) as exc:
    print(f"rejected: {exc}", file=sys.stderr)
    raise SystemExit(2)
