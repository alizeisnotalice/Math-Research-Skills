#!/usr/bin/env python3
"""Certify finite R251 support or R252 RMS cluster-label entropy bounds.

All geometry and displayed bounds use exact rational arithmetic. An entropy
cap in external mode is a contract from another rigorous argument. In
separated mode the program proves that the label is determined almost surely.
"""

from __future__ import annotations

import argparse
import json
from math import isqrt
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


class CertificateError(ValueError):
    """The supplied finite certificate is outside the R251 interface."""


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise CertificateError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{name} is not an exact rational") from exc


def positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise CertificateError(f"{name} must be a positive integer")
    return value


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise CertificateError(f"{name} must contain exactly {dimension} rational coordinates")
    return tuple(rational(item, f"{name}[{index}]") for index, item in enumerate(value))


def squared_distance(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum(((a - b) ** 2 for a, b in zip(left, right, strict=True)), Q())


def render(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: render(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [render(item) for item in value]
    return value


def rational_sqrt_upper(value: Q, name: str) -> Q:
    """Return a rational upper bound for sqrt(value), without floats."""
    if value < 0:
        raise CertificateError(f"{name} must be nonnegative")
    product = value.numerator * value.denominator
    root = isqrt(product)
    if root * root < product:
        root += 1
    # sqrt(p/q) = sqrt(p*q)/q for positive integers p,q.
    return Q(root, value.denominator)


def parse(data: dict[str, Any]) -> tuple[
    int, Q, Q, Q, list[tuple[Q, tuple[Q, ...], Q | None]], str, Q | None, str, Q | None, Q | None, str | None
]:
    required = {"ambient_dimension", "radius_lower", "radius_upper", "epsilon", "components", "entropy_mode"}
    optional = {"entropy_upper_bound", "rms_upper", "rms_squared_upper", "b_upper"}
    if not isinstance(data, dict) or required - set(data) or set(data) - (required | optional):
        raise CertificateError("input must contain the required fields and documented optional entropy/RMS/budget fields only")
    dimension = positive_int(data["ambient_dimension"], "ambient_dimension")
    r0 = rational(data["radius_lower"], "radius_lower")
    radius_upper = rational(data["radius_upper"], "radius_upper")
    epsilon = rational(data["epsilon"], "epsilon")
    if not 0 < r0 <= radius_upper:
        raise CertificateError("need 0 < radius_lower <= radius_upper")
    if not 0 < epsilon <= 1:
        raise CertificateError("epsilon must lie in (0,1]")
    rms_fields = [key for key in ("rms_upper", "rms_squared_upper", "b_upper") if key in data]
    allow_unbounded_components = bool(rms_fields) and data["entropy_mode"] == "external"
    raw = data["components"]
    if not isinstance(raw, list) or not raw:
        raise CertificateError("components must be a nonempty list")
    components: list[tuple[Q, tuple[Q, ...], Q | None]] = []
    for index, component in enumerate(raw):
        allowed_keys = ({"weight", "center", "support_radius"}, {"weight", "center"}) if allow_unbounded_components else ({"weight", "center", "support_radius"},)
        if not isinstance(component, dict) or set(component) not in allowed_keys:
            raise CertificateError(f"components[{index}] must contain weight, center, support_radius")
        weight = rational(component["weight"], f"components[{index}].weight")
        center = vector(component["center"], dimension, f"components[{index}].center")
        delta = rational(component["support_radius"], f"components[{index}].support_radius") if "support_radius" in component else None
        if weight <= 0 or (delta is not None and delta < 0):
            raise CertificateError(f"components[{index}] needs positive weight and nonnegative support_radius")
        components.append((weight, center, delta))
    if sum((weight for weight, _, _ in components), Q()) != 1:
        raise CertificateError("component weights must sum to one exactly")
    mode = data["entropy_mode"]
    if mode not in {"separated", "external"}:
        raise CertificateError("entropy_mode must be separated or external")
    cap = None
    if mode == "external":
        if "entropy_upper_bound" not in data:
            raise CertificateError("external entropy mode requires entropy_upper_bound")
        cap = rational(data["entropy_upper_bound"], "entropy_upper_bound")
        if cap < 0:
            raise CertificateError("entropy_upper_bound must be nonnegative")
    elif "entropy_upper_bound" in data:
        raise CertificateError("separated mode derives zero and does not accept entropy_upper_bound")
    if mode == "separated" and any(delta is None for _, _, delta in components):
        raise CertificateError("separated mode requires support_radius for every component")
    if len(rms_fields) > 1:
        raise CertificateError("supply at most one of rms_upper, rms_squared_upper, b_upper")
    if not rms_fields:
        return dimension, r0, radius_upper, epsilon, components, mode, cap, "support", None, None, None
    rms_field = rms_fields[0]
    supplied = rational(data[rms_field], rms_field)
    if supplied < 0:
        raise CertificateError(f"{rms_field} must be nonnegative")
    if rms_field == "b_upper":
        b_upper = supplied
        b_squared_upper = supplied * supplied
    elif rms_field == "rms_upper":
        b_squared_upper = dimension * supplied * supplied / (r0 * r0)
        b_upper = rational_sqrt_upper(b_squared_upper, "derived b upper bound")
    else:
        b_squared_upper = dimension * supplied / (r0 * r0)
        b_upper = rational_sqrt_upper(b_squared_upper, "derived b upper bound")
    return (
        dimension, r0, radius_upper, epsilon, components, mode, cap,
        "rms", b_upper, b_squared_upper, rms_field,
    )


def separation_records(components: list[tuple[Q, tuple[Q, ...], Q | None]], radius_upper: Q) -> tuple[bool, list[dict[str, Any]]]:
    records: list[dict[str, Any]] = []
    for i, (_, center_i, delta_i) in enumerate(components):
        for j, (_, center_j, delta_j) in enumerate(components[:i]):
            assert delta_i is not None and delta_j is not None
            separation = 2 * radius_upper + delta_i + delta_j
            actual = squared_distance(center_i, center_j)
            records.append({
                "component_pair": [j, i],
                "center_distance_squared": actual,
                "required_separation_squared": separation ** 2,
                "neighborhoods_disjoint_up_to_null_boundary": actual >= separation ** 2,
            })
    return all(record["neighborhoods_disjoint_up_to_null_boundary"] for record in records), records


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    (
        dimension, r0, radius_upper, epsilon, components, mode, cap,
        budget_mode, b_upper, b_squared_upper, rms_field,
    ) = parse(data)
    support_radii_declared = all(delta is not None for _, _, delta in components)
    separated, pairs = separation_records(components, radius_upper) if support_radii_declared else (False, [])
    if mode == "separated" and not separated:
        return render({
            "status": "rejected",
            "reason": "support neighborhoods overlap, so the zero label-entropy shortcut is unavailable",
            "pair_separation_checks": pairs,
        }), 1
    if mode == "separated":
        entropy = Q()
        provenance = "The radius_upper output neighborhoods are disjoint up to null boundaries, hence H(I|Y)=0."
    else:
        assert cap is not None
        entropy = cap
        provenance = (
            "The entropy cap is an external natural-log contract. This checker validates its "
            f"{'R252' if budget_mode == 'rms' else 'R251'} use only."
        )
    log_one_plus_lower = epsilon - epsilon * epsilon / 2
    entropy_multiplier = 2 * (1 / log_one_plus_lower + Q(3, 2))
    if budget_mode == "rms":
        assert b_upper is not None and b_squared_upper is not None and rms_field is not None
        rms_cost = 2 * b_upper + 8 * b_squared_upper
        bound = 1 + epsilon + rms_cost + entropy_multiplier * entropy
        return render({
            "status": "certified-rational-upper-bound",
            "scope": (
                "Finite labelled mixtures in Euclidean space under the declared R252 RMS/budget certificate. "
                "The bound covers the full strict-witness observation union at every common threshold for radii in the stated band."
            ),
            "ambient_dimension": dimension,
            "component_count": len(components),
            "radius_lower": r0,
            "radius_upper": radius_upper,
            "epsilon": epsilon,
            "entropy_mode": mode,
            "conditional_label_entropy_upper": entropy,
            "entropy_upper_provenance": provenance,
            "pair_separation_checks": pairs,
            "rms_budget_input": rms_field,
            "rms_b_upper": b_upper,
            "rms_b_squared_upper": b_squared_upper,
            "rms_cost_upper": rms_cost,
            "log_one_plus_epsilon_lower": log_one_plus_lower,
            "log_two_lower": Q(2, 3),
            "entropy_multiplier_upper": entropy_multiplier,
            "weak_type_ratio_upper": bound,
            "theorem": (
                "R252, with rational logarithm lower bounds and a rational upper bound for b=sqrt(n) D/r_0. "
                "The analytic estimate is J <= 2 sqrt(n) s/r_0 + (2/3)n s^2/r_0^2 for s <= rho/2, "
                "and J <= 8n s^2/r_0^2 for s > rho/2; averaging gives 1+epsilon+2b+8b^2 plus the entropy charge."
            ),
            "not_certified": (
                "The checker does not derive the declared RMS/b upper bound from component support radii, derive a continuous-law "
                "entropy cap in external mode, or prove an unrestricted Euclidean-ball weak-type endpoint bound. R253 shows that "
                "choosing a finite cluster decomposition separately for every input cannot by itself give a uniform endpoint bound."
            ),
        }), 0
    support_upper = sum(
        ((1 + epsilon) * weight * (1 + delta / r0) ** dimension for weight, _, delta in components), Q()
    )
    bound = support_upper + entropy_multiplier * entropy
    return render({
        "status": "certified-rational-upper-bound",
        "scope": (
            "Finite labelled mixtures in Euclidean space with all P_i supported in the listed closed balls. "
            "The bound covers the full strict-witness observation union at every common threshold for radii in the stated band."
        ),
        "ambient_dimension": dimension,
        "component_count": len(components),
        "radius_lower": r0,
        "radius_upper": radius_upper,
        "epsilon": epsilon,
        "entropy_mode": mode,
        "conditional_label_entropy_upper": entropy,
        "entropy_upper_provenance": provenance,
        "pair_separation_checks": pairs,
        "log_one_plus_epsilon_lower": log_one_plus_lower,
        "log_two_lower": Q(2, 3),
        "entropy_multiplier_upper": entropy_multiplier,
        "support_union_weighted_upper": support_upper,
        "weak_type_ratio_upper": bound,
        "theorem": (
            "R251, with rational logarithm lower bounds. The support term is a labelwise sum upper bound for the "
            "actual Minkowski-union term and can be nonsharp."
        ),
        "not_certified": (
            "The checker does not verify an arbitrary component support, derive a continuous-law entropy cap in external mode, "
            "or prove an unrestricted Euclidean-ball weak-type endpoint bound."
        ),
    }), 0


def load(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CertificateError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise CertificateError("input JSON must contain one object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    separated, separated_code = certify(load(examples / "ball-cluster-entropy-separated.json"))
    external, external_code = certify(load(examples / "ball-cluster-entropy-external.json"))
    rejected, rejected_code = certify(load(examples / "ball-cluster-entropy-overlap-rejected.json"))
    rms_b, rms_b_code = certify(load(examples / "ball-cluster-rms-b-upper.json"))
    rms_squared, rms_squared_code = certify(load(examples / "ball-cluster-rms-squared.json"))
    return render({
        "status": "exact-rational-self-test",
        "separated_exit": separated_code,
        "external_exit": external_code,
        "overlap_rejected_exit": rejected_code,
        "rms_b_exit": rms_b_code,
        "rms_squared_exit": rms_squared_code,
        "separated_entropy": separated.get("conditional_label_entropy_upper"),
        "separated_weak_ratio_upper": separated.get("weak_type_ratio_upper"),
        "external_weak_ratio_upper": external.get("weak_type_ratio_upper"),
        "rms_b_weak_ratio_upper": rms_b.get("weak_type_ratio_upper"),
        "rms_squared_weak_ratio_upper": rms_squared.get("weak_type_ratio_upper"),
        "all_checks_passed": (
            separated_code == 0 and external_code == 0 and rejected_code == 1
            and separated["conditional_label_entropy_upper"] == "0"
            and separated["weak_type_ratio_upper"] == "3/2"
            and external["weak_type_ratio_upper"] == "23/3"
            and rms_b_code == 0 and rms_squared_code == 0
            and rms_b["weak_type_ratio_upper"] == "6"
            and rms_squared["weak_type_ratio_upper"] == "5/2"
        ),
    })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="cluster-label entropy JSON certificate")
    group.add_argument("--self-test", action="store_true", help="run accepted and rejected fixtures")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certify(load(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except CertificateError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
