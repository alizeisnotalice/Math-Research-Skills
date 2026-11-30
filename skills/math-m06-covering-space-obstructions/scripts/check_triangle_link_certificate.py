#!/usr/bin/env python3
"""Exact finite link and turn certificate for a Euclidean triangle complex."""

import argparse
from fractions import Fraction
import heapq
import json
from pathlib import Path
import sys


def rational(value):
    try:
        result = Fraction(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"invalid rational angle: {value!r}") from error
    if result <= 0:
        raise ValueError(f"angles must be positive: {value!r}")
    return result


def format_rational(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def shortest_path(germs, edges, start, finish, omitted=None):
    if start == finish:
        return Fraction()
    neighbours = {germ: [] for germ in germs}
    for edge in edges:
        if edge["id"] != omitted:
            neighbours[edge["u"]].append((edge["v"], edge["angle"]))
            neighbours[edge["v"]].append((edge["u"], edge["angle"]))
    queue = [(Fraction(), start)]
    distances = {start: Fraction()}
    while queue:
        distance, germ = heapq.heappop(queue)
        if distance != distances[germ]:
            continue
        if germ == finish:
            return distance
        for neighbour, length in neighbours[germ]:
            candidate = distance + length
            previous = distances.get(neighbour)
            if previous is None or candidate < previous:
                distances[neighbour] = candidate
                heapq.heappush(queue, (candidate, neighbour))
    return None


def parse_link(raw):
    vertex = raw.get("vertex")
    germs = raw.get("germs")
    edges = raw.get("edges")
    if not isinstance(vertex, str) or not vertex:
        raise ValueError("every link needs a nonempty vertex name")
    if not isinstance(germs, list) or len(set(germs)) != len(germs) or not all(isinstance(germ, str) for germ in germs):
        raise ValueError(f"link {vertex!r} needs distinct string germs")
    if not isinstance(edges, list):
        raise ValueError(f"link {vertex!r} needs an edge list")
    parsed = []
    seen_ids = set()
    for number, raw_edge in enumerate(edges):
        edge_id = raw_edge.get("id", str(number))
        if not isinstance(edge_id, str) or edge_id in seen_ids:
            raise ValueError(f"link {vertex!r} has duplicate or invalid edge id")
        seen_ids.add(edge_id)
        u, v = raw_edge.get("u"), raw_edge.get("v")
        if u not in germs or v not in germs:
            raise ValueError(f"link {vertex!r} has an edge outside its germs")
        parsed.append({"id": edge_id, "u": u, "v": v, "angle": rational(raw_edge.get("angle"))})
    return vertex, germs, parsed


def shortest_cyclically_reduced_walk(germs, edges):
    candidates = []
    for edge in edges:
        if edge["u"] == edge["v"]:
            candidates.append(edge["angle"])
            continue
        detour = shortest_path(germs, edges, edge["u"], edge["v"], edge["id"])
        if detour is not None:
            candidates.append(edge["angle"] + detour)
    return min(candidates) if candidates else None


def check(raw):
    links = raw.get("links")
    if not isinstance(links, list) or not links:
        raise ValueError("provide a nonempty links list")
    parsed = {}
    for link in links:
        vertex, germs, edges = parse_link(link)
        if vertex in parsed:
            raise ValueError(f"duplicate link vertex {vertex!r}")
        parsed[vertex] = (germs, edges)

    link_results = []
    valid = True
    for vertex, (germs, edges) in parsed.items():
        minimum = shortest_cyclically_reduced_walk(germs, edges)
        link_valid = minimum is None or minimum > 2
        valid = valid and link_valid
        link_results.append({
            "vertex": vertex,
            "shortest_cyclically_reduced_length_in_pi": "infinity" if minimum is None else format_rational(minimum),
            "strictly_above_2pi": link_valid,
        })

    turn_results = []
    for turn in raw.get("turns", []):
        vertex, incoming, outgoing = turn.get("vertex"), turn.get("incoming"), turn.get("outgoing")
        if vertex not in parsed:
            raise ValueError(f"turn refers to unknown link {vertex!r}")
        germs, edges = parsed[vertex]
        if incoming not in germs or outgoing not in germs:
            raise ValueError(f"turn at {vertex!r} refers to an unknown germ")
        distance = shortest_path(germs, edges, incoming, outgoing)
        turn_valid = distance is None or distance >= 1
        valid = valid and turn_valid
        turn_results.append({
            "vertex": vertex,
            "incoming": incoming,
            "outgoing": outgoing,
            "link_distance_in_pi": "infinity" if distance is None else format_rational(distance),
            "at_least_pi": turn_valid,
        })
    return {"valid": valid, "links": link_results, "turns": turn_results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"valid": False, "error": str(error)}))
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
