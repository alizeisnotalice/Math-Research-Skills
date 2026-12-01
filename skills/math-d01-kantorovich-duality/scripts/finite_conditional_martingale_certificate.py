#!/usr/bin/env python3
"""Verify an exact finite, stratum-wise martingale coupling witness.

The input is a scalar rational model: source and target atoms carry a common
stratum label and ``joint_plan`` is in source-major order.  A successful run
checks both marginals, forbids cross-stratum mass, and checks
E[Y | X=x, stratum] = x at every positive source atom.  It consequently
certifies the finite conditional convex-order implication by Jensen; it does
not construct a plan from stop-loss inequalities or select a kernel on a
general measurable parameter space.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable


def sm(values: Iterable[Fraction]) -> Fraction:
    return sum(values, Fraction(0))


def q(value: Any) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError("all numerical values must be exact integer/rational strings, not floats")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational value: {value!r}") from exc


def qs(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def labels(raw: Any, expected: int, name: str) -> list[str]:
    if not isinstance(raw, list) or len(raw) != expected or any(not isinstance(v, str) or not v for v in raw):
        raise ValueError(f"{name} must be {expected} nonempty strings")
    return raw


def rationals(raw: Any, name: str) -> list[Fraction]:
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{name} must be a nonempty list")
    return [q(value) for value in raw]


def parse(data: dict[str, Any]) -> tuple[list[str], list[str], list[Fraction], list[Fraction], list[Fraction], list[Fraction], list[Fraction]]:
    x = rationals(data.get("source_values"), "source_values")
    y = rationals(data.get("target_values"), "target_values")
    p = rationals(data.get("source_masses"), "source_masses")
    r = rationals(data.get("target_masses"), "target_masses")
    if len(x) != len(p) or len(y) != len(r):
        raise ValueError("each support vector must have the matching mass-vector length")
    if any(v < 0 for v in p + r) or sm(p) != 1 or sm(r) != 1:
        raise ValueError("source_masses and target_masses must each be nonnegative probability vectors")
    source_strata = labels(data.get("source_strata"), len(x), "source_strata")
    target_strata = labels(data.get("target_strata"), len(y), "target_strata")
    plan = rationals(data.get("joint_plan"), "joint_plan")
    if len(plan) != len(x) * len(y) or any(v < 0 for v in plan):
        raise ValueError("joint_plan must be a nonnegative source-major array of length len(source_values)*len(target_values)")
    return source_strata, target_strata, x, y, p, r, plan


def certify(data: dict[str, Any]) -> dict[str, Any]:
    ss, ts, x, y, p, r, plan = parse(data)
    m, n = len(x), len(y)
    row = [sm(plan[i * n + j] for j in range(n)) for i in range(m)]
    col = [sm(plan[i * n + j] for i in range(m)) for j in range(n)]
    source_by_stratum: dict[str, Fraction] = defaultdict(Fraction)
    target_by_stratum: dict[str, Fraction] = defaultdict(Fraction)
    for label, mass in zip(ss, p, strict=True):
        source_by_stratum[label] += mass
    for label, mass in zip(ts, r, strict=True):
        target_by_stratum[label] += mass
    strata = sorted(set(ss) | set(ts))
    stratum_residual = {label: source_by_stratum[label] - target_by_stratum[label] for label in strata}
    cross_stratum = sm(plan[i * n + j] for i in range(m) for j in range(n) if ss[i] != ts[j])
    conditional_residual = [sm(y[j] * plan[i * n + j] for j in range(n)) - x[i] * p[i] for i in range(m)]
    mean_residual: dict[str, Fraction] = {}
    stop_loss: dict[str, list[dict[str, str]]] = {}
    stop_loss_ok: dict[str, bool] = {}
    for label in strata:
        source_mean = sm(x[i] * p[i] for i in range(m) if ss[i] == label)
        target_mean = sm(y[j] * r[j] for j in range(n) if ts[j] == label)
        mean_residual[label] = source_mean - target_mean
        knots = sorted({x[i] for i in range(m) if ss[i] == label} | {y[j] for j in range(n) if ts[j] == label})
        rows: list[dict[str, str]] = []
        valid = mean_residual[label] == 0
        for knot in knots:
            source_loss = sm(p[i] * max(x[i] - knot, 0) for i in range(m) if ss[i] == label)
            target_loss = sm(r[j] * max(y[j] - knot, 0) for j in range(n) if ts[j] == label)
            residual = target_loss - source_loss
            valid = valid and residual >= 0
            rows.append({"knot": qs(knot), "source_stop_loss": qs(source_loss), "target_stop_loss": qs(target_loss), "target_minus_source": qs(residual)})
        stop_loss[label] = rows
        stop_loss_ok[label] = valid
    marginal_ok = row == p and col == r
    stratum_ok = all(value == 0 for value in stratum_residual.values()) and cross_stratum == 0
    martingale_ok = all(value == 0 for value in conditional_residual)
    witness = marginal_ok and stratum_ok and martingale_ok
    return {
        "certificate_kind": "finite scalar conditional martingale coupling (exact rationals)",
        "convention": {
            "joint_plan": "source-major: joint_plan[i * n_target + j] is mass at source atom i and target atom j",
            "martingale": "for every source atom i, sum_j target_value[j] * plan[i,j] = source_value[i] * source_mass[i]",
            "conditionality": "mass is forbidden across distinct stratum labels",
        },
        "marginals": {"source_actual": [qs(v) for v in row], "source_residual": [qs(row[i] - p[i]) for i in range(m)], "target_actual": [qs(v) for v in col], "target_residual": [qs(col[j] - r[j]) for j in range(n)]},
        "strata": {"mass_residual": {label: qs(value) for label, value in stratum_residual.items()}, "cross_stratum_mass": qs(cross_stratum)},
        "martingale": {"rowwise_first_moment_residual": [qs(value) for value in conditional_residual]},
        "one_dimensional_convex_order_diagnostic": {"mean_residual_by_stratum": {label: qs(value) for label, value in mean_residual.items()}, "stop_loss_at_support_knots": stop_loss, "holds_by_stratum": stop_loss_ok},
        "martingale_witness": witness,
        "conclusion": "A true witness certifies source <=cx target conditionally on the finite stratum label by conditional Jensen." if witness else "No conditional martingale-coupling certificate was supplied; stop-loss diagnostics alone are not treated as a constructed coupling.",
        "limits": ["Only finite scalar supports and explicit rational plans are checked.", "This does not establish the Leskela--Vihola measurable-selection result for arbitrary measurable parameter spaces or regular conditional laws.", "For increasing-convex order, use a separate submartingale certificate; this checker requires equality of conditional means."],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        result = certify(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    payload = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    else:
        sys.stdout.write(payload)
    return 0 if result["martingale_witness"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
