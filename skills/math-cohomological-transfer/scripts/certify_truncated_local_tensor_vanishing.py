#!/usr/bin/env python3
"""Certify a finite local-ring instance of successive tensor vanishing."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def reject(message: str) -> None:
    print(json.dumps({"status": "REJECT", "reason": message}, sort_keys=True))
    raise SystemExit(2)


def integer(value: object, name: str, lower: int) -> int:
    if type(value) is not int or value < lower:
        raise ValueError(f"{name} must be an integer at least {lower}")
    return value


def certify(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValueError("top-level input must be an object")
    order = integer(data.get("nilpotence_order"), "nilpotence_order", 2)
    rank = integer(data.get("module_rank", 1), "module_rank", 1)
    exponents = data.get("map_exponents")
    if not isinstance(exponents, list) or not exponents:
        raise ValueError("map_exponents must be a nonempty list")
    if any(type(exponent) is not int or exponent < 1 or exponent >= order for exponent in exponents):
        raise ValueError("every map exponent must lie between 1 and nilpotence_order - 1")
    start = integer(data.get("start_index", 1), "start_index", 1)
    if start > len(exponents):
        raise ValueError("start_index is outside map_exponents")
    accumulated = 0
    final = None
    for index, exponent in enumerate(exponents[start - 1:], start):
        accumulated += exponent
        if accumulated >= order:
            final = index
            break
    if final is None:
        raise ValueError("the supplied finite sequence has no zero consecutive product from start_index")
    claimed = data.get("claimed_first_zero_index")
    if claimed is not None and claimed != final:
        raise ValueError("claimed_first_zero_index does not equal the exact first zero index")
    before = sum(exponents[start - 1:final - 1])
    return {
        "status": "PASS",
        "ring": f"Q[epsilon]/(epsilon^{order})",
        "residue_field": "Q",
        "module": f"S^{rank}",
        "all_maps_zero_after_residue_base_change": True,
        "start_index": start,
        "first_zero_index": final,
        "predecessor_product_epsilon_exponent": before,
        "zero_product_epsilon_exponent": accumulated,
        "scope": "finite Artinian principal-local model only",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(certify(json.loads(args.input.read_text())), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        reject(str(error))


if __name__ == "__main__":
    main()
