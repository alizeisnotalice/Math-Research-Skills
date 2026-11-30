#!/usr/bin/env python3
"""Check the finite wall-trace truth table in Voronoi cap Lemma 3.1."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def fail(message: str) -> None:
    raise ValueError(message)


def cyclic_order(values: list[int]) -> bool:
    """Return whether distinct outer labels follow one cyclic orientation."""
    if len(values) < 2:
        return True
    return all(outer == (values[0] + index) % 4 for index, outer in enumerate(values))


def evaluate(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        fail("input must be an object")
    trace = data.get("transmitted_walls")
    if not isinstance(trace, list):
        fail("transmitted_walls must be a list")
    if any(not isinstance(pair, list) or len(pair) != 2 for pair in trace):
        fail("each transmitted wall must be [inner_switch, outer_switch]")
    pairs = [(pair[0], pair[1]) for pair in trace]
    if any(not isinstance(inner, int) or not isinstance(outer, int) for inner, outer in pairs):
        fail("wall labels must be integers")
    if any(not 0 <= label < 4 for pair in pairs for label in pair):
        fail("switch labels must lie in {0,1,2,3}")
    inners = [inner for inner, _ in pairs]
    outers = [outer for _, outer in pairs]
    if len(set(inners)) != len(inners) or len(set(outers)) != len(outers):
        fail("a wall trace must have distinct inner and outer ends")

    # A planar four-wall transmission preserves cyclic order, up to a rotation.
    full_transmission = len(pairs) == 4
    if full_transmission:
        if set(inners) != set(range(4)) or set(outers) != set(range(4)):
            fail("four-wall transmission must use every switch once")
        ordered_outer = [dict(pairs)[inner] for inner in range(4)]
        if not cyclic_order(ordered_outer):
            fail("a full planar wall trace must preserve cyclic order")

    expected_difference = 1 if full_transmission else 0
    observed = data.get("cap_connection_indicators")
    if not isinstance(observed, dict) or set(observed) != {"black", "white"}:
        fail("cap_connection_indicators must have exactly black and white")
    black, white = observed["black"], observed["white"]
    if type(black) is not int or type(white) is not int or black not in (0, 1) or white not in (0, 1):
        fail("cap indicators must be 0 or 1")
    observed_difference = black - white
    accepted = observed_difference == expected_difference
    return {
        "status": "accepted" if accepted else "rejected",
        "transmitted_wall_count": len(pairs),
        "full_four_wall_transmission": full_transmission,
        "expected_H_black_minus_H_white": expected_difference,
        "observed_H_black_minus_H_white": observed_difference,
        "source_identity": "H_black_cap - H_white_cap = 1_{all four walls transmit}",
        "boundary": (
            "Finite trace check only: caller supplies a valid planar wall trace from a site "
            "triangulation annulus with alternating prescribed runs.  No arm probability, "
            "Voronoi geometry, scaling limit, or probabilistic transfer is certified."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
