#!/usr/bin/env python3
"""Exact character arithmetic for caller-supplied torus-section tables.

This checks finite character vectors only.  It never constructs a torus
action, a section space, a quotient, or a descended geometric section.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


class InputError(ValueError):
    """Raised for a malformed finite character ledger."""


def integer(value, label, *, nonnegative=False):
    if isinstance(value, bool) or not isinstance(value, int):
        raise InputError(f"{label} must be an integer")
    if nonnegative and value < 0:
        raise InputError(f"{label} must be nonnegative")
    return value


def vector(value, rank, label):
    if not isinstance(value, list) or len(value) != rank:
        raise InputError(f"{label} must be an integer vector of length {rank}")
    return [integer(item, f"{label}[{index}]") for index, item in enumerate(value)]


def vector_sum(vectors, rank):
    return [sum(item[index] for item in vectors) for index in range(rank)]


def check(document):
    if not isinstance(document, dict):
        raise InputError("input must be an object")
    attestations = document.get("attestations")
    needed = ["character_lattice_fixed", "section_weight_table_exact",
              "factor_characters_exact"]
    if not isinstance(attestations, dict) or any(attestations.get(name) is not True for name in needed):
        raise InputError("missing caller-supplied exact character attestations")
    rank = integer(document.get("character_lattice_rank"), "character_lattice_rank")
    if rank <= 0:
        raise InputError("character_lattice_rank must be positive")
    degree = integer(document.get("degree"), "degree", nonnegative=True)
    shift = vector(document.get("linearization_shift_per_degree"), rank,
                   "linearization_shift_per_degree")
    weights = document.get("section_characters")
    if not isinstance(weights, list) or not weights:
        raise InputError("section_characters must be a nonempty list")
    raw_weights = [vector(item, rank, f"section_characters[{index}]")
                   for index, item in enumerate(weights)]
    factors = document.get("product_factor_characters")
    if not isinstance(factors, list) or not factors:
        raise InputError("product_factor_characters must be a nonempty list")
    product_factors = [vector(item, rank, f"product_factor_characters[{index}]")
                       for index, item in enumerate(factors)]
    adjusted = [[entry + degree * shift[index] for index, entry in enumerate(weight)]
                for weight in raw_weights]
    invariant_indices = [index for index, weight in enumerate(adjusted)
                         if all(entry == 0 for entry in weight)]
    product_character = vector_sum(product_factors, rank)
    product_invariant = all(entry == 0 for entry in product_character)
    valid = bool(invariant_indices) and product_invariant
    result = {
        "valid": valid,
        "degree": degree,
        "linearization_shift_per_degree": shift,
        "adjusted_section_characters": adjusted,
        "invariant_section_indices": invariant_indices,
        "product_character": product_character,
        "product_invariant": product_invariant,
        "scope": ("Exact finite character arithmetic only; it neither establishes that the supplied "
                  "weights occur in cohomology nor proves geometric quotient/descent hypotheses."),
    }
    if not invariant_indices:
        result["failure"] = "no supplied section character is invariant after the supplied shift"
    elif not product_invariant:
        result["failure"] = "the supplied product factors do not have trivial total character"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON character ledger")
    args = parser.parse_args()
    try:
        answer = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (InputError, OSError, json.JSONDecodeError) as exc:
        answer = {"valid": False, "failure": str(exc)}
    sys.stdout.write(json.dumps(answer, indent=2, sort_keys=True) + "\n")
    raise SystemExit(0 if answer["valid"] else 1)


if __name__ == "__main__":
    main()
