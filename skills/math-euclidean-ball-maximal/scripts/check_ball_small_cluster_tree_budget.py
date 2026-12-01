#!/usr/bin/env python3
"""Exact finite bookkeeping for the R285--R287 small-cluster tree routes.

This checker deliberately certifies only finite, declared tree data.  It
checks mass conservation, support-ball containment, sibling separation, the
R285 first-stop accounting, the R286 first-heavy-child antichain, and finite
R287-style local centre counts.  It does not turn the asymptotic analytic
single-layer estimates into a finite-dimensional numerical theorem.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


class CertificateError(ValueError):
    """Raised when a finite tree certificate is malformed or false."""


def rat(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise CertificateError(f"{name} must be an exact rational string or integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{name} is not an exact rational") from exc


def dimension(value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise CertificateError("ambient_dimension must be a positive integer")
    return value


def vector(value: Any, n: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != n:
        raise CertificateError(f"{name} must be a list of {n} rational coordinates")
    return tuple(rat(x, f"{name}[{i}]") for i, x in enumerate(value))


def norm_sq(a: tuple[Q, ...], b: tuple[Q, ...]) -> Q:
    return sum(((x - y) ** 2 for x, y in zip(a, b, strict=True)), Q())


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [show(item) for item in value]
    return value


def parse(data: dict[str, Any]) -> tuple[int, Q, Q, str, dict[str, dict[str, Any]]]:
    required = {"ambient_dimension", "alpha_omega", "delta", "root", "nodes"}
    if not isinstance(data, dict) or set(data) != required:
        raise CertificateError("input must contain only ambient_dimension, alpha_omega, delta, root, and nodes")
    n = dimension(data["ambient_dimension"])
    alpha_omega = rat(data["alpha_omega"], "alpha_omega")
    delta = rat(data["delta"], "delta")
    if alpha_omega <= 0 or not 0 < delta < Q(1, 2):
        raise CertificateError("need alpha_omega > 0 and 0 < delta < 1/2")
    root = data["root"]
    raw = data["nodes"]
    if not isinstance(root, str) or not root or not isinstance(raw, list) or not raw:
        raise CertificateError("root must name a nonempty finite nodes list")
    nodes: dict[str, dict[str, Any]] = {}
    for index, item in enumerate(raw):
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            raise CertificateError(f"nodes[{index}] needs a nonempty string id")
        ident = item["id"]
        if ident in nodes:
            raise CertificateError(f"duplicate node id {ident}")
        allowed = {"id", "mass", "center", "support_radius", "children", "scale", "local_count_cap", "t_upper"}
        if set(item) - allowed or "mass" not in item:
            raise CertificateError(f"node {ident} has an unknown field or no mass")
        parsed = {"mass": rat(item["mass"], f"node {ident}.mass")}
        if parsed["mass"] <= 0:
            raise CertificateError(f"node {ident}.mass must be positive")
        if "center" in item:
            parsed["center"] = vector(item["center"], n, f"node {ident}.center")
        if "support_radius" in item:
            parsed["support_radius"] = rat(item["support_radius"], f"node {ident}.support_radius")
            if parsed["support_radius"] < 0:
                raise CertificateError(f"node {ident}.support_radius must be nonnegative")
        if "children" in item:
            if not isinstance(item["children"], list) or len(item["children"]) < 2 or not all(isinstance(x, str) for x in item["children"]):
                raise CertificateError(f"internal node {ident}.children must name at least two nodes")
            if "scale" not in item:
                raise CertificateError(f"internal node {ident} needs scale")
            parsed["children"] = item["children"]
            parsed["scale"] = rat(item["scale"], f"node {ident}.scale")
            if parsed["scale"] <= 0:
                raise CertificateError(f"node {ident}.scale must be positive")
            for key in ("local_count_cap", "t_upper"):
                if key in item:
                    parsed[key] = item[key] if key == "local_count_cap" else rat(item[key], f"node {ident}.t_upper")
            if "local_count_cap" in parsed and (isinstance(parsed["local_count_cap"], bool) or not isinstance(parsed["local_count_cap"], int) or parsed["local_count_cap"] < 1):
                raise CertificateError(f"node {ident}.local_count_cap must be a positive integer")
            if "t_upper" in parsed and parsed["t_upper"] <= 0:
                raise CertificateError(f"node {ident}.t_upper must be positive")
        elif any(key in item for key in ("scale", "local_count_cap", "t_upper")):
            raise CertificateError(f"leaf node {ident} cannot contain scale or local-packing fields")
        elif "center" not in parsed or parsed.get("support_radius") != 0:
            raise CertificateError(
                f"leaf node {ident} must model its finite-tree atom by a centre and support_radius 0"
            )
        nodes[ident] = parsed
    if root not in nodes:
        raise CertificateError("root does not name a node")
    if "children" not in nodes[root]:
        raise CertificateError("the root must be internal for a small-cluster tree certificate")
    return n, alpha_omega, delta, root, nodes


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    n, alpha_omega, delta, root, nodes = parse(data)
    parents: dict[str, str] = {}
    geometry: list[dict[str, Any]] = []
    for ident, node in nodes.items():
        if "children" not in node:
            continue
        children = node["children"]
        if len(set(children)) != len(children) or any(child not in nodes for child in children):
            raise CertificateError(f"node {ident} has duplicate or missing children")
        for child in children:
            if child in parents:
                raise CertificateError(f"node {child} has more than one parent")
            parents[child] = ident
            if "center" not in nodes[child] or "support_radius" not in nodes[child]:
                raise CertificateError(f"child {child} of {ident} needs center and support_radius")
            allowed_radius = delta * node["scale"]
            if nodes[child]["support_radius"] > allowed_radius:
                raise CertificateError(f"child {child} exceeds the declared delta*scale support radius at {ident}")
            if "center" in node:
                if nodes[child]["support_radius"] > node["support_radius"]:
                    raise CertificateError(f"child {child} support radius exceeds its parent support radius")
                if norm_sq(nodes[child]["center"], node["center"]) > (node["support_radius"] - nodes[child]["support_radius"]) ** 2:
                    raise CertificateError(f"child {child} support is not contained in its parent support ball")
        if sum((nodes[child]["mass"] for child in children), Q()) != node["mass"]:
            raise CertificateError(f"mass is not exactly conserved at {ident}")
        for index, left in enumerate(children):
            for right in children[:index]:
                actual = norm_sq(nodes[left]["center"], nodes[right]["center"])
                geometry.append({"parent": ident, "pair": [right, left], "distance_squared": actual,
                                 "required_distance_squared": node["scale"] ** 2, "separated": actual >= node["scale"] ** 2})
                if actual < node["scale"] ** 2:
                    raise CertificateError(f"siblings {right}, {left} at {ident} are not scale-separated")
    if root in parents or set(parents) != set(nodes) - {root}:
        raise CertificateError("nodes must form one rooted tree with no disconnected component")

    # R285 first nodes with m_v > alpha*omega_n*(d_v/4)^n.
    first_stops: list[str] = []
    endpoints: list[str] = []
    def first_stop_walk(ident: str) -> None:
        node = nodes[ident]
        if "children" not in node:
            endpoints.append(ident)
            return
        if node["mass"] > alpha_omega * (node["scale"] / 4) ** n:
            first_stops.append(ident)
            return
        for child in node["children"]:
            first_stop_walk(child)
    first_stop_walk(root)
    frontier = first_stops + endpoints
    if sum((nodes[ident]["mass"] for ident in frontier), Q()) != nodes[root]["mass"]:
        raise AssertionError("internal first-stop mass accounting failed")

    r285: list[dict[str, Any]] = []
    for ident in first_stops:
        node = nodes[ident]
        k = len(node["children"])
        branch_cap = (1 / (8 * delta)) ** n
        r285.append({"node": ident, "child_count": k, "branch_cap": branch_cap,
                     "branch_condition_holds": Q(k) <= branch_cap,
                     "cover_charge_ratio_to_node_mass": alpha_omega * k * (2 * delta * node["scale"]) ** n / node["mass"]})

    # R286 stops only on a first heavy child.  An internal node is still visited
    # only along a chain of light children.
    heavy: list[str] = []
    light_leaves: list[str] = []
    local_counts: list[dict[str, Any]] = []
    def heavy_walk(ident: str) -> None:
        node = nodes[ident]
        if "children" not in node:
            light_leaves.append(ident)
            return
        scale = node["scale"]
        children = node["children"]
        cap = alpha_omega * (2 * delta * scale) ** n
        if "t_upper" in node:
            t = node["t_upper"]
            max_mass = max(nodes[child]["mass"] for child in children)
            if t ** n < max_mass / alpha_omega:
                raise CertificateError(f"node {ident}.t_upper is below the required critical-radius upper bound")
            radius_sq = (512 * t) ** 2
            counts = [sum(norm_sq(nodes[a]["center"], nodes[b]["center"]) <= radius_sq for b in children) for a in children]
            cap_count = node.get("local_count_cap")
            local_counts.append({"node": ident, "t_upper": t, "radius": 512 * t,
                                 "counts_at_child_centres": counts, "maximum_count": max(counts),
                                 "declared_count_cap": cap_count,
                                 "cap_holds": cap_count is None or max(counts) <= cap_count})
            if cap_count is not None and max(counts) > cap_count:
                raise CertificateError(f"node {ident} fails its declared finite local-count cap")
        for child in children:
            if nodes[child]["mass"] >= cap:
                heavy.append(child)
            else:
                heavy_walk(child)
    heavy_walk(root)
    antichain = heavy + light_leaves
    if sum((nodes[ident]["mass"] for ident in antichain), Q()) != nodes[root]["mass"]:
        raise AssertionError("internal first-heavy mass accounting failed")
    if any(other in parents and parents[other] in heavy for other in heavy):
        raise AssertionError("internal first-heavy antichain failed")
    return show({
        "status": "exact-finite-tree-budget-certificate",
        "ambient_dimension": n,
        "alpha_omega": alpha_omega,
        "delta": delta,
        "root_mass": nodes[root]["mass"],
        "sibling_geometry": geometry,
        "r285_first_stop_nodes": first_stops,
        "r285_terminal_leaves": endpoints,
        "r285_frontier_mass": sum((nodes[ident]["mass"] for ident in frontier), Q()),
        "r285_branch_checks": r285,
        "r286_first_heavy_children": heavy,
        "r286_all_light_terminal_leaves": light_leaves,
        "r286_antichain_mass": sum((nodes[ident]["mass"] for ident in antichain), Q()),
        "r287_finite_local_counts": local_counts,
        "certified": (
            "Exact finite mass/geometry bookkeeping only.  The R284/R287 analytic single-layer bound and its sufficiently-large-dimension constants remain referenced theorem input."
        ),
        "not_certified": (
            "This does not certify arbitrary positive measures, the asymptotic local-count hypothesis #B(a,512t)<=exp(eta n), a bound for the Euclidean maximal level set, or a dimension-uniform numerical value of C."
        ),
    }), 0


def load(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CertificateError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise CertificateError("input JSON must be one object")
    return data


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    good, good_code = certify(load(examples / "ball-small-cluster-tree-positive.json"))
    try:
        certify(load(examples / "ball-small-cluster-tree-overlap-rejected.json"))
    except CertificateError:
        rejected = True
    else:
        rejected = False
    return {"status": "exact-rational-self-test", "positive_exit": good_code,
            "overlap_rejected": rejected, "r285_frontier_mass": good["r285_frontier_mass"],
            "r286_antichain_mass": good["r286_antichain_mass"],
            "all_checks_passed": good_code == 0 and rejected and good["r285_frontier_mass"] == "2" and good["r286_antichain_mass"] == "2"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="finite small-cluster tree JSON certificate")
    group.add_argument("--self-test", action="store_true", help="run the accepted and rejected fixtures")
    args = parser.parse_args()
    try:
        result, code = certify(load(args.input)) if args.input else (self_test(), 0)
        print(json.dumps(result, indent=2, sort_keys=True))
        if code or (args.self_test and not result["all_checks_passed"]):
            raise SystemExit(1)
    except (CertificateError, ArithmeticError, OSError, ValueError) as exc:
        print(f"certificate error: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
