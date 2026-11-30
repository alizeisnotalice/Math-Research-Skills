#!/usr/bin/env python3
"""Exact finite Poincaré gap bound from routes on a reversible chain."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from fractions import Fraction
import json
from pathlib import Path
import sys

from rational_reversible_chain import rational, reversible_chain


def adjacency_lists(metric, n):
    adjacency = [[] for _ in range(n)]
    for i, j in metric:
        adjacency[i].append(j)
    return adjacency


def shortest_data(start, adjacency, metric):
    queue = deque([start])
    distances = {start: 0}
    first_paths = {start: (start,)}
    counts = {start: 1}
    lengths = {start: Fraction()}
    while queue:
        curr = queue.popleft()
        distance = distances[curr] + 1
        for other in adjacency[curr]:
            if other not in distances:
                distances[other] = distance
                first_paths[other] = (*first_paths[curr], other)
                counts[other] = 0
                lengths[other] = Fraction()
                queue.append(other)
            if distances[other] == distance:
                counts[other] += counts[curr]
                lengths[other] += lengths[curr] + counts[curr] * metric[curr, other]
    if len(distances) != len(adjacency):
        raise ValueError(f"state {start} cannot reach every state by positive conductance")
    return distances, first_paths, counts, lengths


def uniform_shortest_loads(searches, metric, pi):
    # Prefix and suffix representations use the same resistance or unit metric
    # in both directions. Length sums avoid enumerating the shortest paths.
    loads = defaultdict(Fraction)
    path_count = 0
    for start, block in enumerate(searches):
        distances, _, counts, lengths = block
        for end, distance in distances.items():
            if start == end:
                continue
            back_distances, _, back_counts, back_lengths = searches[end]
            path_count += counts[end]
            weight = pi[start] * pi[end] / counts[end]
            for (left, right), edge_length in metric.items():
                if distances[left] + 1 + back_distances[right] != distance:
                    continue
                prefix_count, suffix_count = counts[left], back_counts[right]
                route_length_sum = (lengths[left] * suffix_count
                                    + prefix_count * suffix_count * edge_length
                                    + prefix_count * back_lengths[right])
                loads[left, right] += weight * route_length_sum
    return loads, path_count


def state(value, n):
    if type(value) is not int or not 0 <= value < n:
        raise ValueError(f"each state must be an integer in [0,{n})")
    return value


def supplied_routes(records, n):
    if not isinstance(records, list):
        raise ValueError("routes must list mixtures indexed by ordered pairs")
    routes = {}
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("a route record must be an object")
        start = state(record.get("source"), n)
        end = state(record.get("target"), n)
        pair = (start, end)
        if start == end or pair in routes:
            raise ValueError(f"expected one route record per distinct ordered pair, got {pair}")
        steps = record.get("paths")
        if not isinstance(steps, list) or not steps:
            raise ValueError(f"pair {pair} needs at least one path")
        mixture = []
        for path in steps:
            if not isinstance(path, dict):
                raise ValueError(f"pair {pair} needs path objects with weight and vertices")
            weight = rational(path.get("weight"))
            vertices = path.get("vertices")
            if not isinstance(vertices, list) or len(vertices) < 2:
                raise ValueError(f"pair {pair} needs a path of at least two vertices")
            vertices = tuple(state(v, n) for v in vertices)
            if (vertices[0], vertices[-1]) != pair or len(vertices) != len(set(vertices)):
                raise ValueError(f"pair {pair} needs matching endpoints and no repeated vertices")
            if weight <= 0:
                raise ValueError(f"pair {pair} has a nonpositive path weight")
            mixture.append((weight, vertices))
        if sum(weight for weight, _ in mixture) != 1:
            raise ValueError(f"pair {pair} path weights must sum to one")
        routes[pair] = mixture
    absent = [(i, j) for i in range(n) for j in range(n) if i != j and (i, j) not in routes]
    if absent:
        raise ValueError(f"missing route record for ordered pair {absent[0]}")
    return routes


def explicit_loads(routes, metric, pi):
    loads = defaultdict(Fraction)
    for (i, j), mixture in routes.items():
        for weight, vertices in mixture:
            edges = list(zip(vertices, vertices[1:]))
            if any(edge not in metric for edge in edges):
                raise ValueError(f"path {i}->{j} uses a zero-conductance edge")
            weighted_length = weight * pi[i] * pi[j] * sum(metric[edge] for edge in edges)
            for edge in edges:
                loads[edge] += weighted_length
    return loads, sum(len(mixture) for mixture in routes.values())


def certify(payload):
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    p, pi, flow = reversible_chain(payload.get("transition"), payload.get("stationary"),
                                    require_positive=True)
    n = len(p)
    if n < 2:
        raise ValueError("a right spectral gap requires at least two states")

    edge_metric = payload.get("edge_metric", "resistance")
    if edge_metric not in ("resistance", "unit"):
        raise ValueError("edge_metric must be resistance or unit")
    metric = {(i, j): 1 / q if edge_metric == "resistance" else Fraction(1)
              for i, row in enumerate(flow) for j, q in enumerate(row) if i != j and q > 0}

    if "routes" in payload:
        if "routing" in payload:
            raise ValueError("specify either supplied routes or an automatic routing method")
        route_kind = "supplied_mixtures"
        loads, path_count = explicit_loads(supplied_routes(payload["routes"], n), metric, pi)
    else:
        route_kind = payload.get("routing", "breadth_first")
        if route_kind not in ("breadth_first", "uniform_shortest"):
            raise ValueError("routing must be breadth_first or uniform_shortest")
        adjacency = adjacency_lists(metric, n)
        searches = [shortest_data(start, adjacency, metric) for start in range(n)]
        if route_kind == "uniform_shortest":
            loads, path_count = uniform_shortest_loads(searches, metric, pi)
        else:
            routes = {(start, end): [(Fraction(1), vertices)]
                      for start, (_, first_paths, _, _) in enumerate(searches)
                      for end, vertices in first_paths.items() if start != end}
            loads, path_count = explicit_loads(routes, metric, pi)

    normalized = {edge: load / (metric[edge] * flow[edge[0]][edge[1]])
                  for edge, load in loads.items()}
    congestion = max(normalized.values())
    gap = 1 / congestion
    lazy = all(row[i] >= Fraction(1, 2) for i, row in enumerate(p))
    if "target_gap_lower" in payload:
        target = rational(payload["target_gap_lower"])
        if not 0 < target <= 2:
            raise ValueError("target_gap_lower must be in (0,2]")
        target_met = gap >= target
    else:
        target = None
        target_met = None
    return {
        "status": "verified_poincare_path_certificate",
        "states": n,
        "detailed_balance": True,
        "route_kind": route_kind,
        "ordered_pairs": n * (n-1),
        "edge_metric": edge_metric,
        "path_count": path_count,
        "maximum_directed_congestion": str(congestion),
        "directed_congestion": [{"edge": list(edge), "load": str(ratio)}
                                for edge, ratio in sorted(normalized.items())],
        "right_gap_lower": str(gap),
        "absolute_gap_lower": str(gap) if lazy else None,
        "half_lazy": lazy,
        "maximal_directed_edges": [list(edge) for edge in sorted(normalized)
                                    if normalized[edge] == congestion],
        "target_gap_lower": str(target) if target is not None else None,
        "target_met": target_met,
    }


def compatibility_case(name):
    if name == "directed-cycle-rejection":
        data = {"transition": [[0, 1, 0], [0, 0, 1], [1, 0, 0]], "stationary": ["1/3"] * 3}
        try:
            certify(data)
        except ValueError as error:
            print("CASE=directed-cycle-rejection")
            print(f"REJECT={error}")
            return 2
        raise AssertionError("directed cycle unexpectedly passed detailed balance")

    kernel = [["1/2", "1/2", 0], ["1/4", "1/2", "1/4"], [0, "1/2", "1/2"]]
    report = certify({"transition": kernel, "stationary": ["1/4", "1/2", "1/4"]})
    assert report["maximum_directed_congestion"] == "2"
    for vector, eigenvalue in [([1, 1, 1], Fraction(1)), ([1, 0, -1], Fraction(1, 2)),
                               ([1, -1, 1], Fraction(0))]:
        assert [sum(rational(x) * v for x, v in zip(row, vector)) for row in kernel] == [
            eigenvalue * v for v in vector]
    print("CASE=birth-death-3")
    print("REVERSIBLE=yes")
    print("KAPPA=2")
    print("SOURCE_GAP_LOWER=1/2")
    print("EXACT_SPECTRUM=0,1/2,1")
    print("RESULT=PASS: source bound equals the exact Poincare gap")
    return 0


def main(argv=None):
    parser = ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--input", type=Path, help="rational transition and stationary law, and optional routes")
    choice.add_argument("--case", choices=("birth-death-3", "directed-cycle-rejection"))
    args = parser.parse_args(argv)
    if args.input is None:
        return compatibility_case(args.case or "birth-death-3")
    try:
        report = certify(json.loads(args.input.read_text()))
    except (OSError, ValueError, ZeroDivisionError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 1 if report["target_met"] is False else 0


if __name__ == "__main__":
    sys.exit(main())
