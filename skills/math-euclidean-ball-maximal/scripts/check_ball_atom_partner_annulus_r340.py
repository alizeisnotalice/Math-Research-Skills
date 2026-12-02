#!/usr/bin/env python3
"""Certify an R340 atom-partner-annulus upper-bound comparison exactly.

The geometric proof hypotheses are explicit attestations in the JSON input.
This program performs no search for critical balls, diameter witnesses, or
annular mass. It only checks the rational consequence of those hypotheses.
"""
import argparse
import json
import sys
from fractions import Fraction as Q


def rat(value, label):
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label} is not a rational literal: {value!r}") from exc


def gate(data, name):
    gates = data.get("proof_gates")
    if not isinstance(gates, dict) or gates.get(name) is not True:
        raise ValueError(f"proof_gates.{name} must be true")


def read_certificate(path):
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or data.get("mode") != "atom-partner-annulus-r340":
        raise ValueError("mode must be atom-partner-annulus-r340")

    n = data.get("dimension")
    if type(n) is not int or n < 1:
        raise ValueError("dimension must be a positive integer")
    m = rat(data.get("atom_mass"), "atom_mass")
    theta = rat(data.get("theta"), "theta")
    s = rat(data.get("theta_root_lower"), "theta_root_lower")
    p = rat(data.get("annulus_partner_mass_upper"), "annulus_partner_mass_upper")
    upper = rat(data.get("lambda_volume_upper"), "lambda_volume_upper")
    if m <= 0:
        raise ValueError("atom_mass must be positive")
    if not 0 < theta < 1:
        raise ValueError("theta must lie strictly between 0 and 1")
    if not 0 < s < 1:
        raise ValueError("theta_root_lower must lie strictly between 0 and 1")
    if p < 0:
        raise ValueError("annulus_partner_mass_upper must be nonnegative")
    if upper < 0:
        raise ValueError("lambda_volume_upper must be nonnegative")
    if s**n > theta:
        raise ValueError("theta_root_lower^dimension must not exceed theta")

    # Non-algebraic R340 hypotheses: critical-ball mass equality, exclusion of
    # the lambda/2 diameter route, and P(A_y) <= annulus_partner_mass_upper.
    gate(data, "critical_ball_mass_identity")
    gate(data, "no_half_diameter_witness")
    gate(data, "annulus_mass_upper")

    factor_base = 1 - s*s/16
    factor_power = factor_base**n
    theta_upper = theta * upper
    mass_branch = theta_upper >= m
    lens_branch = theta_upper*theta_upper >= 4*p*p*factor_power
    if not (mass_branch or lens_branch):
        raise ValueError(
            "lambda_volume_upper is too small: it dominates neither the mass branch "
            "nor the annular-lens branch"
        )

    return {
        "status": "accepted",
        "theorem": "R340 atom-partner-annulus upper bound",
        "dimension": n,
        "atom_mass": str(m),
        "theta": str(theta),
        "theta_root_lower": str(s),
        "annulus_partner_mass_upper": str(p),
        "lambda_volume_upper": str(upper),
        "theta_times_lambda_volume_upper": str(theta_upper),
        "proof_gates_attested": {
            "critical_ball_mass_identity": True,
            "no_half_diameter_witness": True,
            "annulus_mass_upper": True,
        },
        "lens_factor_base_one_minus_s_squared_over_16": str(factor_base),
        "lens_factor_power": str(factor_power),
        "mass_branch_certified": mass_branch,
        "annular_lens_branch_certified": lens_branch,
        "bound_contract": (
            "Under the three attested R340 hypotheses, lambda times the outer volume of F_theta is at most "
            "theta^(-1) min(atom_mass, 2*annulus_partner_mass_upper*"
            "sqrt((1-theta^(2/dimension)/16)^dimension)). The rational root lower "
            "bound gives a conservative exact comparison."
        ),
        "scope": (
            "This checker does not prove a critical-ball selection, absence of a "
            "lambda/2 diameter witness, or the partner-annulus mass estimate."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", help="JSON R340 atom-partner-annulus certificate")
    args = parser.parse_args()
    try:
        result = read_certificate(args.certificate)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())
