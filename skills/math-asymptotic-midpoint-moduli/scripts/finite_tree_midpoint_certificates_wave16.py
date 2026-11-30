#!/usr/bin/env python3
"""Exact replays of finite certificates from the three Wave-16 Banach sources.

This program checks supplied rational identities.  It deliberately does not construct
the segment norms, ancestral projections, or a diamond embedding.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def q(value: object) -> Fraction:
    return Fraction(str(value))


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def squared_norm(vector: dict[str, Fraction]) -> Fraction:
    return sum(value * value for value in vector.values())


def path_cost(data: dict[str, object]) -> dict[str, object]:
    root = str(data["root"])
    raw_paths = data["root_paths"]
    require(isinstance(raw_paths, dict) and raw_paths, "root_paths must be a nonempty endpoint-to-path object")
    paths: dict[str, list[str]] = {}
    parent: dict[str, str | None] = {root: None}
    vertices = {root}
    for endpoint, raw_path in raw_paths.items():
        require(isinstance(raw_path, list) and raw_path and str(raw_path[0]) == root,
                f"path for {endpoint!r} must start at root")
        path = [str(node) for node in raw_path]
        require(path[-1] == str(endpoint), f"path endpoint mismatch for {endpoint!r}")
        require(len(path) == len(set(path)), f"path for {endpoint!r} repeats a vertex")
        for child, ancestor in zip(path[1:], path):
            previous = parent.setdefault(child, ancestor)
            require(previous == ancestor, f"inconsistent parent for {child!r}")
        paths[str(endpoint)] = path
        vertices.update(path)

    def vector(name: str) -> dict[str, Fraction]:
        raw = data.get(name, {})
        require(isinstance(raw, dict), f"{name} must be an object")
        unknown = set(map(str, raw)) - vertices
        require(not unknown, f"{name} uses vertices absent from root_paths: {sorted(unknown)}")
        return {vertex: q(raw.get(vertex, 0)) for vertex in vertices}

    x, h, f = vector("x"), vector("h"), vector("f")
    raw_mu = data["mu"]
    require(isinstance(raw_mu, list), "mu must be a list")
    reconstructed = dict(h)
    l1 = Fraction(0)
    for atom in raw_mu:
        require(isinstance(atom, dict) and "endpoint" in atom and "weight" in atom,
                "each mu atom needs endpoint and weight")
        endpoint, weight = str(atom["endpoint"]), q(atom["weight"])
        require(endpoint in paths, f"mu endpoint {endpoint!r} has no supplied root path")
        l1 += abs(weight)
        for vertex in paths[endpoint]:
            reconstructed[vertex] += weight
    require(reconstructed == x, "x != h + B_n mu on the supplied root paths")

    path_sums = [sum(f[vertex] for vertex in path) for path in paths.values()]
    p = max(squared_norm(f), *(value * value for value in path_sums))
    # A rational certificate can only use a supplied rational Hilbert norm squared that is a square.
    h_norm_squared = squared_norm(h)
    h_norm = q(data["h_norm"])
    require(h_norm >= 0 and h_norm * h_norm == h_norm_squared,
            "h_norm must be a nonnegative rational square root of sum h_v^2")
    claimed = q(data["claimed_cost"])
    actual_cost = h_norm + l1
    pairing = sum(f[vertex] * x[vertex] for vertex in vertices)
    require(actual_cost == claimed, "claimed_cost != ||h||_2 + ||mu||_1")
    require(p <= 1, "dual test has p_n(f) > 1")
    require(pairing == claimed, "dual pairing does not attain claimed_cost")
    return {
        "mode": "path-cost",
        "exact_cost_certified": True,
        "claimed_cost": show(claimed),
        "dual_p_squared": show(p),
        "dual_pairing": show(pairing),
        "scope": "finite supplied rooted tree only",
    }


def lens(data: dict[str, object]) -> dict[str, object]:
    model = data.get("model")
    require(model in {"finite-height-forest-dual", "infinite-height-coordinate-predual"},
            "model must be one of the two source models")
    for name in ("finite_ancestral_head_certified", "center_is_head_supported_certified",
                 "endpoint_norms_certified", "segment_norm_and_projection_certified"):
        require(data.get(name) is True, f"missing required external certificate: {name}")
    R, r, tail = q(data["R"]), q(data["center_norm"]), q(data["tail_norm"])
    plus, minus = q(data["endpoint_norm_plus"]), q(data["endpoint_norm_minus"])
    require(R >= 0 and r >= 0 and tail >= 0, "R, center_norm, and tail_norm must be nonnegative")
    require(plus <= R and minus <= R, "both endpoint norms must be at most R")
    deficit = R * R - r * r
    require(deficit >= 0, "center norm exceeds lens radius")
    bound_squared = 4 * deficit
    return {
        "mode": "lens",
        "model": model,
        "tail_squared": show(tail * tail),
        "source_bound_squared": show(bound_squared),
        "tail_bound_holds": tail * tail <= bound_squared,
        "scope": "scalar replay conditional on supplied segment-forest certificates",
    }


def diamond(data: dict[str, object]) -> dict[str, object]:
    require(data.get("normalized_countably_branching_diamond_embedding_certified") is True,
            "missing normalized diamond embedding certificate")
    require(data.get("source_lens_hypothesis_certified") is True,
            "missing source lens hypothesis certificate")
    k, D = q(data["depth_k"]), q(data["distortion_D"])
    require(k >= 0 and D >= 1, "depth_k must be nonnegative and distortion_D at least one")
    threshold = 1 + k / 4
    return {
        "mode": "diamond",
        "D_squared": show(D * D),
        "required_D_squared": show(threshold),
        "source_lower_bound_holds": D * D >= threshold,
        "scope": "scalar replay conditional on the supplied embedding and lens certificates",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    require(isinstance(data, dict) and "mode" in data, "input must be a JSON object with mode")
    runners = {"path-cost": path_cost, "lens": lens, "diamond": diamond}
    require(data["mode"] in runners, "mode must be path-cost, lens, or diamond")
    print(json.dumps(runners[data["mode"]](data), sort_keys=True))


if __name__ == "__main__":
    main()
