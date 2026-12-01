#!/usr/bin/env python3
"""Check a bounded two-star Monsky and Redei genus-sum certificate.

This program checks only a supplied finite instance of the combinatorial
calculation on physical pp. 6--8 of Bhargava--Burungale v2.  The external
genus-point implication and the resulting rational-point supply are inputs
outside this program's scope.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from pathlib import Path
from typing import Any, Iterable


MAX_PRIME = 10**8
MAX_NODES = 8


def integer(value: object, label: str) -> int:
    if isinstance(value, bool):
        raise ValueError(f"{label} must be an integer")
    try:
        result = int(str(value))
    except (TypeError, ValueError) as error:
        raise ValueError(f"{label} must be a base-10 integer") from error
    if str(result) != str(value):
        raise ValueError(f"{label} must use canonical base-10 notation")
    return result


def prime(value: object, label: str) -> int:
    result = integer(value, label)
    if result < 3 or result > MAX_PRIME or result % 2 == 0:
        raise ValueError(f"{label} must be an odd prime at most {MAX_PRIME}")
    divisor = 3
    while divisor * divisor <= result:
        if result % divisor == 0:
            raise ValueError(f"{label} is not prime")
        divisor += 2
    return result


def bit(numerator: int, denominator: int) -> int:
    residue = numerator % denominator
    if residue == 0:
        raise ValueError(f"Legendre numerator {numerator} is divisible by {denominator}")
    return 0 if pow(residue, (denominator - 1) // 2, denominator) == 1 else 1


def product(values: Iterable[int]) -> int:
    return math.prod(values)


def parse_prime_list(raw: object, label: str) -> tuple[int, ...]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{label} must be a nonempty list")
    return tuple(prime(value, f"{label}[{index}]") for index, value in enumerate(raw))


def matrix(primes: tuple[int, ...]) -> list[list[int]]:
    result = []
    for row_prime in primes:
        row = [0 if row_prime == column_prime else bit(column_prime, row_prime) for column_prime in primes]
        row[primes.index(row_prime)] = sum(row) % 2
        result.append(row)
    return result


def dot(left: list[int], right: tuple[int, ...]) -> int:
    return sum(a * b for a, b in zip(left, right, strict=True)) % 2


def monsky_kernel(primes: tuple[int, ...]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    relations = matrix(primes)
    y = [bit(-1, prime_value) for prime_value in primes]
    z = [bit(2, prime_value) for prime_value in primes]
    solutions = []
    for vector in itertools.product((0, 1), repeat=2 * len(primes)):
        a = vector[:len(primes)]
        b = vector[len(primes):]
        if all(
            dot(row, a) == y_value * b_value
            and dot(row, b) == (y_value * b_value + z_value * a_value) % 2
            for row, y_value, z_value, a_value, b_value in zip(relations, y, z, a, b, strict=True)
        ):
            solutions.append((a, b))
    return solutions


def nonsingular(rows: list[list[int]]) -> int:
    size = len(rows)
    if any(len(row) != size for row in rows):
        raise ValueError("Redei minor must be square")
    reduced = [row[:] for row in rows]
    for column in range(size):
        pivot = next((row for row in range(column, size) if reduced[row][column]), None)
        if pivot is None:
            return 0
        reduced[column], reduced[pivot] = reduced[pivot], reduced[column]
        for row in range(column + 1, size):
            if reduced[row][column]:
                reduced[row] = [left ^ right for left, right in zip(reduced[row], reduced[column], strict=True)]
    return 1


def redei_gamma(block: tuple[int, ...]) -> int:
    residue = product(block) % 8
    table = matrix(block)
    if residue in (3, 7):
        return nonsingular([row[1:] for row in table[1:]])
    if residue == 1:
        return nonsingular([row[1:] + [bit(2, prime_value)] for row, prime_value in zip(table, block, strict=True)])
    raise ValueError(f"Redei formula here requires block residue 1, 3, or 7, received {residue}")


def partitions(items: tuple[int, ...]) -> Iterable[tuple[tuple[int, ...], ...]]:
    if not items:
        yield ()
        return
    first, *tail = items
    for partition in partitions(tuple(tail)):
        yield ((first,),) + partition
        for index, block in enumerate(partition):
            yield partition[:index] + ((first,) + block,) + partition[index + 1:]


def genus_sum(primes: tuple[int, ...]) -> tuple[int, int]:
    contributing = 0
    for partition in partitions(primes):
        residues = sorted(product(block) % 8 for block in partition)
        if residues != [1] * (len(residues) - 2) + [3, 7]:
            continue
        if product(redei_gamma(block) for block in partition):
            contributing += 1
    return contributing, contributing % 2


def parse(raw: object) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    required = {"J", "K", "p0", "inserted", "edges", "expected"}
    if set(raw) != required:
        raise ValueError("input fields are J, K, p0, inserted, edges, expected")
    J = parse_prime_list(raw["J"], "J")
    K = parse_prime_list(raw["K"], "K")
    p0 = prime(raw["p0"], "p0")
    inserted = parse_prime_list(raw["inserted"], "inserted")
    edges_raw = raw["edges"]
    if not isinstance(edges_raw, list) or len(edges_raw) != len(inserted):
        raise ValueError("edges must have one two-prime edge for every inserted prime")
    edges = []
    for index, edge in enumerate(edges_raw):
        if not isinstance(edge, list) or len(edge) != 2:
            raise ValueError(f"edges[{index}] must list exactly two primes")
        left, right = (prime(value, f"edges[{index}]") for value in edge)
        if left == right:
            raise ValueError(f"edges[{index}] has identical endpoints")
        edges.append((left, right))
    expected = raw["expected"]
    if not isinstance(expected, dict) or set(expected) != {"D_n", "D_nk", "genus_sum_mod_2", "kernel_cardinality", "squareclass"}:
        raise ValueError("expected requires D_n, D_nk, genus_sum_mod_2, kernel_cardinality, squareclass")
    return {"J": J, "K": K, "p0": p0, "inserted": inserted, "edges": tuple(edges), "expected": expected}


def verify_structure(data: dict[str, Any]) -> None:
    J, K, p0, inserted, edges = data["J"], data["K"], data["p0"], data["inserted"], data["edges"]
    all_primes = J + K + (p0,) + inserted
    if len(all_primes) != len(set(all_primes)):
        raise ValueError("J, K, p0 and inserted primes must be pairwise distinct")
    if product(J) % 8 != 7 or product(K) % 8 != 1 or p0 % 8 != 3 or any(value % 8 != 1 for value in inserted):
        raise ValueError("required residues are product(J)=7, product(K)=1, p0=3, inserted=1 modulo 8")
    original = set(J + K + (p0,))
    if any(left not in original or right not in original for left, right in edges):
        raise ValueError("every edge endpoint must be in J, K or p0")
    if len({frozenset(edge) for edge in edges}) != len(edges):
        raise ValueError("source-star edges must be distinct")
    for left, right in edges:
        if p0 in (left, right):
            leaf = right if left == p0 else left
            if leaf not in K:
                raise ValueError("an edge containing p0 must have a K-prime leaf")
        elif left not in J or right not in J:
            raise ValueError("an edge away from p0 must join two distinct J primes")
    if {next(value for value in edge if value != p0) for edge in edges if p0 in edge} != set(K):
        raise ValueError("each K prime must be the unique leaf of one p0 edge")
    J_edges = [edge for edge in edges if p0 not in edge]
    expected_J_edges = {frozenset((J[0], leaf)) for leaf in J[1:]}
    if {frozenset(edge) for edge in J_edges} != expected_J_edges:
        raise ValueError("J-only edges must be the star centered at J[0]")
    degrees = {value: sum(value in edge for edge in J_edges) for value in J}
    for source_prime in J:
        if bit(product(K), source_prime):
            raise ValueError(f"product(K) is not a square modulo J prime {source_prime}")
    for source_prime in K:
        if bit(product(J), source_prime):
            raise ValueError(f"product(J) is not a square modulo K prime {source_prime}")
    prior: tuple[int, ...] = ()
    for inserted_prime, edge in zip(inserted, edges, strict=True):
        for original_prime in J + K:
            required_bit = int(original_prime in edge)
            if bit(original_prime, inserted_prime) != required_bit:
                raise ValueError(f"inserted prime {inserted_prime} has wrong symbol at {original_prime}")
        if any(bit(previous, inserted_prime) for previous in prior):
            raise ValueError(f"inserted prime {inserted_prime} has a nonzero earlier-inserted symbol")
        prior += (inserted_prime,)
    for source_prime in J:
        required_bit = (degrees[source_prime] + bit(-1, source_prime)) % 2
        if bit(p0, source_prime) != required_bit:
            raise ValueError(f"p0 symbol mismatch at J prime {source_prime}")
    for inserted_prime, edge in zip(inserted, edges, strict=True):
        if bit(p0, inserted_prime) != int(p0 in edge):
            raise ValueError(f"p0 symbol mismatch at inserted prime {inserted_prime}")


def evaluate(primes: tuple[int, ...], expected: dict[str, Any]) -> dict[str, Any]:
    if len(primes) > MAX_NODES:
        raise ValueError(f"this bounded checker accepts at most {MAX_NODES} primes per twist")
    kernel = monsky_kernel(primes)
    nonzero = [pair for pair in kernel if any(pair[0]) or any(pair[1])]
    if len(kernel) != integer(expected["kernel_cardinality"], "expected.kernel_cardinality") or len(nonzero) != 1:
        raise ValueError("Monsky kernel has the wrong supplied cardinality")
    a, b = nonzero[0]
    squareclass = product(prime_value for prime_value, bit_value in zip(primes, a, strict=True) if bit_value)
    if squareclass != integer(expected["squareclass"], "expected.squareclass"):
        raise ValueError("nonzero Monsky a-vector has the wrong supplied squareclass")
    contributing, parity = genus_sum(primes)
    if parity != integer(expected["genus_sum_mod_2"], "expected.genus_sum_mod_2"):
        raise ValueError("Redei genus-sum parity differs from supplied expectation")
    return {
        "D": product(primes),
        "kernel_cardinality": len(kernel),
        "nonzero_a": list(a),
        "nonzero_b": list(b),
        "abscissa_squareclass": squareclass,
        "odd_genus_summands": contributing,
        "genus_sum_mod_2": parity,
    }


def certificate(raw: object) -> dict[str, Any]:
    data = parse(raw)
    verify_structure(data)
    expected = data["expected"]
    n_primes = data["J"] + (data["p0"],) + data["inserted"]
    nk_primes = n_primes + data["K"]
    results = [evaluate(n_primes, expected), evaluate(nk_primes, expected)]
    if results[0]["D"] != integer(expected["D_n"], "expected.D_n") or results[1]["D"] != integer(expected["D_nk"], "expected.D_nk"):
        raise ValueError("supplied D_n or D_nk does not match the supplied prime data")
    return {
        "status": "finite-two-star-redei-certified",
        "source": "Bhargava--Burungale v2, physical pp. 6--8",
        "scope": "Finite two-star symbols, Monsky kernels and Redei genus-sum parity only. The genus-point criterion, its hypotheses, global rational point supply, ranks and the V22 converse remain external candidate dependencies.",
        "J": list(data["J"]),
        "K": list(data["K"]),
        "p0": data["p0"],
        "inserted": list(data["inserted"]),
        "twists": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="bounded two-star JSON certificate")
    args = parser.parse_args()
    try:
        result = certificate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from error
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
