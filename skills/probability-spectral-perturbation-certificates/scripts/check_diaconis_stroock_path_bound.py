#!/usr/bin/env python3
"""Exact finite replay of the Diaconis--Stroock single-chain path bound."""
import argparse
from fractions import Fraction
from sys import exit as sys_exit


def matvec(matrix, vector):
    return [sum(entry * value for entry, value in zip(row, vector)) for row in matrix]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_reversible(kernel, stationary):
    size = len(kernel)
    require(len(stationary) == size and all(weight > 0 for weight in stationary),
            "stationary law must have full support")
    require(all(len(row) == size and sum(row) == 1 for row in kernel),
            "kernel must be row-stochastic")
    require(sum(stationary) == 1, "stationary weights must sum to one")
    for left in range(size):
        for right in range(size):
            require(stationary[left] * kernel[left][right]
                    == stationary[right] * kernel[right][left],
                    f"detailed balance fails on ({left},{right})")


def path_congestion(kernel, stationary, paths):
    load = {}
    size = len(kernel)
    for start in range(size):
        for end in range(size):
            if start == end:
                continue
            path = paths[(start, end)]
            require(path[0] == start and path[-1] == end, "wrong path endpoints")
            edges = list(zip(path, path[1:]))
            require(len(set(edges)) == len(edges), "path repeats a directed edge")
            length = Fraction(0)
            for left, right in edges:
                conductance = stationary[left] * kernel[left][right]
                require(conductance > 0, "path uses a zero-conductance edge")
                length += 1 / conductance
            for edge in edges:
                load[edge] = load.get(edge, Fraction(0)) + length * stationary[start] * stationary[end]
    require(load, "at least one nonconstant path is needed")
    return max(load.values()), load


def birth_death_certificate():
    half, quarter = Fraction(1, 2), Fraction(1, 4)
    kernel = [
        [half, half, 0],
        [quarter, half, quarter],
        [0, half, half],
    ]
    stationary = [quarter, half, quarter]
    paths = {
        (0, 1): (0, 1), (1, 0): (1, 0),
        (1, 2): (1, 2), (2, 1): (2, 1),
        (0, 2): (0, 1, 2), (2, 0): (2, 1, 0),
    }
    verify_reversible(kernel, stationary)
    kappa, load = path_congestion(kernel, stationary, paths)
    require(kappa == 2 and set(load.values()) == {Fraction(2)},
            f"unexpected exact congestion: {load}")
    eigenpairs = [
        ([1, 1, 1], Fraction(1)),
        ([1, 0, -1], half),
        ([1, -1, 1], Fraction(0)),
    ]
    for vector, eigenvalue in eigenpairs:
        require(matvec(kernel, vector) == [eigenvalue * value for value in vector],
                f"exact eigenpair failed: {vector}")
    print("CASE=birth-death-3")
    print("REVERSIBLE=yes")
    print("KAPPA=2")
    print("SOURCE_GAP_LOWER=1/2")
    print("EXACT_SPECTRUM=0,1/2,1")
    print("RESULT=PASS: source bound equals the exact Poincare gap")


def nonreversible_rejection():
    third = Fraction(1, 3)
    kernel = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    try:
        verify_reversible(kernel, [third, third, third])
    except ValueError as error:
        print("CASE=directed-cycle-rejection")
        print(f"REJECT={error}")
        return 2
    raise AssertionError("nonreversible directed cycle was accepted")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=("birth-death-3", "directed-cycle-rejection"),
                        default="birth-death-3")
    choice = parser.parse_args().case
    if choice == "birth-death-3":
        birth_death_certificate()
        return 0
    return nonreversible_rejection()


if __name__ == "__main__":
    sys_exit(main())
