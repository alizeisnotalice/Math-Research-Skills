#!/usr/bin/env python3
"""Certify finite one-dimensional Lipschitz radius-window selections exactly.

The input is a finite set of rational sites with separated radius windows.
It enumerates the finite window poset, finds a maximum-weight antichain, and
checks the explicit lower-envelope field used to realize it.
"""

from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path
import sys
from typing import Any


def rational(value: Any, field: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{field} must be an integer or rational string")
    try:
        answer = Q(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{field} is not a rational number") from error
    return answer


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse(data: Any) -> tuple[Q, str, list[dict[str, Any]]]:
    if not isinstance(data, dict) or set(data) != {"lipschitz_slope", "window_kind", "sites"}:
        raise ValueError("input fields are lipschitz_slope, window_kind, and sites")
    slope = rational(data["lipschitz_slope"], "lipschitz_slope")
    if slope < 0:
        raise ValueError("lipschitz_slope must be nonnegative")
    kind = data["window_kind"]
    if kind not in {"closed", "open"}:
        raise ValueError("window_kind must be closed or open")
    sites = data["sites"]
    if not isinstance(sites, list) or not sites:
        raise ValueError("sites must be a nonempty list")
    seen = set()
    coordinates = set()
    windows = []
    for item in sites:
        if not isinstance(item, dict) or set(item) != {"id", "coordinate", "weight", "windows"}:
            raise ValueError("each site has id, coordinate, weight, and windows")
        ident = item["id"]
        if not isinstance(ident, str) or not ident or ident in seen:
            raise ValueError("site ids must be distinct nonempty strings")
        seen.add(ident)
        coordinate = rational(item["coordinate"], f"coordinate for {ident}")
        if coordinate in coordinates:
            raise ValueError("site coordinates must be pairwise distinct")
        coordinates.add(coordinate)
        weight = rational(item["weight"], f"weight for {ident}")
        if weight < 0:
            raise ValueError("site weights must be nonnegative")
        raw_windows = item["windows"]
        if not isinstance(raw_windows, list) or not raw_windows:
            raise ValueError(f"site {ident} needs at least one window")
        local = []
        local_ids = set()
        for raw in raw_windows:
            if not isinstance(raw, dict) or set(raw) != {"id", "lower", "upper"}:
                raise ValueError("each window has id, lower, and upper")
            window_id = raw["id"]
            if not isinstance(window_id, str) or not window_id or window_id in local_ids:
                raise ValueError(f"site {ident} has repeated or empty window ids")
            local_ids.add(window_id)
            lower = rational(raw["lower"], f"lower for {window_id}")
            upper = rational(raw["upper"], f"upper for {window_id}")
            if not 0 < lower < upper:
                raise ValueError(f"window {window_id} must satisfy 0 < lower < upper")
            local.append((window_id, lower, upper))
        local.sort(key=lambda row: (row[1], row[2], row[0]))
        for (_, _, left_upper), (_, right_lower, _) in zip(local, local[1:]):
            if left_upper >= right_lower:
                raise ValueError(f"windows at site {ident} must be separated without touching")
        for window_id, lower, upper in local:
            windows.append({"site": ident, "id": window_id, "x": coordinate,
                            "weight": weight, "lower": lower, "upper": upper})
    return slope, kind, windows


def precedes(left: dict[str, Any], right: dict[str, Any], slope: Q, kind: str) -> bool:
    distance = slope * abs(left["x"] - right["x"])
    total = left["upper"] + distance
    return total < right["lower"] if kind == "closed" else total <= right["lower"]


def compatible(chosen: tuple[dict[str, Any], ...], slope: Q, kind: str) -> bool:
    return all(not precedes(left, right, slope, kind) and not precedes(right, left, slope, kind)
               for left, right in combinations(chosen, 2))


def maximum_antichain(windows: list[dict[str, Any]], slope: Q, kind: str) -> tuple[Q, tuple[dict[str, Any], ...], Q]:
    """Use the weighted poset min-cut construction with exact capacities."""
    count = len(windows)
    total = sum((item["weight"] for item in windows), Q())
    source, sink = "source", "sink"
    left = [f"left:{index}" for index in range(count)]
    right = [f"right:{index}" for index in range(count)]
    capacity: dict[str, dict[str, Q]] = {}
    neighbours: dict[str, set[str]] = {}

    def add_edge(start: str, end: str, value: Q) -> None:
        capacity.setdefault(start, {})[end] = capacity.get(start, {}).get(end, Q()) + value
        neighbours.setdefault(start, set()).add(end)
        neighbours.setdefault(end, set()).add(start)

    for index, item in enumerate(windows):
        add_edge(source, left[index], item["weight"])
        add_edge(right[index], sink, item["weight"])
    barrier = total + 1
    for first, second in combinations(range(count), 2):
        if precedes(windows[first], windows[second], slope, kind):
            add_edge(left[first], right[second], barrier)
        if precedes(windows[second], windows[first], slope, kind):
            add_edge(left[second], right[first], barrier)

    residual = {start: dict(edges) for start, edges in capacity.items()}
    flow = Q()
    while True:
        parent = {source: None}
        queue: deque[str] = deque([source])
        while queue and sink not in parent:
            start = queue.popleft()
            for end in sorted(neighbours.get(start, ())):
                if end not in parent and residual.get(start, {}).get(end, Q()) > 0:
                    parent[end] = start
                    queue.append(end)
        if sink not in parent:
            break
        bottleneck: Q | None = None
        end = sink
        while end != source:
            start = parent[end]
            value = residual[start][end]
            bottleneck = value if bottleneck is None else min(bottleneck, value)
            end = start
        assert bottleneck is not None
        end = sink
        while end != source:
            start = parent[end]
            residual.setdefault(start, {})[end] = residual.get(start, {}).get(end, Q()) - bottleneck
            residual.setdefault(end, {})[start] = residual.get(end, {}).get(start, Q()) + bottleneck
            end = start
        flow += bottleneck

    reachable = {source}
    queue = deque([source])
    while queue:
        start = queue.popleft()
        for end in sorted(neighbours.get(start, ())):
            if end not in reachable and residual.get(start, {}).get(end, Q()) > 0:
                reachable.add(end)
                queue.append(end)
    cut = sum((value for start, edges in capacity.items() if start in reachable
               for end, value in edges.items() if end not in reachable), Q())
    assert cut == flow and cut <= total
    selected = tuple(item for index, item in enumerate(windows)
                     if left[index] in reachable and right[index] not in reachable)
    assert compatible(selected, slope, kind)
    weight = sum((item["weight"] for item in selected), Q())
    assert weight == total - cut
    return weight, selected, cut


def brute_force_maximum(windows: list[dict[str, Any]], slope: Q, kind: str) -> Q:
    """Small independent cross-check for the min-cut construction."""
    best = Q(-1)
    for size in range(len(windows) + 1):
        for selected in combinations(windows, size):
            if compatible(selected, slope, kind):
                best = max(best, sum((item["weight"] for item in selected), Q()))
    return best


def construction(chosen: tuple[dict[str, Any], ...], slope: Q, kind: str) -> tuple[Q, dict[str, Q]]:
    if kind == "closed":
        margin = Q(0)
    else:
        candidates = [item["upper"] - item["lower"] for item in chosen]
        for left, right in combinations(chosen, 2):
            for target, other in ((left, right), (right, left)):
                gap = other["upper"] + slope * abs(other["x"] - target["x"]) - target["lower"]
                if gap <= 0:
                    raise AssertionError("open-window antichain lost strict separation")
                candidates.append(gap / 2)
        margin = min(candidates) / 3
    values = {}
    for target in chosen:
        values[target["site"]] = min(
            item["upper"] - margin + slope * abs(item["x"] - target["x"])
            for item in chosen
        )
        assert target["lower"] + margin <= values[target["site"]] <= target["upper"] - margin
    return margin, values


def certify(data: Any) -> dict[str, Any]:
    slope, kind, windows = parse(data)
    best_weight, best, cut = maximum_antichain(windows, slope, kind)
    margin, values = construction(best, slope, kind) if best else (Q(0), {})
    pairs = []
    for left, right in combinations(windows, 2):
        if precedes(left, right, slope, kind):
            pairs.append([f"{left['site']}:{left['id']}", f"{right['site']}:{right['id']}"])
        elif precedes(right, left, slope, kind):
            pairs.append([f"{right['site']}:{right['id']}", f"{left['site']}:{left['id']}"])
    return {
        "status": "accepted-finite-radius-window-antichain",
        "scope": ("Exact finite selection of supplied separated rational windows for one scalar-metric "
                  "Lipschitz radius field. It neither determines which radii witness a maximal level set nor "
                  "proves a weak-type bound."),
        "window_kind": kind,
        "window_count": len(windows),
        "comparable_pairs": pairs,
        "maximum_weight": text(best_weight),
        "minimum_vertex_cut_weight": text(cut),
        "selected_windows": [f"{item['site']}:{item['id']}" for item in best],
        "open_window_inward_margin": text(margin),
        "selected_site_values": {site: text(value) for site, value in sorted(values.items())},
        "field": "r(x) = min_selected (upper - margin + slope * |x - site_coordinate|)",
    }


def load(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read JSON input: {error}") from error


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive = certify(load(examples / "radius-window-antichain-r309-positive.json"))
    equality_closed = certify(load(examples / "radius-window-antichain-equality-closed.json"))
    equality_open = certify(load(examples / "radius-window-antichain-equality-open.json"))
    many = certify(load(examples / "radius-window-antichain-many-independent.json"))
    try:
        certify(load(examples / "radius-window-antichain-rejected.json"))
    except ValueError as error:
        rejected = "without touching" in str(error)
    else:
        rejected = False
    assert positive["maximum_weight"] == "1/125"
    assert equality_closed["maximum_weight"] == "2"
    assert equality_open["maximum_weight"] == "1"
    assert many["maximum_weight"] == "23"
    slope, kind, windows = parse(load(examples / "radius-window-antichain-r309-positive.json"))
    assert brute_force_maximum(windows, slope, kind) == Q(positive["maximum_weight"])
    return {"status": "self-test", "r309_single_field_area": positive["maximum_weight"],
            "closed_equality_weight": equality_closed["maximum_weight"],
            "open_equality_weight": equality_open["maximum_weight"],
            "many_window_weight": many["maximum_weight"],
            "min_cut_matches_brute_force_on_r309": True,
            "invalid_touching_windows_rejected": rejected,
            "all_checks_passed": rejected}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        result = self_test() if args.self_test else certify(load(args.input))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (AssertionError, ValueError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
