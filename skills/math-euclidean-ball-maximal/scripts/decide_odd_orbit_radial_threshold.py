#!/usr/bin/env python3
"""Exact strict radial thresholds for finite odd-sphere orbit mixtures.

For odd transverse dimension m>=3, every orbit cap is a rational polynomial
between tangencies.  This program decides M(s)>tau*s**(d/2) with exact
Fractions by applying Sturm root isolation to M(s)^2-tau^2*s^d.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import sys
from typing import Any

from certify_axial_orbit_ball_mass import certificate, read_case, rational, show
from spherical_cap_mass_interval import odd_cap_mass

Q = Fraction
Poly = list[Q]  # coefficient of s**index


def clean(p: Poly) -> Poly:
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(a: Poly, b: Poly) -> Poly:
    out = [Q() for _ in range(max(len(a), len(b)))]
    for i, v in enumerate(a): out[i] += v
    for i, v in enumerate(b): out[i] += v
    return clean(out)


def scale(p: Poly, c: Q) -> Poly:
    return clean([c * v for v in p])


def mul(a: Poly, b: Poly) -> Poly:
    if not a or not b: return []
    out = [Q() for _ in range(len(a) + len(b) - 1)]
    for i, u in enumerate(a):
        for j, v in enumerate(b): out[i + j] += u * v
    return clean(out)


def pow_poly(p: Poly, n: int) -> Poly:
    out, base = [Q(1)], p
    while n:
        if n & 1: out = mul(out, base)
        base = mul(base, base)
        n >>= 1
    return out


def ev(p: Poly, x: Q) -> Q:
    out = Q()
    for c in reversed(p): out = out * x + c
    return out


def deriv(p: Poly) -> Poly:
    return clean([Q(i) * c for i, c in enumerate(p)][1:])


def rem(a: Poly, b: Poly) -> Poly:
    a, degree = list(a), len(b) - 1
    while a and len(a) - 1 >= degree:
        offset, factor = len(a) - 1 - degree, a[-1] / b[-1]
        for i, c in enumerate(b): a[i + offset] -= factor * c
        a = clean(a)
    return a


def monic(p: Poly) -> Poly:
    p = clean(p)
    return scale(p, Q(1) / p[-1]) if p else []


def gcd(a: Poly, b: Poly) -> Poly:
    a, b = monic(a), monic(b)
    while b:
        a, b = b, monic(rem(a, b))
    return a


def exact_quotient(a: Poly, b: Poly) -> Poly:
    out = [Q() for _ in range(len(a) - len(b) + 1)]
    a, degree = list(a), len(b) - 1
    while a and len(a) - 1 >= degree:
        offset, factor = len(a) - 1 - degree, a[-1] / b[-1]
        out[offset] = factor
        for i, c in enumerate(b): a[i + offset] -= factor * c
        a = clean(a)
    if a: raise ArithmeticError("non-exact polynomial quotient")
    return clean(out)


def sturm(p: Poly) -> list[Poly]:
    if len(p) <= 1: return []
    factor = gcd(p, deriv(p))
    p = monic(exact_quotient(p, factor)) if len(factor) > 1 else monic(p)
    seq = [p, deriv(p)]
    while seq[-1]:
        nxt = scale(rem(seq[-2], seq[-1]), Q(-1))
        if not nxt: break
        seq.append(nxt)
    return seq


def variation(seq: list[Poly], x: Q) -> int:
    signs = []
    for p in seq:
        value = ev(p, x)
        if value: signs.append(1 if value > 0 else -1)
    return sum(a != b for a, b in zip(signs, signs[1:]))


def roots_open(p: Poly, seq: list[Poly], left: Q, right: Q) -> int:
    """Exact distinct-root count in (left,right), excluding both endpoints."""
    if not seq: return 0
    count = variation(seq, left) - variation(seq, right) - int(ev(p, right) == 0)
    if count < 0: raise ArithmeticError("negative Sturm count")
    return count


def one_sided_sign(p: Poly, endpoint: Q, direction: int) -> int:
    """Sign immediately to the right (+1) or left (-1) of an endpoint.

    The first nonzero Taylor coefficient is exact.  This avoids attempting to
    separate a repeated irrational root forever by dyadic bisection.
    """
    order, current = 0, p
    while current:
        value = ev(current, endpoint)
        if value:
            sign = 1 if value > 0 else -1
            return sign if direction > 0 or order % 2 == 0 else -sign
        current, order = deriv(current), order + 1
    raise ArithmeticError("zero polynomial has no one-sided sign")


def approach_positive(p: Poly, left: Q, right: Q, from_left: bool) -> Q:
    """Find a rational positive point in a certified positive one-sided germ."""
    denominator = 2
    while True:
        point = left + (right - left) / denominator if from_left else right - (right - left) / denominator
        if ev(p, point) > 0:
            return point
        denominator *= 2


def positive_point(p: Poly, left: Q, right: Q) -> Q | None:
    """Return a rational interior point with p>0, or exactly certify no such point."""
    p = clean(p)
    if not p: return None
    seq = sturm(p)
    todo = [(left, right, roots_open(p, seq, left, right))]
    while todo:
        a, b, count = todo.pop()
        if one_sided_sign(p, a, 1) > 0:
            return approach_positive(p, a, b, True)
        if one_sided_sign(p, b, -1) > 0:
            return approach_positive(p, a, b, False)
        # With no roots there is one component, and with one distinct root the
        # two components are precisely the endpoint germs just checked.
        if count <= 1: continue
        mid = (a + b) / 2
        lcount, rcount = roots_open(p, seq, a, mid), roots_open(p, seq, mid, b)
        if lcount + rcount + int(ev(p, mid) == 0) != count:
            raise ArithmeticError("inconsistent Sturm bisection")
        # Left first makes witnesses reproducible, without assuming a numeric approximation.
        todo.append((mid, b, rcount))
        todo.append((a, mid, lcount))
    return None


def cap_poly(m: int, t: Poly) -> Poly:
    """The shared exact odd_cap_mass formula with t replaced by an affine polynomial."""
    ell, result = (m - 1) // 2, []
    density = Q(ell * comb(2 * ell, ell), 4 ** ell)
    for j in range(ell):
        c = density * (-1) ** j * comb(ell - 1, j) / (2 * j + 1)
        result = add(result, [c])
        result = add(result, scale(pow_poly(t, 2 * j + 1), -c))
    return result


def parse(data: dict[str, Any]) -> tuple[int, int, Q, Q, list[tuple[Q, Q, Q]]]:
    required = {"axial_dimension", "transverse_dimension", "query_axial", "query_transverse_radius", "atoms", "threshold"}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("input fields are " + ", ".join(sorted(required)))
    tau = rational(data["threshold"], "threshold")
    if tau < 0: raise ValueError("threshold must be nonnegative")
    checked, _ = certificate({
        "axial_dimension": data["axial_dimension"], "transverse_dimension": data["transverse_dimension"],
        "query_axial": data["query_axial"], "query_transverse_radius": data["query_transverse_radius"],
        "ball_squared_radius": "1", "atoms": data["atoms"], "claimed_mass_lower": "0",
    })
    m = checked["transverse_dimension"]
    if m < 3 or m % 2 == 0: raise ValueError("requires odd transverse_dimension at least 3")
    orbits = [(Q(row["axial_squared_distance"]), Q(row["transverse_radius"]), Q(row["mass"]))
              for row in checked["atom_certificates"]]
    return checked["ambient_dimension"], m, Q(data["query_transverse_radius"]), tau, orbits


def knots_and_jumps(r: Q, orbits: list[tuple[Q, Q, Q]]) -> tuple[list[Q], list[Q]]:
    knots, jumps = set(), set()
    for axial, rho, _ in orbits:
        start, finish = axial + (r - rho) ** 2, axial + (r + rho) ** 2
        knots.update((start, finish))
        if start == finish: jumps.add(start)
    return sorted(knots), sorted(jumps)


def mass_on_cell(sample: Q, m: int, r: Q, orbits: list[tuple[Q, Q, Q]]) -> Poly:
    out: Poly = []
    for axial, rho, mass in orbits:
        start, finish = axial + (r - rho) ** 2, axial + (r + rho) ** 2
        if start == finish:
            if sample > start: out = add(out, [mass])  # jump belongs only to the right open cell
        elif sample < start:
            pass
        elif sample > finish:
            out = add(out, [mass])
        else:
            den = 2 * r * rho
            t = [(axial + r * r + rho * rho) / den, Q(-1) / den]
            orbit = cap_poly(m, t)
            if ev(orbit, sample) != odd_cap_mass(m, ev(t, sample)):
                raise ArithmeticError("odd cap polynomial consistency failure")
            out = add(out, scale(orbit, mass))
    return out


def compare_poly(mass: Poly, tau: Q, dimension: int) -> Poly:
    out = mul(mass, mass)
    out += [Q()] * max(0, dimension + 1 - len(out))
    out[dimension] -= tau * tau
    return clean(out)


def tail_bound(last: Q, total: Q, tau: Q, dimension: int) -> Q:
    bound = max(Q(1), Q(last.numerator // last.denominator + 1))
    while tau * tau * bound ** dimension <= total * total: bound *= 2
    return bound


def decide(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    dimension, m, r, tau, orbits = parse(data)
    knots, jumps = knots_and_jumps(r, orbits)
    near = min(axial + (r - rho) ** 2 for axial, rho, _ in orbits)
    total = sum((mass for _, _, mass in orbits), Q())
    boundaries = [Q()] + [x for x in knots if x > 0]
    cells = [(a, b) for a, b in zip(boundaries, boundaries[1:]) if a < b]
    last = knots[-1]
    end = last + 1 if tau == 0 else tail_bound(last, total, tau, dimension)
    if last < end: cells.append((last, end))
    for number, (left, right) in enumerate(cells, 1):
        mass = mass_on_cell((left + right) / 2, m, r, orbits)
        poly = compare_poly(mass, tau, dimension)
        witness = positive_point(poly, left, right)
        if witness is not None:
            value, margin = ev(mass, witness), ev(poly, witness)
            return {"status": "accepted", "strict_superlevel_exists": True,
                    "ambient_dimension": dimension, "transverse_dimension": m, "threshold": show(tau),
                    "strict_condition": "M(s) > threshold * s^(ambient_dimension/2)",
                    "squared_condition": "M(s)^2 - threshold^2*s^ambient_dimension > 0",
                    "strict_open_ball": True, "minimum_squared_support_distance": show(near),
                    "source_orbit_meets_query": near == 0, "witness_squared_radius": show(witness),
                    "witness_open_cell": [show(left), show(right)], "witness_mass": show(value),
                    "witness_squared_margin": show(margin), "tangency_knots": [show(x) for x in knots],
                    "fixed_distance_jump_knots": [show(x) for x in jumps], "audited_cells_before_witness": number,
                    "decision_method": "exact Fraction polynomial arithmetic and Sturm root isolation",
                    "dependency_note": "Python standard library only; SymPy is not required.",
                    "scope_limit": "One fixed query and finite orbit mixture; not a maximal-function weak-type estimate."}, 0
    return {"status": "rejected", "strict_superlevel_exists": False,
            "ambient_dimension": dimension, "transverse_dimension": m, "threshold": show(tau),
            "strict_condition": "M(s) > threshold * s^(ambient_dimension/2)", "strict_open_ball": True,
            "minimum_squared_support_distance": show(near), "source_orbit_meets_query": near == 0,
            "tangency_knots": [show(x) for x in knots], "fixed_distance_jump_knots": [show(x) for x in jumps],
            "audited_cells": len(cells), "decision_method": "exact Fraction polynomial arithmetic and Sturm root isolation",
            "dependency_note": "Python standard library only; SymPy is not required.",
            "scope_limit": "One fixed query and finite orbit mixture; not a maximal-function weak-type estimate."}, 1


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    pos, pc = decide(read_case(examples / "odd-orbit-radial-threshold-positive.json"))
    neg, nc = decide(read_case(examples / "odd-orbit-radial-threshold-rejected.json"))
    equality, ec = decide(read_case(examples / "odd-orbit-radial-threshold-equality.json"))
    lo, lc = decide(read_case(examples / "odd-orbit-radial-threshold-equality-lower.json"))
    hi, hc = decide(read_case(examples / "odd-orbit-radial-threshold-equality-higher.json"))
    irrational_double_root = positive_point([Q(-4), Q(), Q(4), Q(), Q(-1)], Q(), Q(3))
    d, m, r, tau, orbits = parse(read_case(examples / "odd-orbit-radial-threshold-equality.json"))
    m5_mass_formula = mass_on_cell(Q(2), m, r, orbits) == [Q(13, 256), Q(-27, 256), Q(15, 256), Q(-1, 256)]
    return {"status": "exact-sturm-self-test", "exit_codes": [pc, nc, ec, lc, hc],
            "positive_witness": pos.get("witness_squared_radius"), "equality_status": equality["status"],
            "m5_mass_formula": m5_mass_formula,
            "all_checks_passed": pc == 0 and nc == 1 and ec == 1 and lc == 0 and hc == 1
            and pos["witness_squared_radius"] == "1/2" and pos["witness_squared_margin"] == "1/128"
            and irrational_double_root is None and d == 6 and tau == Q(1, 169) and m5_mass_formula}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path); group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True)); return 0
        result, code = decide(read_case(args.input))
        print(json.dumps(result, indent=2, sort_keys=True)); return code
    except (ArithmeticError, OSError, ValueError) as error:
        print(json.dumps({"status": "invalid-input", "reason": str(error)}, sort_keys=True), file=sys.stderr); return 2


if __name__ == "__main__":
    raise SystemExit(main())
