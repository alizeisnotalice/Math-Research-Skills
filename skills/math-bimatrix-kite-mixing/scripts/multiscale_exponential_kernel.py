#!/usr/bin/env python3
"""Exact finite accounting for Lemma 3.3's geometric exponential kernels."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def rational(value: object) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("booleans are not rational inputs")
    return Fraction(str(value))


def show(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main(path: Path) -> int:
    try:
        data = json.loads(path.read_text())
        rho = int(data["rho"])
        weights = [rational(x) for x in data["weights"]]
        gamma = rational(data.get("gamma0", 0))
        k = len(weights)
        if k < 2 or rho < 4:
            raise ValueError("require at least two scales and integer rho >= 4")
        if any(w < 0 for w in weights):
            raise ValueError("weights must be nonnegative")
        if sum(weights) != k:
            raise ValueError("weights must have arithmetic mean exactly one")

        prefixes: list[Fraction] = []
        running = Fraction(0)
        for w in weights:
            prefixes.append(running / k)
            running += w
        alpha = [w * (1 - Fraction(i, k)) - prefixes[i] for i, w in enumerate(weights)]
        beta = [1 - prefixes[i] - Fraction(i, k) * w for i, w in enumerate(weights)]
        pair_bound = Fraction(1, k)
        for i, w in enumerate(weights):
            for j in range(k):
                if i != j:
                    pair_bound += w * Fraction(2, rho ** abs(i - j) - 1) / (k * k)
        max_weight = max(weights)
        envelope_bound = Fraction(1, k) + Fraction(16, 3 * (rho - 1) * k) * max_weight
        lemma_bound = 1 + Fraction(2, k) * max_weight
        coefficient_checks = [beta[i] - alpha[i] == 1 - weights[i] for i in range(k)]
        if not all(coefficient_checks) or pair_bound > envelope_bound or envelope_bound >= lemma_bound:
            raise AssertionError("internal exact bound check failed")
        out = {
            "status": "ok",
            "scope": "finite rational weight accounting only; not a Volterra-system or Nash-equilibrium certificate",
            "K": k,
            "rho": rho,
            "gamma0": show(gamma),
            "weights": [show(w) for w in weights],
            "prefixes": [show(x) for x in prefixes],
            "alpha_w": [show(x) for x in alpha],
            "beta_w": [show(x) for x in beta],
            "coefficient_identity": "beta_w[k]-alpha_w[k] = 1-weights[k]",
            "coefficient_checks": coefficient_checks,
            "tail_integral_bound": show(max_weight * rho ** (k - 1)),
            "residual_pairwise_L1_upper_bound": show(pair_bound),
            "residual_geometric_envelope_bound": show(envelope_bound),
            "lemma_coarse_L1_bound": show(lemma_bound),
            "formal_identities": [
                "m-(m*k0) = K^-1 sum alpha_w[k] k_k + E_w",
                "(1+gamma0)k0-(m*k0) = K^-1 sum (beta_w[k]+gamma0) k_k + E_w",
            ],
        }
        print(json.dumps(out, ensure_ascii=False, sort_keys=True))
        return 0
    except (KeyError, TypeError, ValueError, AssertionError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: multiscale_exponential_kernel.py INPUT.json", file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(main(Path(sys.argv[1])))
