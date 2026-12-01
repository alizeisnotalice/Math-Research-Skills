#!/usr/bin/env python3
"""Exact finite-atomic R228 far-direction entropy budget for centered balls.

The input is a probability measure with rational atoms.  Exact row reduction
finds its affine support rank, which contains every possible far-partner
direction at every source.  In the low-rank regime k <= q0*n, q0 < 1/4, the
program returns a rational upper bound for the R228 all-scale weak-type ratio.
It does not search for critical balls or prove that a supplied list is the
complete set of far rows; its use of *all* atom differences avoids that issue
for finite atomic inputs.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from pathlib import Path
from typing import Any


def show(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: show(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [show(item) for item in value]
    return value


def rational(value: Any, name: str) -> Q:
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError(f"{name} must be an exact rational string or JSON integer")
    try:
        return Q(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not an exact rational") from exc


def positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def vector(value: Any, dimension: int, name: str) -> tuple[Q, ...]:
    if not isinstance(value, list) or len(value) != dimension:
        raise ValueError(f"{name} must have exactly {dimension} rational coordinates")
    return tuple(rational(entry, f"{name}[{index}]") for index, entry in enumerate(value))


def subtract(left: tuple[Q, ...], right: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(a - b for a, b in zip(left, right, strict=True))


def rref(rows: list[list[Q]]) -> tuple[list[list[Q]], list[int]]:
    work = [row[:] for row in rows]
    if not work:
        return work, []
    pivots: list[int] = []
    pivot_row = 0
    for column in range(len(work[0])):
        candidate = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if candidate is None:
            continue
        work[pivot_row], work[candidate] = work[candidate], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(len(work)):
            if row == pivot_row:
                continue
            multiplier = work[row][column]
            if multiplier:
                work[row] = [entry - multiplier * pivot for entry, pivot in zip(work[row], work[pivot_row], strict=True)]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(work):
            break
    return work, pivots


def rank(rows: list[tuple[Q, ...]]) -> int:
    return len(rref([list(row) for row in rows])[1])


def independent_rows(rows: list[tuple[Q, ...]]) -> tuple[list[int], list[tuple[Q, ...]]]:
    indices: list[int] = []
    basis: list[tuple[Q, ...]] = []
    for index, row in enumerate(rows, start=1):
        if rank(basis + [row]) > len(basis):
            indices.append(index)
            basis.append(row)
    return indices, basis


def sqrt_upper(value: Q, bits: int) -> Q:
    """A dyadic rational >= sqrt(value), checked with integer arithmetic."""
    if value < 0:
        raise ValueError("internal negative square-root input")
    scale = 1 << bits
    numerator = value.numerator * scale * scale
    floor = isqrt(numerator // value.denominator)
    return Q(floor + (floor * floor * value.denominator < numerator), scale)


def half_power_upper(base: Q, exponent: int, bits: int) -> Q:
    """A rational upper bound for base**(exponent/2), base >= 0."""
    whole, odd = divmod(exponent, 2)
    answer = base**whole
    return answer * (sqrt_upper(base, bits) if odd else 1)


def log_inverse_upper(probability: Q, terms: int) -> Q:
    """Certified finite atanh-series upper bound for log(1/probability)."""
    if not 0 < probability <= 1:
        raise ValueError("internal entropy probability outside (0,1]")
    t = (1 - probability) / (1 + probability)
    partial = sum((t ** (2 * index + 1) / (2 * index + 1) for index in range(terms)), Q(0))
    # Every omitted denominator is at least 2*terms+1; this is a geometric tail.
    tail = t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return 2 * (partial + tail)


def beta_polynomial_integral(a: int, b: int, limit: Q) -> Q:
    """Integral_0^limit s^(a-1)(1-s)^(b-1) ds for positive integer a,b."""
    return sum(((-1) ** index * Q(comb(b - 1, index), a + index) * limit ** (a + index)
                for index in range(b)), Q(0))


def exact_integer_beta_star_volume(n: int, k: int) -> Q:
    """Exact check of E min(1,2 sqrt(S))^n when both Beta parameters are integral."""
    if n % 2 or k % 2 or not 0 < k < n:
        raise ValueError("integer Beta check needs even n and even 0<k<n")
    a, b = k // 2, (n - k) // 2
    normalization = Q(factorial(a - 1) * factorial(b - 1), factorial(a + b - 1))
    cutoff = Q(1, 4)
    return 1 - beta_polynomial_integral(a, b, cutoff) / normalization + (
        2 ** n * beta_polynomial_integral(a + n // 2, b, cutoff) / normalization
    )


def parse(data: dict[str, Any]) -> tuple[int, list[tuple[Q, tuple[Q, ...]]], Q, int, int]:
    if not isinstance(data, dict):
        raise ValueError("input must be one JSON object")
    n = positive_int(data.get("ambient_dimension"), "ambient_dimension")
    q0 = rational(data.get("q_ceiling"), "q_ceiling")
    if not 0 < q0 < Q(1, 4):
        raise ValueError("q_ceiling must satisfy 0 < q_ceiling < 1/4")
    terms = positive_int(data.get("entropy_series_terms", 24), "entropy_series_terms")
    bits = positive_int(data.get("root_bits", 80), "root_bits")
    raw_atoms = data.get("atoms")
    if not isinstance(raw_atoms, list) or not raw_atoms:
        raise ValueError("atoms must be a nonempty list")
    merged_masses: dict[tuple[Q, ...], Q] = {}
    for index, raw in enumerate(raw_atoms):
        if not isinstance(raw, dict) or set(raw) != {"mass", "point"}:
            raise ValueError(f"atoms[{index}] must have exactly mass and point")
        mass = rational(raw["mass"], f"atoms[{index}].mass")
        if mass <= 0:
            raise ValueError(f"atoms[{index}].mass must be positive")
        point = vector(raw["point"], n, f"atoms[{index}].point")
        merged_masses[point] = merged_masses.get(point, Q(0)) + mass
    atoms = [(mass, point) for point, mass in merged_masses.items()]
    if sum((mass for mass, _ in atoms), Q(0)) != 1:
        raise ValueError("atom masses must sum to one exactly")
    return n, atoms, q0, terms, bits


def certify(data: dict[str, Any]) -> tuple[dict[str, Any], int]:
    n, atoms, q0, terms, bits = parse(data)
    origin = atoms[0][1]
    differences = [subtract(point, origin) for _, point in atoms[1:]]
    basis_indices, basis = independent_rows(differences)
    k = len(basis)
    # Translation by a source point is an invertible change of affine anchor:
    # {z-y} spans the common affine direction space for every source y.
    per_source_rank = [k] * len(atoms)
    entropy_upper = sum((mass * log_inverse_upper(mass, terms) for mass, _ in atoms), Q(0))
    common = {
        "status": "accepted",
        "scope": (
            "Finite rational atomic probability inputs for the ordinary centered Euclidean-ball "
            "maximal weak-type ratio at all radii. The exact rank uses every atom-to-atom displacement, "
            "so it contains every possible far-partner direction from R228. It does not certify a critical-ball "
            "selection, any non-atomic input, or a bound when directions fill high dimension."
        ),
        "ambient_dimension": n,
        "atom_count": len(atoms),
        "affine_origin": origin,
        "certified_affine_rank": k,
        "basis_atom_indices_after_origin": basis_indices,
        "basis_displacements": basis,
        "per_source_all_partner_direction_span_rank": per_source_rank,
        "per_source_rank_witness": "All partner-difference spans equal the affine direction space certified by the displayed common-anchor RREF; no per-source floating or repeated rank computation is used.",
        "q_ceiling": q0,
        "entropy_upper": entropy_upper,
        "entropy_upper_method": (
            "For p_i, log(1/p_i)=2 sum_{j>=0} t_i^(2j+1)/(2j+1), "
            "t_i=(1-p_i)/(1+p_i); a rational geometric tail bounds the omitted terms."
        ),
        "entropy_series_terms": terms,
        "root_bits": bits,
        "r228_base_theorem": "T <= 1 + sum_y p_y A_y log(1/p_y), with the star-volume A_y counted once per direction union.",
    }
    if k == 0:
        common.update({
            "far_direction_volume_upper": Q(0),
            "weak_type_ratio_upper": Q(1),
            "proof_case": "rank zero: every atom is at the same point, hence there is no nonzero far partner direction and R228 gives T <= 1 exactly.",
        })
        return show(common), 0
    if Q(k, n) > q0:
        common.update({
            "status": "rejected",
            "reason": f"certified rank k={k} exceeds q_ceiling*n={q0 * n}; the R228 low-rank corollary is not available",
        })
        return show(common), 1
    b = (q0 + Q(1, 4)) / 2
    q = Q(k, n)
    small = 2**n * half_power_upper(b, n, bits)
    tail_square = (b / q) ** k * ((1 - b) / (1 - q)) ** (n - k)
    tail = sqrt_upper(tail_square, bits)
    direction_upper = min(Q(1), small + tail)
    ratio_upper = 1 + direction_upper * entropy_upper
    common.update({
        "projection_threshold_b": b,
        "small_projection_upper": small,
        "chernoff_tail_square_upper": tail_square,
        "chernoff_tail_upper": tail,
        "far_direction_volume_upper": direction_upper,
        "weak_type_ratio_upper": ratio_upper,
        "proof_case": (
            "k>0 and k/n <= q0 < 1/4. With S the squared projection onto the exact affine direction "
            "space, A_y <= E min(1,2 sqrt(S))^n <= (2 sqrt(b))^n + P(S>b). "
            "The displayed tail is the square of the exact optimized chi-square Chernoff bound, then rounded upward."
        ),
        "direction_boundary": (
            "This certificate uses the one common affine direction space forced by the input. R228 also permits "
            "a different direction space at each source, or a union of M spaces at cost M, but neither extension "
            "is inferred here. No common q beyond the verified rank/n <= q_ceiling condition is claimed."
        ),
    })
    return show(common), 0


def read_case(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("input JSON must be one object")
    return data


def self_test() -> dict[str, Any]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    zero, zero_code = certify(read_case(examples / "far-direction-budget-rank-zero.json"))
    low, low_code = certify(read_case(examples / "far-direction-budget-rank-two.json"))
    rejected, rejected_code = certify(read_case(examples / "far-direction-budget-rank-rejected.json"))
    exact_beta_star = exact_integer_beta_star_volume(16, 2)
    enclosed_beta_star = Q(low["far_direction_volume_upper"])
    return {
        "status": "exact-rational-self-test",
        "rank_zero_exit": zero_code,
        "rank_two_exit": low_code,
        "rejected_exit": rejected_code,
        "rank_zero_ratio": zero["weak_type_ratio_upper"],
        "rank_two": low["certified_affine_rank"],
        "rank_two_direction_bound_below_one": Q(low["far_direction_volume_upper"]) < 1,
        "rank_two_exact_beta_star_volume": str(exact_beta_star),
        "rank_two_beta_star_is_enclosed": exact_beta_star <= enclosed_beta_star,
        "all_checks_passed": zero_code == 0 and low_code == 0 and rejected_code == 1
        and zero["weak_type_ratio_upper"] == "1" and low["certified_affine_rank"] == 2
        and Q(low["far_direction_volume_upper"]) < 1 and exact_beta_star <= enclosed_beta_star,
        "interpretation": "The fixtures check exact rank, entropy series enclosure, dyadic square-root rounding, the q0 gate, and one independent integer-Beta star-volume comparison; they do not settle the unrestricted Euclidean-ball weak-type problem.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path, help="finite rational atomic probability JSON")
    group.add_argument("--self-test", action="store_true", help="run accepted and rejected fixtures")
    args = parser.parse_args()
    try:
        if args.input:
            result, code = certify(read_case(args.input))
        else:
            result = self_test()
            code = 0 if result["all_checks_passed"] else 1
        print(json.dumps(result, indent=2, sort_keys=True))
        if code:
            raise SystemExit(code)
    except ValueError as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
