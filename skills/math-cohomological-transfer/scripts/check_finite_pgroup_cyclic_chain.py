#!/usr/bin/env python3
"""Certify a shortest cyclic-quotient subnormal chain in a finite p-group."""
import argparse
import json
from collections import deque
from itertools import combinations


def reject(message):
    raise ValueError(message)


def subset(values, size, label):
    if not isinstance(values, list) or not values:
        reject(f"{label} must be a nonempty list")
    if any(type(value) is not int or value < 0 or value >= size for value in values):
        reject(f"{label} has an element outside the group")
    return frozenset(values)


def is_prime(value):
    if type(value) is not int or value < 2:
        return False
    return all(value % divisor for divisor in range(2, int(value ** 0.5) + 1))


def prime_power(order, prime):
    if not is_prime(prime) or type(order) is not int or order < 1:
        return False
    remaining = order
    while remaining % prime == 0:
        remaining //= prime
    return remaining == 1


def group_table(data):
    table = data.get("multiplication")
    if not isinstance(table, list) or not table:
        reject("multiplication must be a nonempty square table")
    size = len(table)
    if any(not isinstance(row, list) or len(row) != size for row in table):
        reject("multiplication must be square")
    if any(type(value) is not int or value < 0 or value >= size for row in table for value in row):
        reject("multiplication entries must name group elements")
    identity = data.get("identity")
    if type(identity) is not int or identity < 0 or identity >= size:
        reject("identity is invalid")
    if any(table[identity][x] != x or table[x][identity] != x for x in range(size)):
        reject("identity does not act as an identity")
    if any(table[table[x][y]][z] != table[x][table[y][z]]
           for x in range(size) for y in range(size) for z in range(size)):
        reject("multiplication is not associative")
    if any(not any(table[x][y] == identity and table[y][x] == identity for y in range(size))
           for x in range(size)):
        reject("some element has no two-sided inverse")
    return table, identity


def subgroup(values, table, identity):
    if identity not in values:
        return False
    return all(table[x][y] in values for x in values for y in values)


def normal_in(small, large, table, identity):
    return all(table[table[g][x]][inverse(g, table, identity)] in small for g in large for x in small)


def inverse(x, table, identity):
    for y in range(len(table)):
        if table[x][y] == identity and table[y][x] == identity:
            return y
    raise AssertionError("validated group lacked inverse")


def quotient_cyclic(small, large, table, identity):
    for generator in large:
        generated = set(small)
        current = identity
        while True:
            current = table[current][generator]
            generated.update(table[current][x] for x in small)
            if current in small:
                break
        if generated == set(large):
            return True
    return False


def all_subgroups(size, table, identity):
    result = []
    universe = range(size)
    for cardinality in range(1, size + 1):
        for rest in combinations([x for x in universe if x != identity], cardinality - 1):
            candidate = frozenset((identity, *rest))
            if subgroup(candidate, table, identity):
                result.append(candidate)
    return result


def shortest_chain(start, whole, table, identity):
    subgroups = all_subgroups(len(table), table, identity)
    distance = {start: 0}
    predecessor = {}
    pending = deque([start])
    while pending:
        small = pending.popleft()
        if small == whole:
            chain = [whole]
            while chain[-1] != start:
                chain.append(predecessor[chain[-1]])
            return distance[whole], [sorted(item) for item in reversed(chain)], len(subgroups)
        for large in subgroups:
            if small < large and large not in distance and normal_in(small, large, table, identity):
                if quotient_cyclic(small, large, table, identity):
                    distance[large] = distance[small] + 1
                    predecessor[large] = small
                    pending.append(large)
    reject("no cyclic-quotient subnormal chain exists")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as source:
            data = json.load(source)
        table, identity = group_table(data)
        prime = data.get("prime")
        if not prime_power(len(table), prime):
            reject("group order is not a power of the supplied prime")
        limit = data.get("enumeration_limit", 12)
        if type(limit) is not int or len(table) > limit:
            reject("group order exceeds enumeration_limit")
        start = subset(data.get("subgroup"), len(table), "subgroup")
        whole = frozenset(range(len(table)))
        if not subgroup(start, table, identity):
            reject("subgroup is not closed")
        length, chain, subgroup_count = shortest_chain(start, whole, table, identity)
        claimed = data.get("claimed_cyclic_length")
        if claimed is not None and claimed != length:
            reject("claimed_cyclic_length disagrees with the exhaustive finite search")
        print(json.dumps({
            "valid": True,
            "prime": prime,
            "group_order": len(table),
            "subgroup_order": len(start),
            "cyclic_chain_length": length,
            "shortest_chain": chain,
            "enumerated_subgroups": subgroup_count,
            "chromatic_loss": {"exact": length, "scope": "finite p-group input only"},
        }, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"valid": False, "reason": str(error)}, sort_keys=True))
        raise SystemExit(2)


if __name__ == "__main__":
    main()
