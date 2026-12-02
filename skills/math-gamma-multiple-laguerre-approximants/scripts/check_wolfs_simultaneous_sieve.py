#!/usr/bin/env python3
"""Certify simultaneous local valuations without expanding the huge Laguerre form.

This is a finite, modular implementation of the R111 tail certificate.  It
does not construct R_n, its numerator, or its denominator.  It certifies the
local valuations of the particular M\u00f6bius mixture only; it intentionally
makes no assertion about the total remaining denominator.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd, prod
from pathlib import Path
import sys


def valuation(value: int, prime: int) -> int:
    """Return v_prime(value), for nonzero integer value."""
    if value == 0:
        raise ValueError("zero has no finite valuation")
    value = abs(value)
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 1 if divisor == 2 else 2
    return True


def distinct_prime_factors(value: int) -> list[int]:
    factors: list[int] = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        factors.append(value)
    return factors


def is_squarefree(value: int, factors: list[int]) -> bool:
    return all(value % (prime * prime) for prime in factors)


def mobius_terms(primes: list[int]) -> list[tuple[int, int]]:
    """Return (d, mu(M/d)) for squarefree M=product(primes)."""
    terms = [(1, (-1) ** len(primes))]
    for prime in primes:
        terms += [(divisor * prime, -sign) for divisor, sign in terms]
    return terms


def floor_log(value: int, prime: int) -> int:
    answer = 0
    while value >= prime:
        value //= prime
        answer += 1
    return answer


def central_carries(value: int, prime: int) -> int:
    """The number of base-prime carries in value+value."""
    carries = carry = 0
    while value:
        value, digit = divmod(value, prime)
        carry = (2 * digit + carry) // prime
        carries += carry
    return carries


def fracmod(value: Fraction, modulus: int) -> int:
    value = Fraction(value)
    if gcd(value.denominator, modulus) != 1:
        raise ArithmeticError("normalised modular fraction has a nonunit denominator")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def factorial_tail_lower(prime: int, level: int) -> int:
    """Lower bound for p^3 times the omitted factorial-series tail."""
    return (prime**level - 1) // (prime - 1) - 3 * level + 3


def defect_cutoff_for_digits(prime: int, digits: int) -> tuple[int, int]:
    """Smallest p^s giving two spare places for the R111 *defect* tail."""
    level = 2
    # This is deliberately three places stronger than the p^3 Xi truncation:
    # the sparse defect has already spent its p^5 normalisation differently.
    raw_lower = lambda s: (prime**s - 1) // (prime - 1) - 3 * s
    while raw_lower(level) < digits + 2:
        level += 1
    return prime**level, level


def factorial_cutoff_for_digits(prime: int, digits: int) -> tuple[int, int]:
    """Smallest p^s sufficient for p^3 Xi_p modulo p^digits."""
    level = 2
    while factorial_tail_lower(prime, level) < digits:
        level += 1
    return prime**level, level


def factorial_series_scaled(prime: int, digits: int) -> tuple[int, int]:
    """Return p^3 Xi_p modulo p^digits and the exact finite cutoff used."""
    cutoff, _ = factorial_cutoff_for_digits(prime, digits)
    modulus = prime**digits
    unit_factorial = 1
    factorial_order = 0
    total = 0
    for index in range(1, cutoff):
        order = valuation(index, prime)
        unit = index // prime**order
        exponent = factorial_order - 2 * order + 3
        if exponent < 0:
            raise ArithmeticError("factorial normalisation retained a pole")
        if exponent < digits:
            sign = 1 if index % 2 else -1
            total = (total + sign * prime**exponent * unit_factorial * pow(unit, -2, modulus)) % modulus
        unit_factorial = unit_factorial * unit % modulus
        factorial_order += order
    return total, cutoff


def tail_parameters(index: int, prime: int) -> dict[str, int]:
    height = valuation(index, prime)
    cofactor = index // prime**height
    carries = central_carries(cofactor, prime)
    log_bound = floor_log(2 * index, prime)
    far_tail = prime ** (height - 1) - carries - log_bound
    return {
        "index_height": height,
        "cofactor_carries": carries,
        "log_bound": log_bound,
        "far_tail_order": far_tail,
    }


def scaled_defect(index: int, prime: int, digits: int) -> tuple[int, dict[str, int]]:
    """Compute p^5(R_N-lambda_N)/N^2 modulo p^digits from a certified tail.

    The recurrence is over only j < p^s.  All divisions are p-integral under
    the checks below, so Fraction is used merely to reduce them before taking
    a modular inverse.
    """
    values = tail_parameters(index, prime)
    height = values["index_height"]
    carries = values["cofactor_carries"]
    far_tail = values["far_tail_order"]
    cutoff, _ = defect_cutoff_for_digits(prime, digits)
    if cutoff > prime**height:
        raise ValueError("undetermined: factorial cutoff exceeds available p-power height")
    if far_tail - 2 * height + 5 < digits:
        raise ValueError("undetermined: far-tail bound is below requested modular precision")
    if 3 * height - 4 < digits:
        raise ValueError("undetermined: near-denominator normalisation is not certified")
    if prime ** (height - 1) - carries < digits:
        raise ValueError("undetermined: finite-product normalisation is not certified")

    modulus = prime**digits
    unit_product = 1
    unit_factorial = 1
    factorial_order = 0
    total = 0
    running = (-7 - 4 * index) % modulus
    four_order = valuation(4, prime)
    four_unit = 4 // prime**four_order
    for j in range(1, cutoff):
        order = valuation(j, prime)
        unit = j // prime**order
        exponent = 5 + factorial_order - 2 * order - four_order
        if exponent < 0:
            raise ArithmeticError("defect normalisation retained a pole")
        if exponent < digits:
            sign = 1 if j % 2 else -1
            term = prime**exponent * unit_factorial * pow(four_unit * unit * unit, -1, modulus)
            total = (total + sign * term * unit_product * running) % modulus
        unit_factorial = unit_factorial * unit % modulus
        factorial_order += order
        if j + 1 < cutoff:
            z = fracmod(Fraction(index, j), modulus)
            unit_product = unit_product * pow(1 - z, 4, modulus) * pow(1 - 2 * z, -1, modulus) % modulus
            running = (running + fracmod(Fraction(-8 * index, index - j)
                                        - Fraction(4 * index, j + 1)
                                        + Fraction(2 * index, 2 * index - j), modulus)) % modulus
    values.update({"tail_starts": cutoff, "modulus_digits": digits})
    return total, values


def coefficient_valuation(prime: int) -> int:
    """v_p(C_p), with C_p=-7 Xi_p/4, as certified in the factorial route."""
    return {2: -5, 3: -1, 7: -1}.get(prime, -2)


def parse(raw: object) -> tuple[int, int, dict[str, object]]:
    if not isinstance(raw, dict) or not {"M", "h"} <= raw.keys() <= {"M", "h", "expected"}:
        raise ValueError("input fields are M, h, and optional expected")
    base, height = raw["M"], raw["h"]
    if isinstance(base, bool) or not isinstance(base, int) or base < 2:
        raise ValueError("M must be an integer at least two")
    if isinstance(height, bool) or not isinstance(height, int) or height < 1:
        raise ValueError("h must be a positive integer")
    factors = distinct_prime_factors(base)
    if not is_squarefree(base, factors):
        raise ValueError("M must be squarefree")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return base, height, expected


def certificate(raw: object) -> dict[str, object]:
    base, height, expected = parse(raw)
    primes = distinct_prime_factors(base)
    phi = prod(prime - 1 for prime in primes)
    multiplier = prod(prime * prime + prime + 1 for prime in primes)
    n = pow(base, height)
    local = []
    for prime in primes:
        adjustment = coefficient_valuation(prime) + valuation(multiplier, prime)
        # Two spare output places after p^5 and the fixed phi division.
        digits = 5 + adjustment + 2 + valuation(phi, prime)
        if digits < 1:
            raise ValueError("undetermined: theorem precision would be nonpositive")
        parts = []
        mixture = 0
        for divisor, mobius in mobius_terms(primes):
            residue, tail = scaled_defect(divisor * n, prime, digits)
            mixture = (mixture + mobius * divisor**3 * residue) % (prime**digits)
            parts.append({"d": divisor, "scaled_defect_residue": residue,
                          "index_height": tail["index_height"], "tail_starts": tail["tail_starts"],
                          "far_tail_order": tail["far_tail_order"],
                          "cofactor_carries": tail["cofactor_carries"]})
        xi, xi_cutoff = factorial_series_scaled(prime, digits)
        theory = fracmod(Fraction(-7 * prime * prime, 4), prime**digits) * xi * phi * multiplier % (prime**digits)
        if mixture != theory:
            raise ArithmeticError("sparse defect mixture disagrees with independently accumulated factorial coefficient")
        observed_scaled_order = valuation(theory, prime)
        expected_scaled_order = 5 + adjustment + valuation(phi, prime)
        if observed_scaled_order != expected_scaled_order:
            raise ArithmeticError("factorial coefficient has insufficient nonzero residue at the requested precision")
        # The harmonic mixture, after p^5 phi/n^2 scaling, has order at least
        # 5+v_p(phi)+h+1.  It cannot alter this residue at the chosen precision.
        harmonic_lower = 5 + valuation(phi, prime) + height + 1
        if harmonic_lower < digits:
            raise ValueError("undetermined: harmonic-sieve tail is below requested modular precision")
        min_height = min(item["index_height"] for item in parts)
        min_far_margin = min(item["far_tail_order"] - 2 * item["index_height"] + 5 for item in parts)
        min_product_margin = min(prime ** (item["index_height"] - 1) - item["cofactor_carries"] for item in parts)
        local.append({
            "p": prime,
            "defect_tail_starts": parts[0]["tail_starts"],
            "factorial_tail_starts": xi_cutoff,
            "modulus_digits": digits,
            "C_p_valuation": coefficient_valuation(prime),
            "S_M_valuation": valuation(multiplier, prime),
            "phi_valuation": valuation(phi, prime),
            "p5_phi_X_over_n2_residue": theory,
            "p5_phi_X_over_n2_valuation": observed_scaled_order,
            "harmonic_remainder_order_lower": harmonic_lower,
            "certified_v_p_X_M_M_to_h": 2 * height + adjustment,
            "tail_diagnostics": {
                "required_modulus_digits": digits,
                "minimum_index_height": min_height,
                "minimum_far_tail_margin": min_far_margin,
                "minimum_near_denominator_order": 3 * min_height - 4,
                "minimum_product_normalisation_order": min_product_margin,
                "factorial_defect_tail_lower": (parts[0]["tail_starts"] - 1) // (prime - 1)
                    - 3 * valuation(parts[0]["tail_starts"], prime),
            },
            "summands": parts,
        })
    result: dict[str, object] = {
        "status": "certified-simultaneous-local-valuations",
        "M": base,
        "h": height,
        "primes": primes,
        "phi_M": phi,
        "S_M": multiplier,
        "n_decimal_digits": len(str(n)),
        "local_certificates": local,
        "scope": (
            "Finite modular certificate for the R111 M\u00f6bius mixture X_M(M^h), without expanding R_n. "
            "It proves only the listed p-adic valuations at primes dividing squarefree M; it does not factor, "
            "bound, or certify the remaining total reduced denominator."
        ),
        "irrationality_claim": False,
    }
    local_orders = [item["certified_v_p_X_M_M_to_h"] for item in local]
    for key, value in expected.items():
        actual = local_orders if key == "local_orders" else result.get(key)
        if actual != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def self_test() -> dict[str, object]:
    examples = Path(__file__).resolve().parents[1] / "examples"
    accepted = certificate(json.loads((examples / "wolfs-simultaneous-sieve-2310-h20.json").read_text(encoding="utf-8")))
    rejected = 0
    for name in ("wolfs-simultaneous-sieve-undetermined-height.json", "wolfs-simultaneous-sieve-rejected-nonsquarefree.json"):
        try:
            certificate(json.loads((examples / name).read_text(encoding="utf-8")))
        except (ArithmeticError, ValueError):
            rejected += 1
    values = [item["certified_v_p_X_M_M_to_h"] for item in accepted["local_certificates"]]
    return {"status": "self-test", "M": accepted["M"], "orders": values,
            "rejected_inputs": rejected, "all_checks_passed": values == [35, 40, 38, 41, 38] and rejected == 2}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        result = self_test() if arguments.self_test else certificate(json.loads(arguments.input.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0 if not arguments.self_test or result["all_checks_passed"] else 1
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
