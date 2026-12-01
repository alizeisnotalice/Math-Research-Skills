#!/usr/bin/env python3
"""Certify the finite input and exact constants for the R230 affine-rank bound.

This program verifies a rational atomic probability input, its actual affine
rank, and the R230 repeated-direction parameters.  It does not enumerate a
maximal-function level set.  The all-scale conclusion is supplied by the
proof recorded in the accompanying reference.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from typing import Any


from enclose_ball_far_direction_budget import (
    independent_rows, log_inverse_upper, positive_int, rational, show, sqrt_upper, subtract, vector,
)


def parse(data: dict[str, Any]) -> tuple[int, list[tuple[Q, tuple[Q, ...]]], Q, Q, Q, int]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    n = positive_int(data.get("ambient_dimension"), "ambient_dimension")
    q_cap = rational(data.get("dimension_ratio_cap"), "dimension_ratio_cap")
    if not 0 < q_cap < Q(1, 2):
        raise ValueError("dimension_ratio_cap must be strictly between zero and one half")
    b = rational(data.get("projection_cutoff"), "projection_cutoff")
    rho = rational(data.get("radial_cutoff"), "radial_cutoff")
    if not q_cap < b < Q(1, 2):
        raise ValueError("projection_cutoff must lie strictly between dimension_ratio_cap and one half")
    if not 0 < rho < 1:
        raise ValueError("radial_cutoff must lie strictly between zero and one")
    bits = positive_int(data.get("root_bits", 96), "root_bits")
    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    atoms: list[tuple[Q, tuple[Q, ...]]] = []
    for index, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict) or set(raw) != {"mass", "point"}:
            raise ValueError(f"atoms[{index}] must contain exactly mass and point")
        mass = rational(raw["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        atoms.append((mass, vector(raw["point"], n, f"atoms[{index}].point")))
    if sum((mass for mass, _ in atoms), Q(0)) != 1:
        raise ValueError("atom masses must sum to one exactly")
    return n, atoms, q_cap, b, rho, bits


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    n, atoms, q_cap, b, rho, bits = parse(data)
    origin = atoms[0][1]
    indices, basis = independent_rows([subtract(point, origin) for _, point in atoms[1:]])
    k = len(basis)
    rank_ratio = Q(k, n)
    if k == 0:
        return show({
            "status": "accepted",
            "scope": "Finite rational atomic probability input. A rank-zero support is one point, so the centered-ball weak-type ratio is exactly one.",
            "ambient_dimension": n,
            "atom_count": len(atoms),
            "certified_affine_rank": 0,
            "weak_type_ratio_upper": 1,
        }), 0
    if rank_ratio > q_cap:
        return show({
            "status": "rejected",
            "scope": "The R230 rank gate requires certified_affine_rank / ambient_dimension <= dimension_ratio_cap.",
            "ambient_dimension": n,
            "certified_affine_rank": k,
            "actual_dimension_ratio": rank_ratio,
            "dimension_ratio_cap": q_cap,
        }), 1

    # The source proof gives tau > 1/20 whenever k/n <= 1/2.  Its sharper
    # q=3/10 comparison gives tau > 21/100.  Both replace e^(-1/40) by 39/40.
    if q_cap <= Q(3, 10):
        tau_lower = Q(21, 100)
        tau_source_check = (tau_lower + Q(1, 16)) ** 10 * 65**3 < Q(39, 40) ** 10
        tau_source_check_text = "(21/100+1/16)^10*65^3 < (39/40)^10"
    else:
        tau_lower = Q(1, 20)
        tau_source_check = (tau_lower + Q(1, 16)) ** 2 * 65 < Q(39, 40) ** 2
        tau_source_check_text = "(1/20+1/16)^2*65 < (39/40)^2"
    if not tau_source_check:
        raise ValueError("internal R230 scale-window comparison failed")

    sqrt_b = sqrt_upper(b, bits)
    complement = 1 - rho * rho * (1 - b)
    sqrt_complement = sqrt_upper(complement, bits)
    d_upper = sqrt_b + sqrt_complement
    l_upper = (d_upper * d_upper - 1) / (rho * rho)
    if l_upper >= 1:
        return show({
            "status": "rejected",
            "scope": "The supplied cutoffs do not give the strict repeated-direction contraction required by R230.",
            "repetition_factor_upper": l_upper,
        }), 1

    l_upper = max(Q(0), l_upper)
    log_window_upper = log_inverse_upper(tau_lower, 32)
    if l_upper <= tau_lower:
        multiplicity_cap = 1
        multiplicity_certificate = "The repetition factor is at most the lower scale-window endpoint."
    else:
        # log(L) <= -(1-L) for 0<L<1, so L**J <= tau_lower.
        multiplicity_cap = -(-log_window_upper // (1 - l_upper))
        multiplicity_certificate = "J*(1-L) is at least the certified upper bound for log(1/tau_lower)."
    actual_q = rank_ratio
    chi_square_base = (b / actual_q) ** k * ((1 - b) / (1 - actual_q)) ** (n - k)
    chi_square_upper = sqrt_upper(chi_square_base, max(bits, n))
    bad_volume_upper = min(Q(1), rho**n + chi_square_upper)
    discarded_mass_fraction_upper = Q(40, 41)**n
    ratio_upper = (multiplicity_cap + bad_volume_upper * (1 + n * log_window_upper)) / (
        1 - discarded_mass_fraction_upper
    )
    return show({
        "status": "accepted",
        "scope": (
            "Finite rational atomic probability inputs for the ordinary centered Euclidean-ball maximal operator. "
            "The R230 proof upgrades this gate to every finite positive Borel measure supported on the same affine plane. "
            "It gives a dimension-ratio-dependent upper bound, not a universal weak-(1,1) bound for unrestricted supports."
        ),
        "ambient_dimension": n,
        "atom_count": len(atoms),
        "affine_origin": origin,
        "certified_affine_rank": k,
        "basis_atom_indices_after_origin": indices,
        "basis_displacements": basis,
        "actual_dimension_ratio": actual_q,
        "dimension_ratio_cap": q_cap,
        "projection_cutoff": b,
        "radial_cutoff": rho,
        "scale_window_lower": tau_lower,
        "scale_window_rational_check": tau_source_check_text,
        "sqrt_projection_cutoff_upper": sqrt_b,
        "sqrt_complement_upper": sqrt_complement,
        "repetition_factor_upper": l_upper,
        "radial_multiplicity_upper": multiplicity_cap,
        "multiplicity_certificate": multiplicity_certificate,
        "log_inverse_scale_lower_upper": log_window_upper,
        "bad_direction_chi_square_upper": chi_square_upper,
        "exceptional_ball_volume_upper": bad_volume_upper,
        "discarded_mass_fraction_upper": discarded_mass_fraction_upper,
        "weak_type_ratio_upper": ratio_upper,
        "theorem_consequence": (
            "R230 combines the certified radial multiplicity with the bad-direction contribution and its scale-window "
            "factor to give a finite all-scale weak-type bound. For every fixed dimension_ratio_cap below 1/2, "
            "the resulting constant is uniform in n."
        ),
        "not_certified": "This checker does not calculate a level-set volume, optimize cutoffs, or extend the theorem to an input whose support rank gate fails.",
    }), 0


def load(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as stream:
            value = json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("input JSON must contain one object")
    return value


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    positive, positive_code = certify(load(examples / "atomic-affine-dimension-budget-positive.json"))
    rejected, rejected_code = certify(load(examples / "atomic-affine-dimension-budget-rank-rejected.json"))
    zero, zero_code = certify(load(examples / "atomic-affine-dimension-budget-rank-zero.json"))
    return {
        "status": "exact-rational-self-test",
        "positive_exit": positive_code,
        "rejected_exit": rejected_code,
        "rank_zero_exit": zero_code,
        "positive_rank": positive["certified_affine_rank"],
        "positive_multiplicity": positive["radial_multiplicity_upper"],
        "rank_zero_ratio_upper": zero["weak_type_ratio_upper"],
        "all_checks_passed": positive_code == 0 and rejected_code == 1 and zero_code == 0 and zero["weak_type_ratio_upper"] == 1,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="rational atomic affine-dimension JSON input")
    group.add_argument("--self-test", action="store_true", help="run accepted, rank-rejected, and rank-zero fixtures")
    args = parser.parse_args()
    try:
        if args.self_test:
            print(json.dumps(self_test(), indent=2, sort_keys=True))
            return
        result, code = certify(load(args.input))
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(code)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
