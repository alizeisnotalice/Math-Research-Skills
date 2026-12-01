#!/usr/bin/env python3
"""Certify the finite-source hypothesis in the R255 directional transport lemma.

All algebraic checks use ``fractions.Fraction``.  Decimal output is only a
display aid; the returned bounds are rational upper bounds.  This checker does
not estimate a maximal-function norm from samples.
"""
import argparse
import json
import math
import sys
from fractions import Fraction as Q


def rat(value, label):
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} is not a rational literal: {value!r}") from exc


def vec(values, n, label):
    if not isinstance(values, list) or len(values) != n:
        raise ValueError(f"{label} must be a length-{n} list")
    return [rat(v, f"{label}[{i}]") for i, v in enumerate(values)]


def psd_schur(matrix, label):
    """Exact O(n^3) PSD check by recursive Schur complements.

    A zero diagonal pivot in a PSD matrix has a zero cross row; otherwise the
    corresponding 2-by-2 principal minor is negative.  Positive pivots permit
    an exact Schur complement.  This avoids enumerating principal minors.
    """
    a = [row[:] for row in matrix]
    while a:
        pivot = a[0][0]
        if pivot < 0:
            raise ValueError(f"{label} has negative Schur pivot {pivot}")
        cross = a[0][1:]
        if pivot == 0:
            if any(cross):
                raise ValueError(f"{label} has zero pivot with nonzero cross row")
            a = [row[1:] for row in a[1:]]
            continue
        a = [
            [a[i][j] - a[i][0] * a[0][j] / pivot for j in range(1, len(a))]
            for i in range(1, len(a))
        ]


def exp_upper(x, terms):
    """Rational upper bound for exp(x), x >= 0, by a geometric tail."""
    if x < 0 or terms < 0 or x >= terms + 2:
        raise ValueError("invalid exponential-tail parameters")
    partial = Q(0)
    factorial = 1
    power = Q(1)
    for k in range(terms + 1):
        if k:
            power *= x
            factorial *= k
        partial += power / factorial
    next_term = power * x / (factorial * (terms + 1))
    ratio = x / (terms + 2)
    return partial + next_term / (1 - ratio)


def exp_lower(x, terms):
    if x < 0 or terms < 0:
        raise ValueError("invalid exponential-series parameters")
    partial = Q(0)
    factorial = 1
    power = Q(1)
    for k in range(terms + 1):
        if k:
            power *= x
            factorial *= k
        partial += power / factorial
    return partial


def read_certificate(path):
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if data.get("mode") != "directional-radius-transport":
        raise ValueError("mode must be directional-radius-transport")
    n = data.get("dimension")
    if not isinstance(n, int) or n < 1:
        raise ValueError("dimension must be a positive integer")
    radius = rat(data.get("radius"), "radius")
    delta = rat(data.get("delta"), "delta")
    tau = rat(data.get("tau"), "tau")
    b_upper = rat(data.get("b_upper"), "b_upper")
    terms = data.get("exp_series_terms", 8)
    if radius <= 0 or delta < 0 or tau <= 0 or b_upper < 0:
        raise ValueError("require radius,tau > 0 and delta,b_upper >= 0")
    if not isinstance(terms, int):
        raise ValueError("exp_series_terms must be an integer")
    if b_upper * b_upper * radius * radius < n * delta * delta:
        raise ValueError(
            "b_upper is too small: it does not certify b=sqrt(n)*delta/radius <= b_upper"
        )
    groups = data.get("source_groups")
    if not isinstance(groups, list) or not groups:
        raise ValueError("source_groups must be a nonempty list")
    covariance_margins = []
    for group_no, group in enumerate(groups):
        vec(group.get("source"), n, f"source_groups[{group_no}].source")
        atoms = group.get("displacements")
        if not isinstance(atoms, list) or not atoms:
            raise ValueError(f"source group {group_no} has no displacement law")
        total = Q(0)
        moment = [[Q(0) for _ in range(n)] for _ in range(n)]
        for atom_no, atom in enumerate(atoms):
            weight = rat(atom.get("probability"), f"group {group_no} probability {atom_no}")
            if weight < 0:
                raise ValueError("displacement probabilities must be nonnegative")
            displacement = vec(atom.get("vector"), n, f"group {group_no} vector {atom_no}")
            total += weight
            for i in range(n):
                for j in range(n):
                    moment[i][j] += weight * displacement[i] * displacement[j]
        if total != 1:
            raise ValueError(f"source group {group_no} probabilities sum to {total}, not 1")
        margin = [
            [((delta * delta / n) if i == j else Q(0)) - moment[i][j] for j in range(n)]
            for i in range(n)
        ]
        psd_schur(margin, f"source group {group_no} directional-moment margin")
        covariance_margins.append(margin)
    p_upper = (b_upper * b_upper + 2 * b_upper) / (2 * tau)
    if p_upper >= 1:
        raise ValueError(f"one-sided denominator fails: p_upper={p_upper} is not < 1")
    etau = exp_upper(tau, terms)
    kappa = exp_upper(tau / n, terms)
    kappa_lower = exp_lower(tau / n, terms)
    dilation_volume_loss = (kappa / kappa_lower) ** n
    return {
        "status": "accepted",
        "theorem": "R255 finite-source directional transport certificate",
        "dimension": n,
        "radius": str(radius),
        "delta": str(delta),
        "tau": str(tau),
        "b_upper": str(b_upper),
        "p_upper": str(p_upper),
        "exp_tau_upper": str(etau),
        "radius_dilation_exact_symbol": f"exp(({tau})/{n})",
        "exp_tau_over_n_lower": str(kappa_lower),
        "exp_tau_over_n_upper": str(kappa),
        "upper_dilation_volume_factor_upper": str(dilation_volume_loss),
        "average_comparison_factor_upper": str(etau / (1 - p_upper)),
        "average_comparison_factor_at_upper_dilation": str(
            etau * dilation_volume_loss / (1 - p_upper)
        ),
        "source_groups_checked": len(groups),
        "geometric_contract": (
            "For every listed source separately, E[D D^T | source] <= delta^2/n I. "
            "The conclusion is only A_r P <= exp(tau)/(1-p) A_(exp(tau/n) r) Q at this r; "
            "Replacing the exact radius by the reported rational upper radius incurs the reported "
            "volume factor."
        ),
    }


def numerical_self_test():
    """Finite 1-D grid replay; numerical evidence, deliberately not a proof."""
    source = [(-2.0, 0.2), (0.0, 0.5), (3.0, 0.3)]
    delta, tau, b_upper = 1.0 / 16, 0.5, 1.0 / 16
    p = (b_upper * b_upper + 2 * b_upper) / (2 * tau)
    factor = math.exp(tau) / (1 - p)
    kappa = math.exp(tau)
    checks, least_slack = 0, float("inf")
    for radius in (1.0, 2.0, 3.0):
        for j in range(-50, 51):
            x = j / 10.0
            before = sum(weight for point, weight in source if abs(point - x) < radius)
            after = sum(
                weight / 2
                for point, weight in source
                for signed in (-delta, delta)
                if abs(point + signed - x) < kappa * radius
            )
            least_slack = min(least_slack, factor * after - before)
            checks += 1
    return {"numerical_grid_checks": checks, "least_unscaled_mass_slack": least_slack}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", help="JSON finite-source certificate")
    parser.add_argument("--self-test", action="store_true", help="also run a floating-point finite grid replay")
    args = parser.parse_args()
    if not args.certificate and not args.self_test:
        parser.error("supply a certificate and/or --self-test")
    try:
        result = read_certificate(args.certificate) if args.certificate else {}
        if args.self_test:
            result["finite_numerical_replay"] = numerical_self_test()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())
