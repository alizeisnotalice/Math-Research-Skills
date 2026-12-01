#!/usr/bin/env python3
"""Exact ideal Grover success probabilities for a matched two-dimensional start."""

from fractions import Fraction
import json
from pathlib import Path
import sys


def read_json(path):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key}")
            result[key] = value
        return result

    return json.loads(Path(path).read_text(), object_pairs_hook=unique_object)


def fraction(value, field):
    if type(value) not in (int, str):
        raise ValueError(f"{field} must be an integer or an exact rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{field} is not an exact rational") from error


def chebyshev_t(index, value):
    """Return T_index(value) with exact rational arithmetic."""
    if index == 0:
        return Fraction(1)
    previous, current = Fraction(1), value
    for _ in range(1, index):
        previous, current = current, 2 * value * current - previous
    return current


def success_probability(good_probability, iterations):
    """sin^2((2j+1) theta), given sin^2(theta) exactly."""
    cosine_double_theta = 1 - 2 * good_probability
    cosine_of_final_double_angle = chebyshev_t(2 * iterations + 1, cosine_double_theta)
    return (1 - cosine_of_final_double_angle) / 2


def matrix_success_probability(good_probability, iterations):
    """Independent rational two-coordinate Grover update for self-checks."""
    good_scale = Fraction(1)
    bad_scale = Fraction(1)
    cosine_double_theta = 1 - 2 * good_probability
    for _ in range(iterations):
        good_scale, bad_scale = (
            cosine_double_theta * good_scale + 2 * (1 - good_probability) * bad_scale,
            -2 * good_probability * good_scale + cosine_double_theta * bad_scale,
        )
    return good_probability * good_scale * good_scale


def describe(good_probability, iterations):
    success = success_probability(good_probability, iterations)
    result = {
        "model": "ideal-matched-two-dimensional-grover",
        "good_probability": str(good_probability),
        "iterations": iterations,
        "success_probability": str(success),
        "failure_probability": str(1 - success),
        "cosine_double_theta": str(1 - 2 * good_probability),
        "chebyshev_degree": 2 * iterations + 1,
        "formula": "sin^2((2j+1) theta), sin^2(theta)=good_probability",
    }
    if good_probability == 0:
        result["boundary_status"] = "no-good-amplitude"
    elif good_probability == 1:
        result["boundary_status"] = "already-certain"
    else:
        result["boundary_status"] = "oscillatory"
    return result


def evaluate(data):
    allowed = {"good_probability", "iterations", "search_up_to"}
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError(f"unknown fields: {', '.join(unknown)}")
    if "good_probability" not in data:
        raise ValueError("good_probability is required")
    good_probability = fraction(data["good_probability"], "good_probability")
    if not 0 <= good_probability <= 1:
        raise ValueError("good_probability must lie in [0, 1]")
    has_iterations = "iterations" in data
    has_search = "search_up_to" in data
    if has_iterations == has_search:
        raise ValueError("supply exactly one of iterations or search_up_to")
    if has_iterations:
        iterations = data["iterations"]
        if type(iterations) is not int or iterations < 0:
            raise ValueError("iterations must be a nonnegative integer")
        return describe(good_probability, iterations)
    bound = data["search_up_to"]
    if type(bound) is not int or bound < 0:
        raise ValueError("search_up_to must be a nonnegative integer")
    candidates = [describe(good_probability, j) for j in range(bound + 1)]
    best = max(Fraction(item["success_probability"]) for item in candidates)
    earliest = next(item for item in candidates if Fraction(item["success_probability"]) == best)
    return {
        "model": "ideal-matched-two-dimensional-grover",
        "good_probability": str(good_probability),
        "search_interval": [0, bound],
        "maximum_success_probability": str(best),
        "earliest_maximizer": earliest,
        "all_maximizers": [item["iterations"] for item in candidates
                            if Fraction(item["success_probability"]) == best],
        "scope": "finite exact search interval only",
    }


def self_test():
    assert chebyshev_t(0, Fraction(3, 5)) == 1
    assert chebyshev_t(1, Fraction(3, 5)) == Fraction(3, 5)
    assert chebyshev_t(3, Fraction(1, 2)) == -1
    assert success_probability(Fraction(1, 4), 1) == 1
    assert success_probability(Fraction(1, 4), 2) == Fraction(1, 4)
    assert success_probability(Fraction(1, 2), 1) == Fraction(1, 2)
    assert success_probability(Fraction(0), 99) == 0
    assert success_probability(Fraction(1), 99) == 1
    for probability in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 5), Fraction(1)):
        for iterations in range(7):
            assert success_probability(probability, iterations) == matrix_success_probability(probability, iterations)
    maximum = evaluate({"good_probability": "1/4", "search_up_to": 4})
    assert maximum["earliest_maximizer"]["iterations"] == 1
    return {"all_checks_passed": True, "checked_cases": 44}


def main(argv):
    if argv == ["--self-test"]:
        print(json.dumps(self_test(), sort_keys=True))
        return
    if len(argv) != 1:
        raise SystemExit("usage: check_grover_matched_start.py INPUT.json | --self-test")
    try:
        print(json.dumps(evaluate(read_json(argv[0])), sort_keys=True))
    except (OSError, TypeError, ValueError, ZeroDivisionError) as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main(sys.argv[1:])
