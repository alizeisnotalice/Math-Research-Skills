#!/usr/bin/env python3
"""Check a finite-support Galton--Watson model gate for Lotka--Nagaev scaling.

The checker verifies only source assumptions and the conditional one-generation
normalization. It never estimates a moderate-deviation tail at finite n.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


def fraction(value: object) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("Boolean is not a rational probability")
    return Fraction(str(value))


def display(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse(payload: object) -> tuple[dict[int, Fraction], int]:
    if not isinstance(payload, dict):
        raise ValueError("input must be a JSON object")
    raw = payload.get("offspring_pmf")
    if not isinstance(raw, dict) or not raw:
        raise ValueError("offspring_pmf must be a nonempty object")
    pmf: dict[int, Fraction] = {}
    for support, probability in raw.items():
        try:
            outcome = int(support)
        except (TypeError, ValueError) as exc:
            raise ValueError("offspring support labels must be integers") from exc
        if str(outcome) != str(support) or outcome < 0:
            raise ValueError("offspring support labels must be nonnegative integers")
        mass = fraction(probability)
        if mass < 0:
            raise ValueError("offspring probabilities must be nonnegative")
        pmf[outcome] = pmf.get(outcome, Fraction()) + mass
    if sum(pmf.values()) != 1:
        raise ValueError("offspring probabilities must sum exactly to one")
    population = payload.get("population", 2)
    if isinstance(population, bool) or not isinstance(population, int) or population < 1:
        raise ValueError("population must be a positive integer")
    return pmf, population


def convolution(pmf: dict[int, Fraction], count: int) -> dict[int, Fraction]:
    law = {0: Fraction(1)}
    for _ in range(count):
        next_law: dict[int, Fraction] = {}
        for total, left in law.items():
            for offspring, right in pmf.items():
                next_law[total + offspring] = next_law.get(total + offspring, Fraction()) + left * right
        law = next_law
    return law


def certify(payload: object) -> dict[str, object]:
    pmf, population = parse(payload)
    if pmf.get(0, Fraction()) != 0:
        raise ValueError("p0 must be zero so the Lotka--Nagaev ratio is defined at every generation")
    mean = sum(Fraction(k) * mass for k, mass in pmf.items())
    if mean <= 1:
        raise ValueError("offspring mean must be strictly greater than one")
    variance = sum((Fraction(k) - mean) ** 2 * mass for k, mass in pmf.items())
    if variance <= 0:
        raise ValueError("offspring variance must be strictly positive")
    bound = max(abs(Fraction(k) - mean) for k in pmf)
    law = convolution(pmf, population)
    aggregate_mean = sum(Fraction(total) * mass for total, mass in law.items())
    aggregate_variance = sum((Fraction(total) - aggregate_mean) ** 2 * mass for total, mass in law.items())
    if aggregate_mean != population * mean or aggregate_variance != population * variance:
        raise AssertionError("independent finite convolution disagrees with the conditional identities")
    return {
        "accepted": True,
        "source": "Doukhan--Fan--Gao, Theorem 2.1, local arXiv v3 physical pp. 2--4",
        "offspring_mean_m": display(mean),
        "offspring_variance_v_squared": display(variance),
        "bounded_centered_support_B": display(bound),
        "condition_2_2": {
            "certified_for_finite_support": True,
            "c": display(bound),
            "reason": "|X-m|^ell <= B^(ell-2) Var(X); the factorial factor in (2.2) is at least one for ell >= 2",
        },
        "conditional_population": population,
        "conditional_next_generation_law": {str(k): display(v) for k, v in sorted(law.items())},
        "conditional_mean": display(aggregate_mean),
        "conditional_variance": display(aggregate_variance),
        "H_increment_conditional_mean": "0",
        "H_increment_conditional_variance": "1",
        "R_increment_conditional_mean": "0",
        "R_increment_conditional_variance": "1",
        "not_certified": "No finite-n Cramer tail ratio, O-constant, confidence interval, MDP, or unbounded-support moment condition is computed.",
    }


def self_test() -> None:
    answer = certify({"offspring_pmf": {"1": "1/2", "3": "1/2"}, "population": 2})
    if answer["offspring_mean_m"] != "2" or answer["offspring_variance_v_squared"] != "1":
        raise AssertionError(answer)
    if answer["conditional_next_generation_law"] != {"2": "1/4", "4": "1/2", "6": "1/4"}:
        raise AssertionError(answer)
    for bad in (
        {"offspring_pmf": {"0": "1/2", "4": "1/2"}},
        {"offspring_pmf": {"2": "1"}},
    ):
        try:
            certify(bad)
        except ValueError:
            continue
        raise AssertionError("expected model gate rejection")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        if args.input is None:
            if args.self_test:
                print(json.dumps({"self_test": "passed"}, sort_keys=True))
                return
            parser.error("input JSON is required unless --self-test is used")
        answer = certify(json.loads(args.input.read_text()))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"accepted": False, "reason": str(error)}, ensure_ascii=False))
        raise SystemExit(2)
    print(json.dumps(answer, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
