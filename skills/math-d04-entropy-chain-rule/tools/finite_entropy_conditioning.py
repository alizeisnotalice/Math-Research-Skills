#!/usr/bin/env python3
"""Exact finite-law checks for entropy budgets and protected conditionals.

This checker is deliberately finite.  It checks rational probability tables,
not selected-law limits, mixing estimates, or an asymptotic o(n) assertion.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def as_fraction(value: Any, *, name: str) -> Fraction:
    try:
        result = Fraction(str(value))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be an integer, decimal, or a/b rational") from exc
    return result


def load_log2_bounds():
    """Reuse L03's closed rational logarithm enclosure without PATH changes."""
    source = (
        Path(__file__).resolve().parents[2]
        / "math-l03-rational-and-interval-certificates"
        / "scripts"
        / "rational_log_bounds.py"
    )
    spec = importlib.util.spec_from_file_location("rational_log_bounds", source)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load rational-log interval helper at {source}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.log2_bounds


def parse_coordinates(raw: Any) -> list[str]:
    if not isinstance(raw, list) or not raw or any(not isinstance(x, str) or not x for x in raw):
        raise ValueError("coordinates must be a nonempty list of nonempty strings")
    if len(raw) != len(set(raw)):
        raise ValueError("coordinates must be distinct")
    return raw


def parse_law(raw: Any, dimension: int) -> dict[tuple[str, ...], Fraction]:
    if not isinstance(raw, list) or not raw:
        raise ValueError("atoms must be a nonempty list")
    law: dict[tuple[str, ...], Fraction] = {}
    for index, atom in enumerate(raw):
        if not isinstance(atom, dict) or "values" not in atom or "p" not in atom:
            raise ValueError(f"atoms[{index}] must contain values and p")
        values = atom["values"]
        if not isinstance(values, list) or len(values) != dimension or any(
            not isinstance(x, str) for x in values
        ):
            raise ValueError(f"atoms[{index}].values must be {dimension} strings")
        probability = as_fraction(atom["p"], name=f"atoms[{index}].p")
        if probability < 0:
            raise ValueError(f"atoms[{index}].p must be nonnegative")
        if probability:
            key = tuple(values)
            law[key] = law.get(key, Fraction(0)) + probability
    if sum(law.values(), Fraction(0)) != 1:
        raise ValueError("atom probabilities must sum exactly to 1")
    return law


def indices_for(names: Any, coordinates: list[str], *, name: str) -> tuple[int, ...]:
    if not isinstance(names, list) or not names or any(not isinstance(x, str) for x in names):
        raise ValueError(f"{name} must be a nonempty list of coordinate names")
    if len(names) != len(set(names)) or any(x not in coordinates for x in names):
        raise ValueError(f"{name} must use distinct declared coordinate names")
    return tuple(coordinates.index(x) for x in names)


def marginal(law: dict[tuple[str, ...], Fraction], indices: tuple[int, ...]) -> dict[tuple[str, ...], Fraction]:
    result: dict[tuple[str, ...], Fraction] = {}
    for values, probability in law.items():
        key = tuple(values[i] for i in indices)
        result[key] = result.get(key, Fraction(0)) + probability
    return dict(sorted(result.items()))


def condition_law(
    law: dict[tuple[str, ...], Fraction], coordinate_index: int, accepted: set[str]
) -> tuple[dict[tuple[str, ...], Fraction], Fraction]:
    mass = sum((p for values, p in law.items() if values[coordinate_index] in accepted), Fraction(0))
    if mass <= 0:
        raise ValueError("condition has zero probability")
    return (
        {values: p / mass for values, p in law.items() if values[coordinate_index] in accepted},
        mass,
    )


def records(distribution: dict[tuple[str, ...], Fraction]) -> list[dict[str, Any]]:
    return [{"values": list(values), "p": str(p)} for values, p in distribution.items()]


def factorizes(distribution: dict[tuple[str, ...], Fraction]) -> bool:
    if not distribution:
        return False
    dimension = len(next(iter(distribution)))
    singles = [marginal(distribution, (i,)) for i in range(dimension)]
    support = [sorted(value[0] for value in single) for single in singles]
    # Directly compare on the full product support, so missing positive cells fail.
    def visit(prefix: tuple[str, ...], at: int) -> bool:
        if at == dimension:
            product = Fraction(1)
            for i, value in enumerate(prefix):
                product *= singles[i][(value,)]
            return distribution.get(prefix, Fraction(0)) == product
        return all(visit(prefix + (value,), at + 1) for value in support[at])

    return visit((), 0)


def interval_record(lower: Fraction, upper: Fraction) -> dict[str, str]:
    return {
        "lower": str(lower),
        "upper": str(upper),
        "lower_decimal_approx": format(float(lower), ".17g"),
        "upper_decimal_approx": format(float(upper), ".17g"),
    }


def entropy_interval(probabilities: list[Fraction], log2_bounds, terms: int) -> tuple[Fraction, Fraction]:
    lower = Fraction(0)
    upper = Fraction(0)
    for probability in probabilities:
        if probability:
            log_lower, log_upper = log2_bounds(probability, terms)
            lower -= probability * log_upper
            upper -= probability * log_lower
    return lower, upper


def entropy_budget(
    raw: Any,
    law: dict[tuple[str, ...], Fraction],
    coordinates: list[str],
    log2_bounds,
    terms: int,
) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("entropy_budget must be an object when provided")
    word_indices = indices_for(raw.get("word_coordinates"), coordinates, name="entropy_budget.word_coordinates")
    threshold = as_fraction(
        raw.get("likely_probability_at_least"), name="entropy_budget.likely_probability_at_least"
    )
    if not 0 < threshold < 1:
        raise ValueError("entropy_budget.likely_probability_at_least must lie in (0,1)")
    per_word = as_fraction(
        raw.get("per_likely_word_bad_event_upper"),
        name="entropy_budget.per_likely_word_bad_event_upper",
    )
    if not 0 <= per_word <= 1:
        raise ValueError("entropy_budget.per_likely_word_bad_event_upper must lie in [0,1]")

    word_law = marginal(law, word_indices)
    likely = {word: p for word, p in word_law.items() if p >= threshold}
    atypical_mass = 1 - sum(likely.values(), Fraction(0))
    h_lower, h_upper = entropy_interval(list(word_law.values()), log2_bounds, terms)
    log_lower, log_upper = log2_bounds(threshold, terms)
    rate_lower, rate_upper = -log_upper, -log_lower
    direct_upper = atypical_mass + len(likely) * per_word
    markov_lower = h_lower / rate_upper + len(likely) * per_word
    markov_upper = h_upper / rate_lower + len(likely) * per_word
    return {
        "word_coordinates": [coordinates[i] for i in word_indices],
        "word_law": records(word_law),
        "entropy_bits_rigorous_interval": interval_record(h_lower, h_upper),
        "likely_probability_at_least": str(threshold),
        "minus_log2_threshold_rigorous_interval": interval_record(rate_lower, rate_upper),
        "likely_words": records(likely),
        "atypical_mass_exact": str(atypical_mass),
        "per_likely_word_bad_event_upper": str(per_word),
        "finite_direct_union_bound_upper": str(direct_upper),
        "finite_entropy_markov_union_bound_rigorous_interval": interval_record(
            markov_lower, markov_upper
        ),
        "interpretation": (
            "The direct bound uses the supplied deterministic per-word event bound; the entropy "
            "relaxation uses Markov on -log2 P(W).  Both are finite bounds only."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check exact finite conditioned marginals and a finite word-entropy union budget."
    )
    parser.add_argument("input", help="JSON finite rational probability table")
    parser.add_argument(
        "--interval-terms", type=int, default=80, help="positive L03 atanh-series length (default: 80)"
    )
    args = parser.parse_args()
    try:
        if args.interval_terms < 1:
            raise ValueError("--interval-terms must be positive")
        with open(args.input, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError("top-level JSON value must be an object")
        coordinates = parse_coordinates(data.get("coordinates"))
        law = parse_law(data.get("atoms"), len(coordinates))
        condition = data.get("condition")
        if not isinstance(condition, dict):
            raise ValueError("condition must be an object")
        coordinate = condition.get("coordinate")
        accepted_raw = condition.get("accepted_values")
        if coordinate not in coordinates or not isinstance(accepted_raw, list) or not accepted_raw or any(
            not isinstance(x, str) for x in accepted_raw
        ):
            raise ValueError("condition requires a declared coordinate and nonempty accepted_values strings")
        conditioned, mass = condition_law(law, coordinates.index(coordinate), set(accepted_raw))

        preserve_raw = data.get("preserve_marginals", [])
        product_raw = data.get("product_marginals", [])
        if not isinstance(preserve_raw, list) or not isinstance(product_raw, list):
            raise ValueError("preserve_marginals and product_marginals must be lists")
        preservation = []
        for index, names in enumerate(preserve_raw):
            indices = indices_for(names, coordinates, name=f"preserve_marginals[{index}]")
            before, after = marginal(law, indices), marginal(conditioned, indices)
            preservation.append(
                {
                    "coordinates": [coordinates[i] for i in indices],
                    "preserved_exactly": before == after,
                    "before": records(before),
                    "after": records(after),
                }
            )
        product_checks = []
        for index, names in enumerate(product_raw):
            indices = indices_for(names, coordinates, name=f"product_marginals[{index}]")
            before, after = marginal(law, indices), marginal(conditioned, indices)
            product_checks.append(
                {
                    "coordinates": [coordinates[i] for i in indices],
                    "base_factorizes_exactly": factorizes(before),
                    "conditioned_factorizes_exactly": factorizes(after),
                }
            )

        result: dict[str, Any] = {
            "scope": (
                "finite rational joint law; exact conditioning and marginal/product checks; no selected-law, "
                "mixing, or asymptotic conclusion"
            ),
            "condition": {
                "coordinate": coordinate,
                "accepted_values": accepted_raw,
                "probability_exact": str(mass),
            },
            "law_atoms": records(law),
            "conditioned_law_atoms": records(conditioned),
            "protected_marginals": preservation,
            "product_marginals": product_checks,
        }
        if "entropy_budget" in data:
            result["entropy_budget"] = entropy_budget(
                data["entropy_budget"], law, coordinates, load_log2_bounds(), args.interval_terms
            )
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
