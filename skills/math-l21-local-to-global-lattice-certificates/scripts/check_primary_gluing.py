#!/usr/bin/env python3
"""Exhaustively verify a finite primary gluing certificate.

The input describes submodules of (Z/p^e Z)^r by generators.  For modest
finite quotients this script checks the CRT map and the induced glued
submodule of (Z/q Z)^r exactly.  It deliberately has no number-field,
unit-coset, or adelic-approximation conclusion.
"""

import itertools
import json
import math
import sys
from pathlib import Path


def is_prime(value):
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 1 if divisor == 2 else 2
    return True


def factorize(value):
    factors = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


def add(left, right, modulus):
    return tuple((x + y) % modulus for x, y in zip(left, right))


def generated_submodule(generators, modulus, rank, max_states):
    elements = {tuple(0 for _ in range(rank))}
    for generator in generators:
        next_elements = set()
        for start in elements:
            current = start
            for _ in range(modulus):
                next_elements.add(current)
                if len(next_elements) > max_states:
                    raise ValueError("local subgroup exceeds max_states")
                current = add(current, generator, modulus)
        elements = next_elements
    return elements


def parse(data):
    q = data.get("q")
    rank = data.get("rank")
    components = data.get("components")
    if not isinstance(q, int) or isinstance(q, bool) or q < 2:
        raise ValueError("q must be an integer at least 2")
    if not isinstance(rank, int) or isinstance(rank, bool) or rank < 1:
        raise ValueError("rank must be a positive integer")
    if not isinstance(components, dict):
        raise ValueError("components must be an object indexed by primes")
    expected = factorize(q)
    parsed = {}
    for key, item in components.items():
        try:
            prime = int(key)
        except (TypeError, ValueError) as error:
            raise ValueError("component keys must be primes") from error
        if str(prime) != str(key) or not is_prime(prime):
            raise ValueError("component keys must be primes")
        if not isinstance(item, dict) or item.get("exponent") != expected.get(prime):
            raise ValueError("every component must use q's exact prime exponent")
        generators = item.get("generators")
        if not isinstance(generators, list):
            raise ValueError("generators must be a list")
        modulus = prime ** expected[prime]
        normalized = []
        for vector in generators:
            if not isinstance(vector, list) or len(vector) != rank:
                raise ValueError("each generator must have length rank")
            if any(not isinstance(x, int) or isinstance(x, bool) for x in vector):
                raise ValueError("generator entries must be integers")
            normalized.append(tuple(x % modulus for x in vector))
        parsed[prime] = (modulus, normalized)
    if set(parsed) != set(expected):
        raise ValueError("components must contain precisely the prime divisors of q")
    return q, rank, parsed


def verify(data, max_states=200000):
    if not isinstance(max_states, int) or max_states < 1:
        raise ValueError("max_states must be a positive integer")
    q, rank, components = parse(data)
    ambient_order = q ** rank
    if ambient_order > max_states:
        raise ValueError("ambient quotient exceeds max_states; split the certificate")
    local_submodules = {}
    for prime, (modulus, generators) in components.items():
        local_submodules[prime] = generated_submodule(generators, modulus, rank, max_states)
    product_order = math.prod(len(submodule) for submodule in local_submodules.values())
    primary_images = set()
    glued = set()
    for vector in itertools.product(range(q), repeat=rank):
        image = tuple(tuple(x % components[prime][0] for x in vector) for prime in sorted(components))
        primary_images.add(image)
        if all(tuple(x % components[prime][0] for x in vector) in local_submodules[prime] for prime in components):
            glued.add(vector)
    if len(primary_images) != ambient_order:
        raise ValueError("CRT primary map was not injective on the supplied quotient")
    if len(glued) != product_order:
        raise ValueError("glued submodule cardinality disagrees with local product")
    if ambient_order % len(glued):
        raise ValueError("glued submodule order does not divide the ambient order")
    return {
        "verified": True,
        "q": q,
        "rank": rank,
        "ambient_quotient_order": ambient_order,
        "local_submodule_orders": {str(p): len(local_submodules[p]) for p in sorted(local_submodules)},
        "glued_submodule_order": len(glued),
        "preimage_lattice_index": ambient_order // len(glued),
        "crt_primary_map_bijective": True,
    }


def main():
    if len(sys.argv) not in (2, 3):
        print("usage: check_primary_gluing.py INPUT.json [MAX_STATES]", file=sys.stderr)
        return 2
    try:
        limit = int(sys.argv[2]) if len(sys.argv) == 3 else 200000
        result = verify(json.loads(Path(sys.argv[1]).read_text()), limit)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
