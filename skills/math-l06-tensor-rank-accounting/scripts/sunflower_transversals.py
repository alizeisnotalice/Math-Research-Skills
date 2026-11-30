#!/usr/bin/env python3
"""Deterministically reduce a finite set family to color-ordered transversals."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
import json
from math import factorial
from pathlib import Path


def validate_family(raw_sets, width, petals):
    if not isinstance(raw_sets, list):
        raise ValueError("sets must be a list of lists")
    sets = []
    for row in raw_sets:
        if not isinstance(row, list) or any(type(element) is not int for element in row):
            raise ValueError("each set must be a list of integer labels")
        subset = frozenset(row)
        if len(subset) != len(row):
            raise ValueError("a set contains repeated labels")
        sets.append(subset)
    if len(set(sets)) != len(sets):
        raise ValueError("family members must be distinct")
    maximum = max(map(len, sets), default=0)
    if width is None:
        width = max(1, maximum)
    if type(width) is not int or width < max(1, maximum):
        raise ValueError("width must be a positive integer at least as large as every set")
    if petals is not None and (type(petals) is not int or petals < 3):
        raise ValueError("petals must be an integer of at least 3")
    return sets, width


def padded_family(sets, width):
    next_label = 1 + max((label for row in sets for label in row), default=0)
    padded = []
    for row in sets:
        padding_end = next_label + width - len(row)
        padded.append(row.union(range(next_label, padding_end)))
        next_label = padding_end
    return padded


def rainbow_coloring(rows, width):
    incident = {}
    for index, row in enumerate(rows):
        for element in row:
            incident.setdefault(element, []).append(index)

    # Every conditional probability has denominator width**width.
    weights = [factorial(width - assigned) * width**assigned for assigned in range(width + 1)]
    used_colors = [set() for _ in rows]
    colors = {}
    for element in sorted(incident):
        scores = [0] * width
        for index in incident[element]:
            used = used_colors[index]
            if used is not None:
                for color in range(width):
                    if color not in used:
                        scores[color] += weights[len(used) + 1]
        best = max(range(width), key=scores.__getitem__)
        colors[element] = best
        for index in incident[element]:
            used = used_colors[index]
            if used is not None:
                if best in used:
                    used_colors[index] = None
                else:
                    used.add(best)
    return colors


def find_word_sunflower(words, petals):
    for members in combinations(words, petals):
        columns = list(zip(*(word for _, word in members), strict=True))
        if all(len(set(column)) in (1, petals) for column in columns):
            return {
                "indices": [index for index, _ in members],
                "core": sorted(column[0] for column in columns if len(set(column)) == 1),
            }
    return None


def reduce_to_transversals(raw_sets, width=None, petals=None):
    sets, width = validate_family(raw_sets, width, petals)
    padded = padded_family(sets, width)
    colors = rainbow_coloring(padded, width)
    words = [
        (index, sorted(row, key=colors.__getitem__))
        for index, row in enumerate(padded)
        if len({colors[element] for element in row}) == width
    ]
    expected = Fraction(len(sets) * factorial(width), width**width)
    if len(words) < expected:
        raise RuntimeError("constructed coloring violates the expectation lower bound")

    result = {
        "width": width,
        "expected_retained": str(expected),
        "colors": colors,
        "retained": [{"index": index, "word": word} for index, word in words],
    }
    if petals is not None:
        result["petals"] = petals
        result["retained_sunflower"] = find_word_sunflower(words, petals)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or "sets" not in data or set(data) - {"sets", "width", "petals"}:
            raise ValueError("input needs sets and optional width and petals")
        result = reduce_to_transversals(data["sets"], data.get("width"), data.get("petals"))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
