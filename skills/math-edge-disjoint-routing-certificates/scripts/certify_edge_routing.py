#!/usr/bin/env python3
"""Check team-constrained undirected routes and lifts of paired-fibre quotient cycles."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path


def label(value):
    if not isinstance(value, str) or not value:
        raise ValueError("labels must be nonempty strings")
    return value


def labels(values):
    if not isinstance(values, list):
        raise ValueError("expected a list of labels")
    return tuple(map(label, values))


def edge(x, y):
    if x == y:
        raise ValueError("simple graph edges must have distinct endpoints")
    return (x, y) if x < y else (y, x)


def allowed_edges(values, vertices):
    if not isinstance(values, list):
        raise ValueError("expected a list of two-endpoint edges")
    result = set()
    for pair in values:
        ends = labels(pair)
        if len(ends) != 2 or not set(ends) <= vertices:
            raise ValueError("edge must name two graph vertices")
        item = edge(*ends)
        if item in result:
            raise ValueError(f"duplicate graph edge {item}")
        result.add(item)
    return result


@dataclass(frozen=True)
class Demand:
    name: str
    team: str
    start: str
    finish: str
    forbidden: frozenset


def read_demands(values, vertices):
    if not isinstance(values, list):
        raise ValueError("expected a list of demands")
    demands = {}
    for row in values:
        name = label(row["id"])
        if name in demands:
            raise ValueError(f"duplicate demand {name!r}")
        ends = labels(row["endpoints"])
        forbidden = frozenset(labels(row.get("forbidden", [])))
        if len(ends) != 2 or len(set(ends)) != 2 or not (set(ends) | forbidden) <= vertices:
            raise ValueError(f"invalid endpoints or forbidden vertices for demand {name!r}")
        demands[name] = Demand(name, label(row["team"]), *ends, forbidden)
    return demands


def resources(path, team):
    return frozenset(
        [("edge", *edge(x, y)) for x, y in zip(path, path[1:])]
        + [("interior", team, v) for v in path[1:-1]]
    )


def validate_routes(demands, routes, network, maximum):
    if not isinstance(routes, dict) or set(demands) != set(routes):
        raise ValueError("supply exactly one route for each demand")
    occupied = {}
    normalized = {}
    for name, demand in demands.items():
        path = labels(routes[name])
        if not 2 <= len(path) <= maximum + 1 or len(set(path)) != len(path):
            raise ValueError(f"demand {name!r} requires a simple path within the edge-length bound")
        ends = (path[0], path[-1])
        if ends == (demand.finish, demand.start):
            path = path[::-1]
        elif ends != (demand.start, demand.finish):
            raise ValueError(f"route endpoints differ for demand {name!r}")
        if demand.forbidden.intersection(path[1:-1]):
            raise ValueError(f"route for demand {name!r} visits a forbidden internal vertex")
        if any(edge(x, y) not in network for x, y in zip(path, path[1:])):
            raise ValueError(f"route for demand {name!r} uses an unavailable edge")
        for token in sorted(resources(path, demand.team)):
            if token in occupied:
                raise ValueError(f"{token[0]} conflict between {occupied[token]!r} and {name!r}: {token[1:]}")
            occupied[token] = name
        normalized[name] = path
    used_edges = {token[1:] for token in occupied if token[0] == "edge"}
    return normalized, used_edges


class BudgetReached(Exception):
    pass


class Budget:
    def __init__(self, limit):
        self.limit = limit
        self.visits = 0

    def visit(self):
        if self.visits == self.limit:
            raise BudgetReached()
        self.visits += 1


def paths(demand, adjacency, maximum, budget):
    pending = [(demand.start,)]
    while pending:
        budget.visit()
        path = pending.pop()
        if path[-1] == demand.finish:
            yield path, resources(path, demand.team)
            continue
        if len(path) > maximum:
            continue
        for neighbour in reversed(adjacency[path[-1]]):
            if neighbour not in path and (neighbour == demand.finish or neighbour not in demand.forbidden):
                pending.append(path + (neighbour,))


def search_routes(demands, vertices, network, maximum, budget):
    adjacency = {point: [] for point in vertices}
    for x, y in sorted(network):
        adjacency[x].append(y)
        adjacency[y].append(x)
    candidates = {}
    for name, demand in demands.items():
        options = tuple(paths(demand, adjacency, maximum, budget))
        if not options:
            return None
        candidates[name] = options
    def extensions(prefix, occupied, remaining):
        name = min(remaining, key=lambda key: (len(remaining[key]), key))
        for path, tokens in remaining[name]:
            budget.visit()
            reserved = occupied | tokens
            choices = {
                other: tuple(item for item in options if reserved.isdisjoint(item[1]))
                for other, options in remaining.items() if other != name
            }
            if all(choices.values()):
                yield ({**prefix, name: list(path)}, reserved, choices)

    stack = [iter([({}, frozenset(), candidates)])]
    while stack:
        branch = next(stack[-1], None)
        if branch is None:
            stack.pop()
            continue
        prefix, occupied, remaining = branch
        if not remaining:
            return prefix
        stack.append(extensions(prefix, occupied, remaining))
    return None


def check_routing(data, vertices, limit):
    network = allowed_edges(data["edges"], vertices)
    demands = read_demands(data["demands"], vertices)
    maximum = data["max_length"]
    if type(maximum) is not int or maximum < 1:
        raise ValueError("max_length must be a positive integer")
    details = {}
    if limit is None:
        routes = data["routes"]
    else:
        if "routes" in data:
            raise ValueError("remove routes when asking to search")
        budget = Budget(limit)
        try:
            routes = search_routes(demands, vertices, network, maximum, budget)
        except BudgetReached:
            return {"status": "search-limit", "states": budget.visits}, 3
        if routes is None:
            return {"status": "infeasible", "states": budget.visits}, 1
        details["states"] = budget.visits
    normalized, used = validate_routes(demands, routes, network, maximum)
    return {"status": "certified", "routes": normalized, "used_edges": sorted(used), **details}, 0


def read_fibres(fibres, vertices):
    if not isinstance(fibres, dict):
        raise ValueError("fibres must be an object")
    owner = {}
    for key, values in fibres.items():
        label(key)
        members = labels(values)
        if not 1 <= len(members) <= 2:
            raise ValueError("each fibre must have one or two vertices")
        for vertex in members:
            if vertex not in vertices or vertex in owner:
                raise ValueError("fibres must be disjoint subsets of the original vertices")
            owner[vertex] = key
    return owner


def quotient_representatives(retained, owner):
    reps = {}
    for x, y in sorted(retained):
        if x not in owner or y not in owner or owner[x] == owner[y]:
            raise ValueError("retained edge must join distinct quotient fibres")
        image = edge(owner[x], owner[y])
        if image in reps:
            raise ValueError(f"quotient edge {image} has multiple retained representatives")
        reps[image] = (x, y) if owner[x] == image[0] else (y, x)
    return reps


def check_lift(data, vertices):
    owner = read_fibres(data["fibres"], vertices)
    retained = allowed_edges(data["retained_edges"], vertices)
    reservoir = allowed_edges(data["reservoir_edges"], vertices)
    if retained & reservoir:
        raise ValueError("retained and reservoir edges must be disjoint")
    reps = quotient_representatives(retained, owner)
    single_edges = allowed_edges(data.get("quotient_single_edges", []), set(data["fibres"]))
    assigned = set(single_edges)
    if not assigned <= reps.keys():
        raise ValueError("quotient singleton has no retained representative")
    visits = []
    demands = {}
    quotient_cycles = data["quotient_cycles"]
    if not isinstance(quotient_cycles, list):
        raise ValueError("quotient_cycles must be a list")
    for i, raw in enumerate(quotient_cycles):
        cycle = labels(raw)
        if len(cycle) < 3 or len(set(cycle)) != len(cycle):
            raise ValueError("each quotient cycle must have at least three distinct fibres")
        directed = []
        for start, finish in zip(cycle, cycle[1:] + cycle[:1]):
            q_edge = edge(start, finish)
            if q_edge in assigned or q_edge not in reps:
                raise ValueError(f"unavailable or repeated quotient edge {q_edge}")
            assigned.add(q_edge)
            rep = reps[q_edge]
            directed.append(rep if start == q_edge[0] else rep[::-1])
        forbidden = frozenset(v for rep in directed for v in rep)
        cycle_visits = []
        for j, (start, _) in enumerate(directed):
            finish = directed[j - 1][1]
            if finish == start:
                cycle_visits.append((finish, None))
            else:
                name = f"{i}/{cycle[j]}"
                demands[name] = Demand(name, str(i), finish, start, forbidden)
                cycle_visits.append((finish, name))
        visits.append(cycle_visits)
    if assigned != reps.keys():
        raise ValueError("quotient parts must cover every retained representative")

    routes, occupied = validate_routes(demands, data.get("switch_routes", {}), reservoir, max(1, len(vertices)-1))
    cycles = []
    accounted = {edge(*reps[q_edge]) for q_edge in single_edges}
    for cycle_visits in visits:
        lifted = tuple(v for finish, name in cycle_visits
                       for v in (routes[name] if name is not None else (finish,)))
        if len(set(lifted)) != len(lifted):
            raise ValueError("lifted cycle repeats a vertex")
        traversed = {edge(start, finish) for start, finish in zip(lifted, lifted[1:] + lifted[:1])}
        if traversed & accounted:
            raise ValueError("lifted parts share an original edge")
        accounted.update(traversed)
        cycles.append(lifted)
    if accounted != retained | occupied:
        raise ValueError("lifted parts fail exact edge accounting")
    return {"status": "certified", "lifted_cycles": cycles,
            "lifted_single_edges": [reps[item] for item in sorted(single_edges)],
            "part_count": len(cycles) + len(single_edges),
            "unused_reservoir_edges": sorted(reservoir - occupied)}, 0


def check(data, search_limit=None):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    if search_limit is not None and (type(search_limit) is not int or search_limit < 1):
        raise ValueError("search states must be a positive integer")
    raw_vertices = labels(data["vertices"])
    vertices = set(raw_vertices)
    if len(vertices) != len(raw_vertices):
        raise ValueError("graph vertices must be distinct")
    mode = data["mode"]
    if mode == "routing":
        return check_routing(data, vertices, search_limit)
    if mode == "lift" and search_limit is None:
        return check_lift(data, vertices)
    raise ValueError("mode must be routing or lift; search applies to routing")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--search", action="store_true", help="search a bounded routing instance without supplied routes")
    parser.add_argument("--max-states", type=int, default=100000)
    args = parser.parse_args()
    try:
        if args.max_states < 1:
            raise ValueError("--max-states must be positive")
        result, status = check(json.loads(args.input.read_text()), args.max_states if args.search else None)
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
