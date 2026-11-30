#!/usr/bin/env python3
"""Check a finite table version of the region-stabilization hypotheses."""

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


class Rejection(ValueError):
    pass


def rational(value):
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise Rejection(f"invalid rational score {value!r}") from error


def key(labels, counts):
    return tuple(counts[label] for label in labels)


def inside(lower, upper):
    return all(left <= right for left, right in zip(lower, upper))


def read_table(path):
    raw = json.loads(Path(path).read_text())
    labels = raw.get("labels")
    cap = raw.get("max_multiplicity")
    rows = raw.get("configurations")
    if not isinstance(labels, list) or not labels or len(set(labels)) != len(labels):
        raise Rejection("labels must be a nonempty unique list")
    if not isinstance(cap, int) or cap < 1:
        raise Rejection("max_multiplicity must be a positive integer")
    if not isinstance(rows, list):
        raise Rejection("configurations must be a list")

    expected = set(itertools.product(range(cap + 1), repeat=len(labels)))
    table = {}
    for row in rows:
        if set(row) != {"counts", "regions", "scores"}:
            raise Rejection("every configuration needs counts, regions, and scores")
        counts = row["counts"]
        if set(counts) != set(labels):
            raise Rejection("every count vector must name exactly the labels")
        if any(not isinstance(counts[name], int) or not 0 <= counts[name] <= cap for name in labels):
            raise Rejection("counts must be integers between zero and max_multiplicity")
        identity = key(labels, counts)
        if identity in table:
            raise Rejection(f"duplicate configuration {identity}")
        table[identity] = row
    if set(table) != expected:
        raise Rejection("configurations must be the complete bounded counting-measure box")
    return labels, cap, table


def certify(labels, cap, table):
    local_cases = monotone_pairs = interval_cases = extension_cases = 0
    vectors = sorted(table)
    for counts in vectors:
        row = table[counts]
        active = [labels[index] for index, value in enumerate(counts) if value]
        if set(row["regions"]) != set(active) or set(row["scores"]) != set(active):
            raise Rejection(f"active score and region tables disagree at {counts}")
        for point in active:
            region = row["regions"][point]
            if not isinstance(region, list) or len(region) != len(set(region)) or set(region) - set(labels):
                raise Rejection(f"invalid region for {point} at {counts}")
            if point not in region:
                raise Rejection(f"region for {point} omits its marked point at {counts}")
            score = rational(row["scores"][point])
            restricted = tuple(count if label in region else 0 for label, count in zip(labels, counts))
            restricted_row = table[restricted]
            if point not in restricted_row["scores"]:
                raise Rejection(f"restriction lost active score {point} at {counts}")
            if score != rational(restricted_row["scores"][point]):
                raise Rejection(f"locality fails for {point} at {counts}")
            local_cases += 1

            for index, label in enumerate(labels):
                if label in region or counts[index] == cap:
                    continue
                extended = list(counts)
                extended[index] += 1
                next_region = table[tuple(extended)]["regions"][point]
                if point not in next_region:
                    raise Rejection(f"one-point extension empties the marked region for {point}")
                extension_cases += 1

        for upper in vectors:
            if not inside(counts, upper):
                continue
            upper_row = table[upper]
            for point in active:
                lower_region = set(row["regions"][point])
                upper_region = set(upper_row["regions"][point])
                if not lower_region.issuperset(upper_region):
                    raise Rejection(f"regions are not decreasing for {point}: {counts} <= {upper}")
                monotone_pairs += 1
                lower_score = rational(row["scores"][point])
                upper_score = rational(upper_row["scores"][point])
                if lower_score == upper_score:
                    for middle in vectors:
                        if inside(counts, middle) and inside(middle, upper):
                            middle_score = rational(table[middle]["scores"][point])
                            if middle_score != lower_score:
                                raise Rejection(f"interval consistency fails for {point}: {counts} <= {middle} <= {upper}")
                            interval_cases += 1

    return {
        "labels": labels,
        "max_multiplicity": cap,
        "locality_cases": local_cases,
        "monotonicity_pairs": monotone_pairs,
        "interval_consistency_cases": interval_cases,
        "outside_extension_cases": extension_cases,
        "status": "PASS",
    }


def main(argv):
    if len(argv) != 2:
        raise Rejection("usage: certify_finite_region_stabilization.py INPUT.json")
    labels, cap, table = read_table(argv[1])
    print(json.dumps(certify(labels, cap, table), sort_keys=True))


if __name__ == "__main__":
    try:
        main(sys.argv)
    except (OSError, Rejection, json.JSONDecodeError) as error:
        print(f"REGION_STABILIZATION_REJECT: {error}", file=sys.stderr)
        raise SystemExit(2)
