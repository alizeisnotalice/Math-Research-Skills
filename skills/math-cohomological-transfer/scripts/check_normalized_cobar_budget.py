#!/usr/bin/env python3
"""Certify the finite weight inequalities in a normalized cobar comparison."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def integer(document, key, lower=None):
    value = document.get(key)
    if type(value) is not int:
        raise ValueError(f"{key} must be an integer")
    if lower is not None and value < lower:
        raise ValueError(f"{key} must be at least {lower}")
    return value


def screen(document):
    if not isinstance(document, dict):
        raise ValueError("certificate must be a JSON object")
    allowed = {
        "cochain_degree",
        "total_weight",
        "factor_min_weight",
        "comparison",
        "sparsity",
    }
    if set(document) - allowed:
        raise ValueError("certificate contains an unsupported field")

    degree = integer(document, "cochain_degree", 0)
    weight = integer(document, "total_weight", 0)
    factor_minimum = integer(document, "factor_min_weight", 1)
    result = {
        "status": "accepted",
        "normalized_positivity_allows_nonzero": weight >= degree * factor_minimum,
        "cochain_degree": degree,
        "total_weight": weight,
        "minimum_weight_from_reduced_factors": degree * factor_minimum,
    }
    sparsity = document.get("sparsity")
    if sparsity is not None:
        expected = {"internal_degree_modulus", "differential_length"}
        if not isinstance(sparsity, dict) or set(sparsity) != expected:
            raise ValueError("sparsity needs internal_degree_modulus and differential_length")
        modulus = integer(sparsity, "internal_degree_modulus", 1)
        length = integer(sparsity, "differential_length", 2)
        if (length - 1) % modulus:
            raise ValueError("differential_length - 1 must be divisible by internal_degree_modulus")
        result.update(
            {
                "allowed_positive_differential_length": length,
                "differential_quotient": (length - 1) // modulus,
            }
        )
    comparison = document.get("comparison")
    if comparison is None:
        return result
    expected = {"u_m", "u_m_plus_one", "retained_coproducts_additive"}
    if not isinstance(comparison, dict) or set(comparison) != expected:
        raise ValueError("comparison needs u_m, u_m_plus_one, and retained_coproducts_additive")
    if degree < 1:
        raise ValueError("a three-degree comparison requires cochain_degree >= 1")
    u_m = integer(comparison, "u_m", 1)
    u_next = integer(comparison, "u_m_plus_one", 1)
    if u_m >= u_next:
        raise ValueError("u_m must be strictly below u_m_plus_one")
    if type(comparison["retained_coproducts_additive"]) is not bool:
        raise ValueError("retained_coproducts_additive must be Boolean")
    if weight >= u_next:
        raise ValueError("total_weight must be strictly below u_m_plus_one")
    remaining = weight - u_m
    if remaining >= degree - 1:
        raise ValueError("after a positive coefficient, remaining weight must be below cochain_degree - 1")
    result.update({
        "three_degrees_checked": [degree - 1, degree, degree + 1],
        "positive_coefficient_excluded": True,
        "bar_coordinate_at_least_m_plus_one_excluded": True,
        "remaining_weight_after_smallest_positive_coefficient": remaining,
        "additive_specialization_identified": comparison["retained_coproducts_additive"],
    })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(screen(json.loads(args.certificate.read_text())), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
