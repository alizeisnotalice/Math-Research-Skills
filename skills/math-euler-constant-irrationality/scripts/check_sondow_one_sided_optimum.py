#!/usr/bin/env python3
"""Certify a global one-sided rational-form optimum by exact Farey arithmetic.

For exact rational ``A`` and ``E > 0``, this program proves the finite
optimization statement

    min_{q >= 1} (q * (A + E) - floor(q * A)).

If a target x is separately known to satisfy A < x < A + E, its selected
primitive pair (q, a) consequently gives 0 < q*x-a < the displayed optimum.
It does not establish such an enclosure for any named constant, and it does
not reconstruct a Todd/Sondow weight vector.  A producer of that vector may
pass its compact metadata through ``positive_witness`` unchanged.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import ceil, comb, floor, gcd
from pathlib import Path
import sys
from typing import Any

# Share exact JSON parsing and rational formatting with the companion
# minimum-denominator Farey tool rather than maintaining a second parser.
SCRIPT_DIRECTORY = Path(__file__).resolve().parent
if str(SCRIPT_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIRECTORY))
from certify_minimum_denominator_interval import parse_rational, rational_text, read_case
from check_sondow_cell_interpolation import (
    primes_through,
    todd_denominator,
    todd_grid,
    todd_representation,
)


Q = Fraction


def parse_case(raw: dict[str, Any]) -> tuple[Q, Q, Q, dict[str, Any] | None]:
    required = {"A", "E"}
    missing = sorted(required.difference(raw))
    if missing:
        raise ValueError(f"missing required key(s): {', '.join(missing)}")
    unexpected = sorted(set(raw).difference(required | {"B", "positive_witness"}))
    if unexpected:
        raise ValueError(f"unexpected key(s): {', '.join(unexpected)}")
    A = parse_rational(raw["A"], "A")
    E = parse_rational(raw["E"], "E")
    if E <= 0:
        raise ValueError("E must be strictly positive")
    B = parse_rational(raw.get("B", 1), "B")
    if B <= 0:
        raise ValueError("B must be strictly positive")
    witness = raw.get("positive_witness")
    if witness is not None and not isinstance(witness, dict):
        raise ValueError("positive_witness must be an object when supplied")
    return A, E, B, witness


def vector_error(vector: tuple[int, int], centre: Q) -> Q:
    """Return denominator*centre-numerator for a (denominator, numerator) vector."""
    return vector[0] * centre - vector[1]


def vector_add(left: tuple[int, int], right: tuple[int, int], repetitions: int = 1) -> tuple[int, int]:
    return left[0] + repetitions * right[0], left[1] + repetitions * right[1]


def optimum(A: Q, E: Q) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int], list[dict[str, int | str]]]:
    """Return lower parent, upper parent, first interior mediant and exact updates.

    The returned lower parent (q,a) realizes the global objective.  The
    interval is (A, A+E], matching the strict lower endpoint needed for a
    one-sided enclosure A < x < A+E.
    """
    B = A + E
    left = (1, floor(A))
    right = (0, 1)  # formal positive infinity
    updates: list[dict[str, int | str]] = []
    while True:
        middle = vector_add(left, right)
        if vector_error(middle, A) >= 0:
            repetitions = floor(vector_error(left, A) / -vector_error(right, A))
            if repetitions < 1:
                raise ArithmeticError("nonpositive lower Stern--Brocot acceleration")
            left = vector_add(left, right, repetitions)
            updates.append({"side": "lower", "repetitions": repetitions})
            continue
        if vector_error(middle, B) < 0:
            repetitions = ceil(-vector_error(right, B) / vector_error(left, B)) - 1
            if repetitions < 1:
                raise ArithmeticError("nonpositive upper Stern--Brocot acceleration")
            right = vector_add(right, left, repetitions)
            updates.append({"side": "upper", "repetitions": repetitions})
            continue
        determinant = left[0] * right[1] - left[1] * right[0]
        if determinant != 1:
            raise ArithmeticError("Farey parents are not unimodular")
        if not (vector_error(left, A) >= 0 and vector_error(middle, A) < 0):
            raise ArithmeticError("lower endpoint comparison failed")
        if not (vector_error(right, B) < 0 <= vector_error(middle, B)):
            raise ArithmeticError("upper endpoint comparison failed")
        return left, right, middle, updates


def payload(vector: tuple[int, int]) -> dict[str, str]:
    denominator, numerator = vector
    if denominator == 0:
        if numerator != 1:
            raise ArithmeticError("unexpected projective Farey vector")
        return {
            "denominator": "0",
            "numerator": "1",
            "value": "+infinity",
            "formal_projective_bound": "true",
        }
    return {
        "denominator": str(denominator),
        "numerator": str(numerator),
        "value": rational_text(Q(numerator, denominator)),
    }


def verify_compressed_todd_witness(
    witness: dict[str, Any], normalized_A: Q, scale_B: Q, q: int
) -> dict[str, Any]:
    """Replay the R73 compressed Todd witness without expanding degree K."""
    required = {
        "kind", "source_degree_L", "effective_weights_sha256",
        "integer_weight_count", "max_integer_weight_bits",
    }
    if set(witness) != required or witness.get("kind") != "sondow-todd-compressed":
        raise ValueError("sondow-todd-compressed witness has an invalid schema")
    L = witness["source_degree_L"]
    count = witness["integer_weight_count"]
    bits = witness["max_integer_weight_bits"]
    digest = witness["effective_weights_sha256"]
    if type(L) is not int or L < 1:
        raise ValueError("source_degree_L must be a positive JSON integer")
    if type(count) is not int or count < 1 or type(bits) is not int or bits < 0:
        raise ValueError("integer_weight_count must be positive and max_integer_weight_bits nonnegative")
    if not isinstance(digest, str) or len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
        raise ValueError("effective_weights_sha256 must be a lowercase SHA-256 hex digest")
    if scale_B != 1:
        raise ValueError("sondow-todd-compressed replay currently requires B=1")

    multiplier = ceil(Q(2 * L + 1, q))
    ambient_degree = q * multiplier - 1
    fractional_target = q * normalized_A - floor(q * normalized_A)
    y = multiplier * fractional_target
    remaining_denominator = y.denominator
    effective_degree = 1
    for prime in primes_through(2 * L + 1):
        exponent = 0
        while remaining_denominator % prime == 0:
            remaining_denominator //= prime
            exponent += 1
        effective_degree = max(effective_degree, (prime - 1) * exponent)
    if remaining_denominator != 1:
        raise ArithmeticError("compressed target denominator does not divide the R72 Todd range")
    if effective_degree > min(ambient_degree, 2 * L):
        raise ArithmeticError("effective degree exceeds the compressed Todd bound")
    fractional_y = y - floor(y)
    if todd_denominator(effective_degree) % fractional_y.denominator:
        raise ArithmeticError("effective target is outside its asserted Todd grid")

    coefficients = todd_representation(effective_degree, fractional_y)
    for index in range(effective_degree):
        coefficients[index] += 2 * floor(y) * comb(effective_degree - 1, index)
    actual = todd_grid(effective_degree)[1]
    if sum(Q(weight) * value for weight, value in zip(coefficients, actual)) != y:
        raise ArithmeticError("compressed Todd coefficients do not reconstruct y")
    reconstructed_digest = sha256(" ".join(map(str, coefficients)).encode("ascii")).hexdigest()
    reconstructed_bits = max(abs(weight).bit_length() for weight in coefficients)
    if (len(coefficients), reconstructed_bits, reconstructed_digest) != (count, bits, digest):
        raise ArithmeticError("compressed Todd summary disagrees with its exact reconstruction")
    correction = y / (ambient_degree + 1)
    if correction != fractional_target / q:
        raise ArithmeticError("compressed Todd correction has the wrong normalized value")
    return {
        "status": "verified_exact_compressed_todd_witness",
        "source_degree_L": L,
        "selected_q": str(q),
        "multiplier_m": str(multiplier),
        "ambient_degree": str(ambient_degree),
        "effective_degree": effective_degree,
        "integer_weight_count": len(coefficients),
        "max_integer_weight_bits": reconstructed_bits,
        "effective_weights_sha256": reconstructed_digest,
        "target_y": rational_text(y),
        "correction_exact": rational_text(correction),
        "weights_emitted": False,
    }


def certificate(raw: dict[str, Any]) -> dict[str, Any]:
    raw_A, raw_E, scale_B, witness = parse_case(raw)
    # B=1 is the usual direct enclosure.  The optional scale composes with a
    # certificate A < B*x < A+E without treating its raw remainder as x-A.
    A, E = raw_A / scale_B, raw_E / scale_B
    B = A + E
    left, right, middle, updates = optimum(A, E)
    q, a = left
    objective = q * B - a
    primitive = gcd(q, a) == 1
    if q <= 0 or not primitive or objective <= 0:
        raise ArithmeticError("invalid optimizing Farey parent")
    if a != floor(q * A):
        raise ArithmeticError("selected numerator is not floor(q*A)")
    if q * A - a < 0:
        raise ArithmeticError("selected form is not one-sided nonnegative at A")
    result: dict[str, Any] = {
        "claim_scope": "exact global optimum for the supplied rational enclosure only; any statement about x is conditional on a separate strict enclosure supplied_A < supplied_B*x < supplied_A+supplied_E",
        "input": {
            "supplied_A": rational_text(raw_A), "supplied_E": rational_text(raw_E),
            "supplied_B": rational_text(scale_B), "normalized_A": rational_text(A),
            "normalized_E": rational_text(E), "upper_endpoint": rational_text(B),
            "enclosure_interpretation": "supplied_A < supplied_B*x < supplied_A+supplied_E, hence normalized_A < x < normalized_A+normalized_E",
        },
        "objective": {
            "expression": "min_{q>=1} (q*(A+E)-floor(q*A))",
            "global_minimum": rational_text(objective),
            "selected_q": str(q),
            "selected_a": str(a),
        },
        "strict_primitive_gap": {
            "conditional_statement": "For every real x with normalized_A < x < normalized_A+normalized_E, 0 < q*x-a < global_minimum.",
            "selected_pair_primitive": primitive,
            "gcd_q_a": str(gcd(q, a)),
            "nonnegative_at_lower_endpoint": rational_text(q * A - a),
            "strict_upper_margin": rational_text(objective),
            "rational_denominator_consequence": {
                "conditional_statement": "If such an x is reduced rational with denominator b, then b > 1/global_minimum.",
                "excluded_reduced_denominators_at_most": str(floor(1 / objective)),
            },
        },
        "farey_certificate": {
            "orientation": "(denominator, numerator)",
            "lower_parent": payload(left),
            "upper_parent": payload(right),
            "first_fraction_in_open_closed_interval": payload(middle),
            "interval": {"lower": rational_text(A), "lower_included": False, "upper": rational_text(B), "upper_included": True},
            "unimodular_determinant": "1",
            "accelerated_updates": updates,
            "finite_reason": "The returned vectors are consecutive unimodular Farey vectors, with (0,1) explicitly represented as the formal +infinity bound when the interval reaches the next integer. The first mediant in (A,A+E] and the endpoint comparisons give the standard cone argument: every q>=1 contributes at least the lower-parent value q*(A+E)-floor(q*A).",
        },
    }
    if witness is not None:
        if witness.get("kind") == "sondow-todd-compressed":
            result["positive_witness_verification"] = verify_compressed_todd_witness(
                witness, A, scale_B, q
            )
        else:
            result["positive_witness_metadata"] = {
                "status": "opaque producer-supplied witness metadata; not reconstructed or independently verified by this Farey optimizer",
                "metadata": witness,
                "interface": "Use kind sondow-todd-compressed for exact R73 compact replay. Other metadata is retained without a verification claim.",
            }
    return result


def brute_force(A: Q, E: Q, limit: int) -> Q:
    return min(q * (A + E) - floor(q * A) for q in range(1, limit + 1))


def self_test() -> None:
    cases = 0
    for A in (Q(-4, 7), Q(0), Q(1, 2), Q(7, 13), Q(19, 31), Q(5)):
        for E in (Q(1, 3), Q(1, 40), Q(1, 500)):
            left, _, _, _ = optimum(A, E)
            q, a = left
            best = q * (A + E) - a
            # For q > best/E, q*E already exceeds the candidate.  This makes
            # the independent enumeration finite without being the algorithm.
            bound = floor(best / E)
            if best != brute_force(A, E, max(1, bound)):
                raise AssertionError(f"bounded brute-force mismatch for A={A}, E={E}")
            if a != floor(q * A) or gcd(q, a) != 1:
                raise AssertionError("primitive lower parent check failed")
            cases += 1
    sample = certificate({"A": "7/13", "E": "1/40"})
    if sample["objective"]["selected_q"] != "2" or sample["objective"]["selected_a"] != "1":
        raise AssertionError("fixture optimum changed")
    boundary = certificate({"A": "9/10", "E": "1/10"})
    parent = boundary["farey_certificate"]["upper_parent"]
    if parent["value"] != "+infinity" or boundary["objective"]["global_minimum"] != "1":
        raise AssertionError("integer-endpoint Farey encoding failed")
    negative = certificate({"A": "-1/10", "E": "3/5"})
    if negative["objective"]["selected_q"] != "1":
        raise AssertionError("negative integer-crossing optimum failed")
    scaled = certificate({"A": "3", "B": "5", "E": "1/10"})
    if (scaled["input"]["normalized_A"], scaled["objective"]["selected_q"]) != ("3/5", "5"):
        raise AssertionError("scaled signed-cell interface failed")
    compressed = certificate({
        "A": "7/13", "E": "1/40",
        "positive_witness": {
            "kind": "sondow-todd-compressed", "source_degree_L": 12,
            "integer_weight_count": 1, "max_integer_weight_bits": 2,
            "effective_weights_sha256": "d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35",
        },
    })
    if compressed["positive_witness_verification"]["status"] != "verified_exact_compressed_todd_witness":
        raise AssertionError("compressed Todd fixture failed")
    zero = certificate({
        "A": "1/2", "E": "1/100",
        "positive_witness": {
            "kind": "sondow-todd-compressed", "source_degree_L": 1,
            "integer_weight_count": 1, "max_integer_weight_bits": 0,
            "effective_weights_sha256": "5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9",
        },
    })
    if zero["positive_witness_verification"]["target_y"] != "0":
        raise AssertionError("zero compressed Todd fixture failed")
    print(json.dumps({"self_test": "passed", "independent_bounded_cases": cases, "fixture": "A=7/13,E=1/40"}, sort_keys=True))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--input", type=Path, help="JSON object with exact A and strictly positive E")
    mode.add_argument("--self-test", action="store_true", help="run bounded independent exact checks")
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        if args.self_test:
            self_test()
        else:
            print(json.dumps(certificate(read_case(args.input)), indent=2, sort_keys=True))
    except (ArithmeticError, AssertionError, OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
