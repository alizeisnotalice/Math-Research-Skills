#!/usr/bin/env python3
"""Check finite actions of the common Virasoro loop-mode construction exactly."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rational(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} is not rational") from error


def matrix(value, name):
    if not isinstance(value, list) or not value or not all(isinstance(row, list) for row in value):
        raise ValueError(f"{name} must be a nonempty matrix")
    n = len(value)
    if any(len(row) != n for row in value):
        raise ValueError(f"{name} must be square")
    return [[rational(entry, f"{name}[{i}][{j}]") for j, entry in enumerate(row)] for i, row in enumerate(value)]


def zero(n):
    return [[Fraction(0) for _ in range(n)] for _ in range(n)]


def identity(n):
    result = zero(n)
    for i in range(n):
        result[i][i] = 1
    return result


def transpose(a):
    return [list(row) for row in zip(*a)]


def add(a, b, scale=1):
    return [[a[i][j] + scale * b[i][j] for j in range(len(a))] for i in range(len(a))]


def multiply(a, b):
    n = len(a)
    return [[sum((a[i][k] * b[k][j] for k in range(n)), Fraction(0)) for j in range(n)] for i in range(n)]


def matvec(a, v):
    return [sum((a[i][j] * v[j] for j in range(len(v))), Fraction(0)) for i in range(len(a))]


def is_zero(a):
    return all(entry == 0 for row in a for entry in row)


def determinant(a):
    a = [row[:] for row in a]
    sign = 1
    result = Fraction(1)
    for column in range(len(a)):
        pivot = next((row for row in range(column, len(a)) if a[row][column] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            sign *= -1
        pivot_value = a[column][column]
        result *= pivot_value
        for row in range(column + 1, len(a)):
            factor = a[row][column] / pivot_value
            for j in range(column, len(a)):
                a[row][j] -= factor * a[column][j]
    return sign * result


def vectors_add(left, right, scale=1):
    return [left[i] + scale * right[i] for i in range(len(left))]


def apply_l0(state, mu, r):
    """Apply z*d/dz + 1/2 + mu + R*z to a finite Laurent state."""
    n = len(mu)
    result = {}
    for index, vector in state.items():
        diagonal = matvec(add(mu, identity(n), Fraction(index) + Fraction(1, 2)), vector)
        raised = matvec(r, vector)
        result[index] = vectors_add(result.get(index, [Fraction(0)] * n), diagonal)
        result[index + 1] = vectors_add(result.get(index + 1, [Fraction(0)] * n), raised)
    return {index: vector for index, vector in result.items() if any(vector)}


def apply_ell(k, state, mu, r):
    current = state
    for _ in range(k):
        current = {index + 1: vector for index, vector in apply_l0(current, mu, r).items()}
    return apply_l0(current, mu, r)


def state_add(left, right, scale=1):
    result = {index: vector[:] for index, vector in left.items()}
    for index, vector in right.items():
        result[index] = vectors_add(result.get(index, [Fraction(0)] * len(vector)), vector, scale)
        if not any(result[index]):
            del result[index]
    return result


def serialise_state(state):
    return {str(index): [str(x) for x in vector] for index, vector in sorted(state.items())}


def check(data):
    required = {"pairing", "mu", "R", "modes", "input_modes"}
    if set(data) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    eta = matrix(data["pairing"], "pairing")
    mu = matrix(data["mu"], "mu")
    r = matrix(data["R"], "R")
    n = len(eta)
    if len(mu) != n or len(r) != n:
        raise ValueError("pairing, mu, and R must have the same dimension")
    if eta != transpose(eta):
        raise ValueError("pairing must be symmetric")
    if determinant(eta) == 0:
        raise ValueError("pairing must be nondegenerate")
    if not is_zero(add(multiply(transpose(mu), eta), multiply(eta, mu))):
        raise ValueError("mu is not skew-adjoint for pairing")
    if not is_zero(add(multiply(transpose(r), eta), multiply(eta, r), -1)):
        raise ValueError("R is not self-adjoint for pairing")
    if not is_zero(add(add(multiply(mu, r), multiply(r, mu), -1), r, -1)):
        raise ValueError("[mu,R] != R")
    modes = data["modes"]
    inputs = data["input_modes"]
    if not isinstance(modes, list) or not modes or any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in modes):
        raise ValueError("modes must be a nonempty list of nonnegative integers")
    if len(set(modes)) != len(modes):
        raise ValueError("modes must not repeat")
    if not isinstance(inputs, list) or not inputs or any(isinstance(x, bool) or not isinstance(x, int) for x in inputs):
        raise ValueError("input_modes must be a nonempty list of integers")
    relations = []
    action_terms = 0
    for a in modes:
        for b in modes:
            if a + b not in modes:
                continue
            for input_index in inputs:
                for basis_index in range(n):
                    start = {input_index: [Fraction(int(i == basis_index)) for i in range(n)]}
                    left = apply_ell(a, apply_ell(b, start, mu, r), mu, r)
                    right = apply_ell(b, apply_ell(a, start, mu, r), mu, r)
                    target = apply_ell(a + b, start, mu, r)
                    residual = state_add(state_add(left, right, -1), target, -(b - a))
                    if residual:
                        raise ValueError(
                            "Witt relation failed for "
                            f"[ell_{a},ell_{b}] = ({b}-{a}) ell_{a + b} at mode {input_index}, basis {basis_index}: "
                            f"{serialise_state(residual)}"
                        )
                    action_terms += len(target)
            relations.append(f"[ell_{a},ell_{b}]=({b - a})ell_{a + b}")
    if not relations:
        raise ValueError("modes contain no pair whose sum is also declared")
    return {
        "status": "accepted",
        "dimension": n,
        "pairing_determinant": str(determinant(eta)),
        "mode_definition": "ell_k=ell_0(z ell_0)^k, ell_0=z*d/dz+1/2+mu+R*z",
        "checked_relations": relations,
        "tested_input_modes": inputs,
        "exact_target_action_terms": action_terms,
        "boundary": (
            "Checks finite Laurent-vector actions and structural adjoint/commutator hypotheses only. "
            "It does not quantize the Hamiltonian, establish coefficientwise finiteness of a potential, "
            "or prove Virasoro constraints."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.certificate.read_text())
        if not isinstance(payload, dict):
            raise ValueError("certificate must be a JSON object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
