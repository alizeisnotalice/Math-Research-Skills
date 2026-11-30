#!/usr/bin/env python3
"""Certify finite circle-domain coordinate-energy ledger entries from exact rationals."""

from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt
import json
from pathlib import Path


def q(value):
    if type(value) not in (str, int):
        raise ValueError("all numerical input must be an exact integer or rational string")
    return Fraction(value)


def matrix2(value, label):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{label} must be a 2-by-2 list")
    rows = []
    for row in value:
        if not isinstance(row, list) or len(row) != 2:
            raise ValueError(f"{label} must be a 2-by-2 list")
        rows.append([q(x) for x in row])
    return rows


def sqrt_interval(x, places):
    """Return rational [lower, upper] enclosing sqrt(x), by integer arithmetic."""
    if x < 0:
        raise ValueError("square-root argument must be nonnegative")
    scale = 10 ** places
    numerator = x.numerator * scale * scale
    denominator = x.denominator
    floor = isqrt(numerator // denominator)
    lower = Fraction(floor, scale)
    if floor * floor * denominator == numerator:
        return lower, lower
    return lower, Fraction(floor + 1, scale)


def atan_interval(x, terms):
    """Alternating-series enclosure for atan(x), 0 <= x < 1."""
    if not 0 <= x < 1 or terms < 1:
        raise ValueError("atan enclosure requires 0 <= x < 1 and at least one term")
    partial = sum(((-1 if k % 2 else 1) * x ** (2 * k + 1) / (2 * k + 1)
                   for k in range(terms)), Fraction())
    next_term = (-1 if terms % 2 else 1) * x ** (2 * terms + 1) / (2 * terms + 1)
    return min(partial, partial + next_term), max(partial, partial + next_term)


def pi_interval(terms):
    """Machin's formula with exact alternating-series enclosures."""
    a5l, a5u = atan_interval(Fraction(1, 5), terms)
    a239l, a239u = atan_interval(Fraction(1, 239), terms)
    return 16 * a5l - 4 * a239u, 16 * a5u - 4 * a239l


def log_interval(x, terms):
    """Exact atanh-series enclosure for log(x), x > 1."""
    if not x > 1 or terms < 1:
        raise ValueError("log enclosure requires x > 1 and at least one term")
    y = (x - 1) / (x + 1)
    partial = 2 * sum((y ** (2 * k + 1) / (2 * k + 1)
                       for k in range(terms)), Fraction())
    remainder = 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    return partial, partial + remainder


def interval_text(lo, hi):
    return {"lower": str(lo), "upper": str(hi)}


def annulus_entry(item, pi_bounds, terms):
    if not isinstance(item, dict) or set(item) != {"inner", "outer"}:
        raise ValueError("every annulus needs exactly inner and outer")
    inner, outer = q(item["inner"]), q(item["outer"])
    if not 0 < inner < outer:
        raise ValueError("annulus radii must satisfy 0 < inner < outer")
    log_lo, log_hi = log_interval(outer / inner, terms)
    pi_lo, pi_hi = pi_bounds
    # u(z)=log(|z|/inner)/log(outer/inner), so integral |grad u|^2 = 2*pi/log(outer/inner).
    energy_lo = 2 * pi_lo / log_hi
    energy_hi = 2 * pi_hi / log_lo
    return {
        "inner": str(inner), "outer": str(outer),
        "log_outer_over_inner": interval_text(log_lo, log_hi),
        "radial_bridge_energy": interval_text(energy_lo, energy_hi),
    }


def piece_entry(item, tau, places):
    if not isinstance(item, dict) or set(item) != {"area", "jacobians"}:
        raise ValueError("every piece needs exactly area and jacobians")
    area = q(item["area"])
    if area < 0 or not isinstance(item["jacobians"], list):
        raise ValueError("piece area must be nonnegative and jacobians must be a list")
    jacobians = [matrix2(value, "Jacobian") for value in item["jacobians"]]
    # A=sum_i du_i tensor du_i.  Each Jacobian has its gradient in the first row.
    # A is assembled from those gradients; the second row is retained only to make the
    # supplied local-coordinate Jacobian explicit and must be zero for a scalar coordinate.
    gradients = []
    for jac in jacobians:
        if jac[1] != [Fraction(), Fraction()]:
            raise ValueError("each scalar-coordinate Jacobian must have a zero second row")
        gradients.append(jac[0])
    a00 = sum((v[0] * v[0] for v in gradients), Fraction())
    a01 = sum((v[0] * v[1] for v in gradients), Fraction())
    a11 = sum((v[1] * v[1] for v in gradients), Fraction())
    trace = a00 + a11
    det = a00 * a11 - a01 * a01
    wedge_terms = [v[0] * w[1] - v[1] * w[0]
                   for i, v in enumerate(gradients) for w in gradients[i + 1:]]
    wedge = sum((abs(value) for value in wedge_terms), Fraction())
    wedge_squares = sum((value * value for value in wedge_terms), Fraction())
    # Equation (3.12): tr((A+tau I)^-1 A)*sqrt(det(A+tau I)).
    denominator = det + tau * trace + tau * tau
    sqrt_lo, sqrt_hi = sqrt_interval(denominator, places)
    numerator = 2 * det + tau * trace
    density_lo = numerator / sqrt_hi
    density_hi = numerator / sqrt_lo
    return {
        "area": str(area), "coordinate_count": len(gradients),
        "trace_A": str(trace), "det_A": str(det),
        "wedge_sum": str(wedge), "sum_squared_wedges": str(wedge_squares),
        "cauchy_binet_verified": det == wedge_squares,
        "regularized_energy_density": interval_text(density_lo, density_hi),
        "regularized_energy": interval_text(area * density_lo, area * density_hi),
    }


def similarity_entry(item):
    if not isinstance(item, dict) or set(item) != {"matrix", "scale"}:
        raise ValueError("every similarity needs exactly matrix and scale")
    b = matrix2(item["matrix"], "similarity matrix")
    scale = q(item["scale"])
    if scale <= 0:
        raise ValueError("similarity scale must be positive")
    gram = [[sum((b[k][i] * b[k][j] for k in range(2)), Fraction()) for j in range(2)] for i in range(2)]
    determinant = b[0][0] * b[1][1] - b[0][1] * b[1][0]
    ok = gram == [[scale * scale, Fraction()], [Fraction(), scale * scale]] and determinant == scale * scale
    return {"scale": str(scale), "determinant": str(determinant),
            "gram": [[str(x) for x in row] for row in gram],
            "orientation_preserving_similarity": ok}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        allowed = {"annuli", "pieces", "similarities", "tau", "precision", "series_terms"}
        if not isinstance(data, dict) or set(data) - allowed or "tau" not in data:
            raise ValueError("input needs tau and optional annuli, pieces, similarities, precision, series_terms")
        tau = q(data["tau"])
        precision = data.get("precision", 24)
        terms = data.get("series_terms", 48)
        if tau <= 0 or type(precision) is not int or precision < 1 or type(terms) is not int or terms < 1:
            raise ValueError("tau must be positive; precision and series_terms must be positive integers")
        for name in ("annuli", "pieces", "similarities"):
            if name in data and not isinstance(data[name], list):
                raise ValueError(f"{name} must be a list")
        pi_bounds = pi_interval(terms)
        pieces = [piece_entry(item, tau, precision) for item in data.get("pieces", [])]
        total_wedge = sum((q(piece["area"]) * q(piece["wedge_sum"]) for piece in pieces), Fraction())
        total_lo = sum((q(piece["regularized_energy"]["lower"]) for piece in pieces), Fraction())
        total_hi = sum((q(piece["regularized_energy"]["upper"]) for piece in pieces), Fraction())
        result = {
            "tau": str(tau), "pi": interval_text(*pi_bounds),
            "annuli": [annulus_entry(item, pi_bounds, terms) for item in data.get("annuli", [])],
            "pieces": pieces,
            "total_area_weighted_wedge_sum": str(total_wedge),
            "total_regularized_energy": interval_text(total_lo, total_hi),
            "similarities": [similarity_entry(item) for item in data.get("similarities", [])],
            "scope": "finite ledger only; no uniformization, compact-limit, trace, or removability conclusion",
        }
        print(json.dumps(result, indent=2, sort_keys=True))
    except (OSError, ValueError, ZeroDivisionError, KeyError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
