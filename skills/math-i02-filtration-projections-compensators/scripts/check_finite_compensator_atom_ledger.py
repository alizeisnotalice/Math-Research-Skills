#!/usr/bin/env python3
"""Check an exact finite predictable-atom split for a compensator integral.

The input is an explicitly supplied finite collection of deterministic
predictable atoms. It checks the atomwise decomposition in equation (7.19)
of Kennerberg's proof and finite-grid forms of LG0, LU, and BEp.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def rat(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{label} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} is not a rational number") from error


def measure(entries, label):
    if not isinstance(entries, list):
        raise ValueError(f"{label} must be a list")
    result = {}
    for index, row in enumerate(entries):
        if not isinstance(row, dict) or set(row) != {"mark", "mass"}:
            raise ValueError(f"{label}[{index}] must contain mark and mass")
        mark = rat(row["mark"], f"{label}[{index}].mark")
        mass = rat(row["mass"], f"{label}[{index}].mass")
        if mass < 0:
            raise ValueError(f"{label}[{index}].mass must be nonnegative")
        if mark in result:
            raise ValueError(f"{label} repeats mark {mark}")
        result[mark] = mass
    if sum(result.values()) > 1:
        raise ValueError(f"{label} has total mass greater than one")
    return result


def function(values, support, label):
    if not isinstance(values, dict):
        raise ValueError(f"{label} must be an object keyed by exact marks")
    converted = {rat(mark, f"{label} key"): rat(value, f"{label}[{mark}]")
                 for mark, value in values.items()}
    if set(converted) != support:
        raise ValueError(f"{label} must be specified on every positive-mass mark")
    return converted


def integral(values, source):
    return sum((values[mark] * mass for mark, mass in source.items()), Fraction())


def tail(values, source, threshold):
    selected = {mark: mass for mark, mass in source.items() if abs(mark) > threshold}
    return integral(values, selected), sum(selected.values(), Fraction())


def check(document):
    required = {
        "p", "shared_filtration_certified", "local_finite_variation_certified",
        "lg0_certified", "lu_certified", "jc_certified", "atoms",
        "claimed_total_p_variation",
    }
    if not isinstance(document, dict) or set(document) != required:
        raise ValueError(f"expected exactly {sorted(required)}")
    p = document["p"]
    if type(p) is not int or p < 2:
        raise ValueError("this exact finite checker requires an integer p >= 2")
    for name in ("shared_filtration_certified", "local_finite_variation_certified",
                 "lg0_certified", "lu_certified", "jc_certified"):
        if document[name] is not True:
            raise ValueError(f"{name} must be explicitly certified")
    atoms = document["atoms"]
    if not isinstance(atoms, list) or not atoms:
        raise ValueError("atoms must be a nonempty list")
    previous_time = None
    records, total_terms = [], []
    p_energy, p_energy_n = Fraction(), Fraction()
    for index, atom in enumerate(atoms):
        fields = {
            "time", "nu", "nu_n", "f", "f_n", "local_radius",
            "claimed_linear_bound", "claimed_uniform_difference",
            "tail_threshold", "tail_constant",
        }
        if not isinstance(atom, dict) or set(atom) != fields:
            raise ValueError(f"atom {index} has an unexpected schema")
        time = rat(atom["time"], f"atoms[{index}].time")
        if time <= 0 or previous_time is not None and time <= previous_time:
            raise ValueError("atom times must be strictly increasing positive rationals")
        previous_time = time
        nu = measure(atom["nu"], f"atoms[{index}].nu")
        nu_n = measure(atom["nu_n"], f"atoms[{index}].nu_n")
        support = {
            mark
            for mark in set(nu) | set(nu_n)
            if nu.get(mark, Fraction()) > 0 or nu_n.get(mark, Fraction()) > 0
        }
        if not support:
            raise ValueError(f"atom {index} needs a positive-mass mark")
        f = function(atom["f"], support, f"atoms[{index}].f")
        f_n = function(atom["f_n"], support, f"atoms[{index}].f_n")
        radius = rat(atom["local_radius"], f"atoms[{index}].local_radius")
        linear = rat(atom["claimed_linear_bound"], f"atoms[{index}].claimed_linear_bound")
        uniform = rat(atom["claimed_uniform_difference"], f"atoms[{index}].claimed_uniform_difference")
        threshold = rat(atom["tail_threshold"], f"atoms[{index}].tail_threshold")
        constant = rat(atom["tail_constant"], f"atoms[{index}].tail_constant")
        if radius <= 0 or any(item < 0 for item in (linear, uniform, threshold, constant)):
            raise ValueError("radius must be positive and all claimed bounds nonnegative")
        for mark in support:
            if abs(mark) <= radius and abs(f[mark]) + abs(f_n[mark]) > linear * abs(mark):
                raise ValueError(f"LG0 linear bound fails at atom {index}, mark {mark}")
            if abs(f_n[mark] - f[mark]) > uniform:
                raise ValueError(f"LU finite-grid bound fails at atom {index}, mark {mark}")
        beta_n, alpha_n = tail(f_n, nu_n, threshold)
        beta_cross, alpha = tail(f_n, nu, threshold)
        beta, _ = tail(f, nu, threshold)
        for name, beta_value, alpha_value in (
            ("nu_n", beta_n, alpha_n), ("cross", beta_cross, alpha), ("nu", beta, alpha)
        ):
            if abs(beta_value) ** p > constant * alpha_value:
                raise ValueError(f"BEp tail inequality fails at atom {index} for {name}")
        fixed = integral({mark: f_n[mark] - f[mark] for mark in support}, nu)
        changing = integral(f_n, {mark: nu_n.get(mark, Fraction()) - nu.get(mark, Fraction())
                                  for mark in support})
        total = integral(f_n, nu_n) - integral(f, nu)
        if total != fixed + changing:
            raise AssertionError("atomwise compensator split failed")
        total_terms.append(total)
        p_energy += sum((abs(mark) ** p * mass for mark, mass in nu.items()), Fraction())
        p_energy_n += sum((abs(mark) ** p * mass for mark, mass in nu_n.items()), Fraction())
        records.append({
            "time": str(time),
            "fixed_compensator_integrand_term": str(fixed),
            "changing_compensator_term": str(changing),
            "total_compensator_increment": str(total),
            "nu_n_tail_mass": str(alpha_n),
            "nu_tail_mass": str(alpha),
            "nu_n_tail_barycenter": str(beta_n),
            "cross_tail_barycenter": str(beta_cross),
            "nu_tail_barycenter": str(beta),
        })
    variation = sum((abs(value) ** p for value in total_terms), Fraction())
    claimed = rat(document["claimed_total_p_variation"], "claimed_total_p_variation")
    if variation != claimed:
        raise ValueError(f"claimed_total_p_variation is {claimed}, but exact finite ledger gives {variation}")
    return {
        "status": "accepted",
        "scope": "finite deterministic predictable-atom ledger only",
        "p": p, "atoms_checked": len(records), "records": records,
        "total_compensator_p_variation": str(variation),
        "predictable_p_energy": str(p_energy),
        "predictable_p_energy_n": str(p_energy_n),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.certificate.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
