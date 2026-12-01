#!/usr/bin/env python3
"""Certify a finite weighted prime-valuation least-squares fit exactly.

For one positive integer ``n``, this program uses the finite positive Sondow
weights on ``n+1,...,2n``.  It fits a supplied rational target vector using
valuation columns at a supplied finite list of primes.  Every matrix entry,
coefficient and residual is a ``Fraction``.  The reported normal equations
and Pythagorean identity are a certificate for the stated finite model.

It does not search over primes, pass to an infinite index family, or imply an
irrationality result for Euler's constant.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from sondow_prime_moments import is_prime, prime_valuation, sondow_weight_table, valuation_moments


Q = Fraction


def text(value: Q) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational(value: Any, label: str) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact rational")
    try:
        return Q(str(value))
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{label} must be an exact rational") from error


def dot(left: list[Q], right: list[Q]) -> Q:
    return sum((x * y for x, y in zip(left, right, strict=True)), Q(0))


def solve_square(matrix: list[list[Q]], right: list[Q]) -> list[Q] | None:
    size = len(right)
    augmented = [row[:] + [value] for row, value in zip(matrix, right, strict=True)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if augmented[row][column] != 0), None)
        if pivot is None:
            return None
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for row in range(size):
            if row == column or augmented[row][column] == 0:
                continue
            multiplier = augmented[row][column]
            augmented[row] = [a - multiplier * b for a, b in zip(augmented[row], augmented[column], strict=True)]
    return [augmented[index][-1] for index in range(size)]


def parse(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("top-level JSON value must be an object")
    has_n = "n" in data
    has_indices = "indices" in data
    if has_n == has_indices:
        raise ValueError("supply exactly one of n or indices")
    if has_n:
        n = data["n"]
        if isinstance(n, bool) or not isinstance(n, int) or n < 1:
            raise ValueError("n must be a positive integer")
        indices = [n]
        domain = "window"
    else:
        raw_indices = data["indices"]
        if not isinstance(raw_indices, list) or not raw_indices:
            raise ValueError("indices must be a nonempty list of integers")
        if any(isinstance(value, bool) or not isinstance(value, int) or value < 1
               for value in raw_indices):
            raise ValueError("each index must be a positive integer")
        if len(set(raw_indices)) != len(raw_indices):
            raise ValueError("indices must be distinct")
        indices = list(raw_indices)
        domain = "index_moments"
    primes = data.get("primes")
    if not isinstance(primes, list) or not primes:
        raise ValueError("primes must be a nonempty list")
    if any(isinstance(value, bool) or not isinstance(value, int) or not is_prime(value) for value in primes):
        raise ValueError("primes must contain only prime integers")
    if len(set(primes)) != len(primes):
        raise ValueError("primes must be distinct")
    row_count = indices[0] if domain == "window" else len(indices)
    if len(primes) > row_count:
        raise ValueError("a unique fit needs no more feature columns than finite rows")
    mode = data.get("feature_mode", "centered_geometric")
    if mode not in ("valuation", "centered_geometric"):
        raise ValueError("feature_mode must be valuation or centered_geometric")
    target = data.get("target", {"kind": "constant", "value": "1"})
    if not isinstance(target, dict):
        raise ValueError("target must be an object")
    kind = target.get("kind")
    if kind == "constant":
        values = [rational(target.get("value"), "target.value")] * row_count
    elif kind == "values":
        raw_values = target.get("values")
        if not isinstance(raw_values, list) or len(raw_values) != row_count:
            raise ValueError("target.values must have one entry for every finite row")
        values = [rational(value, f"target.values[{index}]") for index, value in enumerate(raw_values)]
    else:
        raise ValueError("target.kind must be constant or values")
    if domain == "window":
        weights = None
    else:
        raw_weights = data.get("index_weights", ["1"] * row_count)
        if not isinstance(raw_weights, list) or len(raw_weights) != row_count:
            raise ValueError("index_weights must have one positive rational entry for every index")
        weights = [rational(value, f"index_weights[{index}]") for index, value in enumerate(raw_weights)]
        if any(value <= 0 for value in weights):
            raise ValueError("index_weights must be strictly positive")
    return {"domain": domain, "indices": indices, "primes": primes, "mode": mode,
            "target": values, "index_weights": weights}


def certificate(path: Path) -> dict[str, Any]:
    spec = parse(path)
    domain, indices, primes, mode, target = (spec[key] for key in ("domain", "indices", "primes", "mode", "target"))
    if domain == "window":
        n = indices[0]
        source_rows = sondow_weight_table(n)
        weights = [Q(row["weight"]) for row in source_rows]
        features = []
        for prime in primes:
            baseline = Q(0) if mode == "valuation" else Q(1, prime - 1)
            features.append([Q(prime_valuation(row["value"], prime)) - baseline for row in source_rows])
        display_rows = [
            {"value": source["value"], "weight": str(source["weight"])}
            for source in source_rows
        ]
    else:
        weights = spec["index_weights"]
        moment_rows = [valuation_moments(n, primes) for n in indices]
        features = []
        for column, prime in enumerate(primes):
            baseline = Q(0) if mode == "valuation" else Q(1, prime - 1)
            features.append([Q(moment["moments"][column]["mean"]) - baseline for moment in moment_rows])
        display_rows = [
            {"index": n, "window": [n + 1, 2 * n], "weight": text(weights[row]),
             "sondow_total_weight": str(moment_rows[row]["total_weight"])}
            for row, n in enumerate(indices)
        ]
    row_count = len(target)
    total = sum(weights, Q(0))
    weighted_features = [
        [weight * value for weight, value in zip(weights, feature, strict=True)]
        for feature in features
    ]
    gram = [[dot(weighted_feature, other) / total for other in features]
            for weighted_feature in weighted_features]
    rhs = [dot(weighted_feature, target) / total for weighted_feature in weighted_features]
    coefficients = solve_square(gram, rhs)
    if coefficients is None:
        raise ValueError("feature Gram matrix is singular for this finite input")
    fitted = [dot([features[column][row] for column in range(len(primes))], coefficients)
              for row in range(row_count)]
    residual = [target[row] - fitted[row] for row in range(row_count)]
    normal = [dot(weighted_feature, residual) / total for weighted_feature in weighted_features]
    error = dot([weights[row] * residual[row] for row in range(row_count)], residual) / total
    target_energy = dot([weights[row] * target[row] for row in range(row_count)], target) / total
    projection_energy = dot(rhs, coefficients)
    if any(value != 0 for value in normal):
        raise ArithmeticError("exact normal equation check failed")
    if target_energy - projection_energy != error:
        raise ArithmeticError("exact Pythagorean identity check failed")
    result = {
        "certificate": "finite-exact-weighted-least-squares",
        "fit_domain": domain,
        "primes": primes,
        "feature_mode": mode,
        "total_weight": text(total),
        "coefficients": [text(value) for value in coefficients],
        "weighted_squared_error": text(error),
        "weighted_residual_sum": text(error * total),
        "target_energy": text(target_energy),
        "projection_energy": text(projection_energy),
        "normal_equation_residuals": [text(value) for value in normal],
        "pythagorean_identity_verified": True,
        "rows": [
            {**source, "target": text(target[index]), "fitted": text(fitted[index]),
             "residual": text(residual[index]),
             "features": [text(feature[index]) for feature in features]}
            for index, source in enumerate(display_rows)
        ],
        "scope": ("This is an exact optimum only for the displayed finite prime list, feature mode, target, "
                  "and finite rows. It gives no bound for growing or unrestricted prime families and no irrationality conclusion."),
    }
    if domain == "window":
        result.update({"n": indices[0], "window": [indices[0] + 1, 2 * indices[0]]})
    else:
        result.update({"indices": indices, "index_weights": [text(value) for value in weights]})
    return result


def self_test() -> None:
    here = Path(__file__).resolve().parents[1] / "examples" / "finite-prime-fit-positive.json"
    result = certificate(here)
    assert result["normal_equation_residuals"] == ["0", "0"]
    assert result["pythagorean_identity_verified"]
    assert Fraction(result["weighted_squared_error"]) > 0
    multi = certificate(Path(__file__).resolve().parents[1] / "examples" / "finite-prime-fit-multi-index.json")
    assert multi["fit_domain"] == "index_moments"
    assert multi["normal_equation_residuals"] == ["0", "0"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if arguments.self_test:
            if arguments.input_json is not None:
                raise ValueError("--self-test takes no input file")
            self_test()
            print(json.dumps({"self_test": "passed", "exact_normal_equations": True}, sort_keys=True))
            return 0
        if arguments.input_json is None:
            raise ValueError("input_json is required unless --self-test is used")
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        print(json.dumps(certificate(arguments.input_json), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
