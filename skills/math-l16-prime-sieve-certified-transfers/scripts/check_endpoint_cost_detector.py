#!/usr/bin/env python3
"""Certify a finite endpoint-cost detector, without any prime-density claim."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_certificate(path: Path) -> tuple[list[int], int, tuple[int, int], set[int]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    shifts = data.get("shifts")
    bound = data.get("distance_bound")
    pair = data.get("exceptional_pair")
    hits = data.get("hits")
    if not isinstance(shifts, list) or not all(isinstance(value, int) for value in shifts):
        raise ValueError("shifts must be a JSON list of integers")
    if shifts != sorted(set(shifts)) or len(shifts) < 2:
        raise ValueError("shifts must be strictly increasing and contain at least two values")
    if not isinstance(bound, int) or bound < 0:
        raise ValueError("distance_bound must be a nonnegative integer")
    if (not isinstance(pair, list) or len(pair) != 2 or not all(isinstance(value, int) for value in pair)):
        raise ValueError("exceptional_pair must be a two-element integer list")
    left, right = pair
    if left >= right or left not in shifts or right not in shifts:
        raise ValueError("exceptional_pair must name two increasing members of shifts")
    if not isinstance(hits, list) or not all(isinstance(value, int) for value in hits):
        raise ValueError("hits must be a JSON list of integers")
    hit_set = set(hits)
    if len(hit_set) != len(hits) or not hit_set <= set(shifts):
        raise ValueError("hits must be distinct members of shifts")
    return shifts, bound, (left, right), hit_set


def verify(shifts: list[int], bound: int, pair: tuple[int, int], hits: set[int]) -> dict:
    long_pairs = [(left, right) for position, left in enumerate(shifts) for right in shifts[position + 1:] if right - left > bound]
    if long_pairs != [pair]:
        raise ValueError(f"pairs farther than distance_bound are {long_pairs}, expected only {pair}")
    left, right = pair
    endpoint_cost = int(left in hits and right in hits)
    margin = len(hits) - 1 - endpoint_cost
    result = {
        "status": "NO_POSITIVE_MARGIN",
        "hit_count": len(hits),
        "endpoint_cost": endpoint_cost,
        "margin": margin,
        "long_pairs": long_pairs,
    }
    if margin <= 0:
        return result
    retained = sorted(hits - ({right} if left in hits else set()))
    if len(retained) < 2:
        raise AssertionError("positive margin did not leave two hits")
    witness = next((item for item in ((first, second) for offset, first in enumerate(retained) for second in retained[offset + 1:]) if item[1] - item[0] <= bound), None)
    if witness is None:
        raise AssertionError("the retained hits contain no bounded-gap witness")
    result.update({"status": "BOUNDED_GAP_WITNESS", "retained_hits": retained, "witness": list(witness), "gap": witness[1] - witness[0]})
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--require-positive-margin", action="store_true")
    args = parser.parse_args()
    try:
        result = verify(*load_certificate(args.certificate))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    if args.require_positive_margin and result["status"] != "BOUNDED_GAP_WITNESS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
