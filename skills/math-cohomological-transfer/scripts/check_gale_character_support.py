#!/usr/bin/env python3
"""Check finite character-support and Gale-rank data from Proposition 5.6."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


def integer(data: dict[str, object], key: str, lower: int | None = None) -> int:
    value = data.get(key)
    if type(value) is not int:
        raise ValueError(f"{key} must be an integer")
    if lower is not None and value < lower:
        raise ValueError(f"{key} must be at least {lower}")
    return value


def check(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValueError("certificate must be a JSON object")
    allowed = {
        "ambient_coordinate_count",
        "complete_intersection_dimension",
        "root_order",
        "character",
        "expected_support_size",
        "expected_character_rank",
        "expected_projected_gale_dimension",
        "expect_full_support_pairing",
    }
    if set(data) != allowed:
        raise ValueError("certificate must contain exactly the documented fields")
    m = integer(data, "ambient_coordinate_count", 2)
    d = integer(data, "complete_intersection_dimension", 0)
    if d > m - 2:
        raise ValueError("complete_intersection_dimension must be at most ambient_coordinate_count - 2")
    n = integer(data, "root_order", 2)
    character = data["character"]
    if not isinstance(character, list) or len(character) != m or any(type(x) is not int for x in character):
        raise ValueError("character must be an integer vector of ambient_coordinate_count entries")
    normalized = [entry % n for entry in character]
    if sum(normalized) % n:
        raise ValueError("character entries must sum to zero modulo root_order")
    support = [index + 1 for index, entry in enumerate(normalized) if entry]
    s = len(support)
    if not s:
        raise ValueError("character must be nontrivial")
    if s < d + 2:
        raise ValueError("support is too small: Proposition 5.6 gives zero rank and no projected Gale transfer")
    rank = math.comb(s - 2, d)
    gale_dimension = s - d - 2
    full = s == m
    for key in ("expected_support_size", "expected_character_rank", "expected_projected_gale_dimension"):
        if type(data[key]) is not int:
            raise ValueError(f"{key} must be an integer")
    if type(data["expect_full_support_pairing"]) is not bool:
        raise ValueError("expect_full_support_pairing must be Boolean")
    for key, actual in (
        ("expected_support_size", s),
        ("expected_character_rank", rank),
        ("expected_projected_gale_dimension", gale_dimension),
        ("expect_full_support_pairing", full),
    ):
        if data[key] != actual:
            raise ValueError(f"{key} does not equal the exact computed value {actual!r}")
    return {
        "status": "PASS",
        "normalized_character": normalized,
        "support_indices": support,
        "support_size": s,
        "character_rank": rank,
        "projected_gale_dimension": gale_dimension,
        "full_support_pairing_rank": rank if full else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
