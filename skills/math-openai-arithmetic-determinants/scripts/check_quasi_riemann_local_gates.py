#!/usr/bin/env python3
"""Check finite local implications used by the Quasi-Riemann manuscripts.

This program deliberately checks only supplied finite data and elementary
inequalities. It does not estimate character sums, establish a uniform bound
on a complex domain, continue an L-function, or prove a zero-free region.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def fraction(value: Any, name: str) -> Fraction:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an integer or a rational string, not a boolean")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"{name} is not a rational string: {value!r}") from exc
    raise ValueError(f"{name} must be an integer or a rational string")


def positive(value: Any, name: str) -> Fraction:
    result = fraction(value, name)
    if result <= 0:
        raise ValueError(f"{name} must be positive")
    return result


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def finite_euler_factor(data: dict[str, Any]) -> dict[str, Any]:
    sigma = positive(data.get("sigma_lower"), "sigma_lower")
    if data.get("finite_order_unit_modulus") is not True:
        raise ValueError("finite_order_unit_modulus must be true; the checker cannot infer |nu(p)|=1")
    norms = data.get("norms")
    if not isinstance(norms, list) or not norms:
        raise ValueError("norms must be a nonempty finite list")
    checked_norms: list[int] = []
    for index, norm in enumerate(norms):
        if isinstance(norm, bool) or not isinstance(norm, int) or norm < 2:
            raise ValueError(f"norms[{index}] must be an integer at least 2")
        checked_norms.append(norm)
    return {
        "kind": "finite_euler_factor",
        "accepted_norms": checked_norms,
        "half_plane": f"Re(s) > {show(sigma)}",
        "certificate": (
            "For every supplied norm q and every unit-modulus finite-order value nu, "
            "|nu q^(-s)| = q^(-Re(s)) < q^(-sigma_lower) < 1; hence "
            "1 - nu q^(-s) is nonzero by the reverse triangle inequality."
        ),
        "scope": "This certifies only the specified finite Euler factors; it says nothing about L(s, nu).",
        "no_global_zero_free_conclusion": True,
    }


def normalization_near_one(data: dict[str, Any]) -> dict[str, Any]:
    error = fraction(data.get("certified_uniform_error_upper"), "certified_uniform_error_upper")
    if error < 0 or error > Fraction(1, 2):
        raise ValueError("certified_uniform_error_upper must lie in [0, 1/2]")
    domain = data.get("domain")
    if not isinstance(domain, str) or not domain.strip():
        raise ValueError("domain must be a nonempty description of the domain of the supplied bound")
    return {
        "kind": "normalization_near_one",
        "domain": domain,
        "assumed_uniform_error_upper": show(error),
        "certificate": f"If sup_domain |H(s)-1| <= {show(error)}, then |H(s)| >= {show(1-error)} on that domain.",
        "scope": "The uniform error estimate is an external premise. This checker verifies only its nonvanishing consequence.",
        "no_global_zero_free_conclusion": True,
    }


def recursive_scale_gate(data: dict[str, Any]) -> dict[str, Any]:
    d_value = data.get("D")
    c0_value = data.get("C0")
    if isinstance(d_value, bool) or not isinstance(d_value, int) or d_value < 2:
        raise ValueError("D must be an integer at least 2")
    if isinstance(c0_value, bool) or not isinstance(c0_value, int) or c0_value < 1:
        raise ValueError("C0 must be a positive integer for this exact finite checker")
    values = {name: positive(data.get(name), name) for name in ("H", "L", "F", "Sigma", "H_prime", "X_prime", "F_prime")}
    upper = Fraction(d_value**c0_value)
    for name in ("H", "L", "F", "Sigma"):
        if values[name] > upper:
            raise ValueError(f"{name} exceeds D^C0")
    sigma_prime = values["X_prime"] * values["F_prime"]
    if max(values["H"], values["L"] * values["F"]) > values["Sigma"]:
        raise ValueError("max(H, L*F) must be at most Sigma")
    if values["H_prime"] > values["H"] * values["L"] * values["Sigma"] * values["F"]:
        raise ValueError("H_prime exceeds H*L*Sigma*F")
    if values["H_prime"] * sigma_prime > values["H"] * values["Sigma"]:
        raise ValueError("H_prime*Sigma_prime must be at most H*Sigma")
    if sigma_prime > values["L"]:
        raise ValueError("Sigma_prime must be at most L")
    output = {
        "kind": "recursive_scale_gate",
        "D": d_value,
        "C0": c0_value,
        "source_tuple": {name: show(values[name]) for name in ("H", "L", "F", "Sigma")},
        "transferred_tuple": {"H_prime": show(values["H_prime"]), "X_prime": show(values["X_prime"]), "F_prime": show(values["F_prime"]), "Sigma_prime": show(sigma_prime)},
        "verified_inequalities": [
            "max(H, L*F) <= Sigma",
            "H_prime <= H*L*Sigma*F",
            "H_prime*Sigma_prime <= H*Sigma",
            "Sigma_prime <= L",
        ],
        "scope": "This is one supplied finite transfer edge. It does not prove that all admissible edges exist or that the recursive induction closes.",
        "no_global_zero_free_conclusion": True,
    }
    if "induction_cap" in data:
        cap = positive(data["induction_cap"], "induction_cap")
        if values["H_prime"] > cap:
            raise ValueError("H_prime exceeds the supplied induction_cap")
        output["verified_induction_cap"] = show(cap)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON finite-gate certificate")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("the JSON root must be an object")
        kind = data.get("kind")
        handlers = {
            "finite_euler_factor": finite_euler_factor,
            "normalization_near_one": normalization_near_one,
            "recursive_scale_gate": recursive_scale_gate,
        }
        if kind not in handlers:
            raise ValueError(f"kind must be one of {', '.join(sorted(handlers))}")
        print(json.dumps(handlers[kind](data), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
