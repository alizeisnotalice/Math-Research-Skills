#!/usr/bin/env python3
"""Enclose the Lebesgue volume of a finite atomic ball-maximal height band."""
import argparse
from fractions import Fraction
import heapq
import itertools
import json
from pathlib import Path

from certify_atomic_ball_height_band import box_bounds, certify, rational


def volume(box):
    result = Fraction(1)
    for lower, upper in box:
        result *= upper - lower
    return result


def split(box):
    """Bisect the longest nondegenerate side; return None for a point box."""
    lengths = [upper - lower for lower, upper in box]
    length = max(lengths)
    if not length:
        return None
    coordinate = lengths.index(length)
    lower, upper = box[coordinate]
    midpoint = (lower + upper) / 2
    left = list(box)
    right = list(box)
    left[coordinate] = (lower, midpoint)
    right[coordinate] = (midpoint, upper)
    return tuple(left), tuple(right)


def as_json_box(box):
    return [[str(lower), str(upper)] for lower, upper in box]


def parse_sources(payload, dimension):
    sources = payload.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("sources must be a nonempty list")
    parsed = []
    for item in sources:
        if not isinstance(item, dict):
            raise ValueError("each source must be a location and mass object")
        position = item.get("position")
        if not isinstance(position, list) or len(position) != dimension:
            raise ValueError("source position dimension does not match the box")
        mass = rational(item.get("mass"))
        if mass <= 0:
            raise ValueError("every source mass must be strictly positive")
        parsed.append((tuple(rational(value) for value in position), mass))
    return parsed


def check_cover(box, sources, tau, radius):
    """Check that the input box contains the r-neighborhood of every atom."""
    if radius <= 0:
        raise ValueError("cover_radius must be strictly positive")
    total_mass = sum((mass for _, mass in sources), Fraction())
    if tau * radius ** len(box) < total_mass:
        raise ValueError("cover_radius fails tau * r^d >= total source mass")
    for coordinate, (lower, upper) in enumerate(box):
        minimum = min(point[coordinate] for point, _ in sources)
        maximum = max(point[coordinate] for point, _ in sources)
        if lower > minimum - radius or upper < maximum + radius:
            raise ValueError("box does not enclose the asserted r-expanded source set")


def classify(box, sources_payload, tau, cap):
    # The existing certificate has the exact distance envelope.  Its required
    # cap is immaterial here when no cap was requested: only the raw bounds
    # are used in that mode.
    result = certify({
        "box": as_json_box(box),
        "sources": sources_payload,
        "tau": str(tau),
        "cap": str(cap if cap is not None else tau),
    })
    lower = (None if result["lower_bound_squared"] is None
             else Fraction(result["lower_bound_squared"]))
    upper = (None if result["upper_bound_squared"] is None
             else Fraction(result["upper_bound_squared"]))
    inside = (lower is None or lower > tau ** 2)
    if cap is not None:
        inside = inside and upper is not None and upper <= cap ** 2
    outside = upper is not None and upper <= tau ** 2
    if cap is not None:
        outside = outside or lower is not None and lower > cap ** 2
    if inside:
        return "inner", result
    if outside:
        return "outer", result
    return "pending", result


def enclose(payload):
    if not isinstance(payload, dict):
        raise ValueError("top-level input must be a JSON object")
    box = tuple(box_bounds(payload.get("box")))
    dimension = len(box)
    tau = rational(payload.get("tau"))
    if tau <= 0:
        raise ValueError("tau must be strictly positive")
    cap_value = payload.get("cap")
    cap = None if cap_value is None else rational(cap_value)
    if cap is not None and cap < tau:
        raise ValueError("require tau <= cap")
    max_boxes = payload.get("max_boxes")
    if type(max_boxes) is not int or max_boxes < 1:
        raise ValueError("max_boxes must be a positive integer")
    max_depth = payload.get("max_depth")
    if max_depth is not None and (type(max_depth) is not int or max_depth < 0):
        raise ValueError("max_depth must be a nonnegative integer when present")
    sources = parse_sources(payload, dimension)
    sources_payload = payload["sources"]
    radius_value = payload.get("cover_radius")
    if radius_value is not None:
        check_cover(box, sources, tau, rational(radius_value))

    inside_volume = Fraction()
    outer_volume = Fraction()
    pending = []
    counter = itertools.count()
    processed = 0

    def examine(node_box, depth):
        nonlocal inside_volume, outer_volume, processed
        classification, _ = classify(node_box, sources_payload, tau, cap)
        processed += 1
        node_volume = volume(node_box)
        if classification == "inner":
            inside_volume += node_volume
        elif classification == "outer":
            outer_volume += node_volume
        else:
            # Largest-volume first is deterministic after the insertion id.
            heapq.heappush(pending, (-node_volume, next(counter), node_box, depth))

    examine(box, 0)
    while pending and processed + 2 <= max_boxes:
        _, _, node_box, depth = heapq.heappop(pending)
        if max_depth is not None and depth >= max_depth:
            heapq.heappush(pending, (-volume(node_box), next(counter), node_box, depth))
            break
        children = split(node_box)
        if children is None:
            heapq.heappush(pending, (-volume(node_box), next(counter), node_box, depth))
            break
        examine(children[0], depth + 1)
        examine(children[1], depth + 1)

    unresolved = sum((volume(node_box) for _, _, node_box, _ in pending), Fraction())
    result = {
        "dimension": dimension,
        "tau": str(tau),
        "cap": None if cap is None else str(cap),
        "target": "{H>tau}" if cap is None else "{tau<H<=cap}",
        "scope": "whole_space" if radius_value is not None else "input_box_only",
        "cover_radius": None if radius_value is None else str(rational(radius_value)),
        "processed_boxes": processed,
        "max_boxes": max_boxes,
        "pending_boxes": len(pending),
        "volume_lower": str(inside_volume),
        "volume_upper": str(inside_volume + unresolved),
        "unresolved_volume": str(unresolved),
        "outer_volume_certified": str(outer_volume),
        "fully_resolved_up_to_null_boundaries": not pending,
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = enclose(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, ZeroDivisionError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
