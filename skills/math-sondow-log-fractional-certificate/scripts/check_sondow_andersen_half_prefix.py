#!/usr/bin/env python3
"""Certify Sondow's finite Andersen cubic half-prefix at a prime power."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import comb, isqrt
from pathlib import Path
import sys


MODE = "sondow_andersen_half_prefix"
MAX_RESOURCE_LIMIT = 10_000
MAX_CONVOLUTION_N = 160


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor <= isqrt(value):
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def capped_power(base: int, exponent: int, cap: int) -> int:
    """Return base**exponent, but reject before allocating an oversized integer."""
    value = 1
    for _ in range(exponent):
        if value > cap // base:
            raise ValueError("p**h exceeds the resource_limit")
        value *= base
    return value


def parse(raw: object) -> tuple[int, int, int, int, int, dict[str, object]]:
    if not isinstance(raw, dict):
        raise ValueError("input must be an object")
    required = {"mode", "p", "h", "resource_limit"}
    allowed = required | {"convolution_max_n", "expected", "full_cutoff_substitution"}
    if not required <= raw.keys() <= allowed or raw.get("mode") != MODE:
        raise ValueError(f"input requires mode={MODE}, p, h, and resource_limit")
    p, h, resource_limit = raw["p"], raw["h"], raw["resource_limit"]
    if any(type(value) is not int for value in (p, h, resource_limit)):
        raise ValueError("p, h, and resource_limit must be integers")
    if not 1 <= resource_limit <= MAX_RESOURCE_LIMIT:
        raise ValueError(f"resource_limit must lie in [1,{MAX_RESOURCE_LIMIT}]")
    if h < 1:
        raise ValueError("h must be positive")

    # These inexpensive guards occur before primality testing and exponentiation.
    cap = 2 * resource_limit + 1
    if p < 3 or p > cap:
        raise ValueError("p exceeds the resource_limit or is not an odd prime")
    if h > cap.bit_length():
        raise ValueError("h exceeds the resource_limit")
    if not is_prime(p):
        raise ValueError("p must be an odd prime")
    power = capped_power(p, h, cap)
    if power % 2 == 0:
        raise ArithmeticError("an odd prime power was expected")
    half_index = (power - 1) // 2
    if half_index > resource_limit:
        raise ValueError("the half-index exceeds the resource_limit")

    convolution_max_n = raw.get("convolution_max_n", 0)
    if type(convolution_max_n) is not int or not 0 <= convolution_max_n <= MAX_CONVOLUTION_N:
        raise ValueError(f"convolution_max_n must lie in [0,{MAX_CONVOLUTION_N}]")
    if convolution_max_n > resource_limit:
        raise ValueError("convolution_max_n exceeds the resource_limit")
    if raw.get("full_cutoff_substitution", False) is not False:
        raise ValueError(
            "Sun's p**h-1 full cutoff is not this N=(p**h-1)/2 half-prefix; "
            "the requested substitution is outside this certificate"
        )
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return p, h, resource_limit, power, convolution_max_n, expected


def strip(value: int, prime: int) -> tuple[int, int]:
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return value, order


def binomial_step(unit: int, order: int, numerator: int, denominator: int, prime: int, modulus: int) -> tuple[int, int]:
    numerator_unit, numerator_order = strip(numerator, prime)
    denominator_unit, denominator_order = strip(denominator, prime)
    return (
        unit * numerator_unit * pow(denominator_unit, -1, modulus) % modulus,
        order + numerator_order - denominator_order,
    )


def half_prefix_residues(prime: int, height: int, index: int, modulus: int) -> tuple[int, int, int, int]:
    """Compute P_N/p**h and the Andersen sum in exact finite residue rings.

    The prefix is retained modulo p**(2h).  Its canonical residue is divisible
    by p**h, so division of that residue gives P_N/p**h modulo p**h; no modular
    inverse is used before the required division.
    """
    square_modulus = modulus * modulus
    central_unit = andersen_unit = 1
    central_order = andersen_order = 0
    prefix_mod_square = 0
    andersen_sum_mod = 0
    for k in range(index + 1):
        if 3 * central_order < 2 * height:
            central_term = central_unit**3 * prime ** (3 * central_order)
            prefix_mod_square = (prefix_mod_square + (21 * k + 8) * central_term) % square_modulus
        if 2 * andersen_order < height:
            andersen_term = andersen_unit**2 * prime ** (2 * andersen_order)
            andersen_sum_mod = (andersen_sum_mod + andersen_term) % modulus
        if k < index:
            central_unit, central_order = binomial_step(
                central_unit, central_order, 4 * k + 2, k + 1, prime, square_modulus
            )
            andersen_unit, andersen_order = binomial_step(
                andersen_unit, andersen_order, index + k + 1, k + 1, prime, modulus
            )
            if central_order < 0 or andersen_order < 0:
                raise ArithmeticError("binomial recurrence produced a negative p-adic order")
    if central_order != 0:
        raise ArithmeticError("C_N was unexpectedly divisible by p")
    if prefix_mod_square % modulus:
        raise ArithmeticError("the cubic half-prefix is not divisible by p**h")
    return prefix_mod_square // modulus, central_unit % modulus, andersen_sum_mod, prefix_mod_square


def andersen_sum(index: int) -> int:
    return sum(comb(index + j, j) ** 2 for j in range(index + 1))


def harmonic_values(maximum: int) -> list[Fraction]:
    values = [Fraction()]
    for k in range(1, maximum + 1):
        values.append(values[-1] + Fraction(1, k))
    return values


def verify_convolution(maximum: int) -> dict[str, object]:
    if not maximum:
        return {"checked": False, "max_n": 0, "identities_per_n": 0}
    harmonics = harmonic_values(2 * maximum)
    prefix = 0
    prior = Fraction()
    convolution = Fraction()
    for n in range(1, maximum + 1):
        k = n - 1
        prefix += (21 * k + 8) * comb(2 * k, k) ** 3
        central = comb(2 * n, n)
        reverse = andersen_sum(n - 1)
        if prefix != 4 * n * central * reverse:
            raise ArithmeticError("the finite Andersen triangular identity failed")
        normalized = sum(Fraction(comb(n, i) ** 2) * harmonics[n + i] for i in range(n + 1)) / central
        y_n = Fraction(21 * n - 8, n**3 * central**3)
        if normalized - prior != Fraction(2 * n - 5, 8 * n * (2 * n - 1)) + y_n * prefix / 8:
            raise ArithmeticError("the exact harmonic first-difference identity failed")
        convolution += y_n * prefix
        if convolution != 8 * normalized - 9 * harmonics[n] + 8 * harmonics[2 * n]:
            raise ArithmeticError("the finite exact convolution identity failed")
        prior = normalized
    return {"checked": True, "max_n": maximum, "identities_per_n": 3}


def certificate(raw: object) -> dict[str, object]:
    p, h, resource_limit, modulus, convolution_max_n, expected = parse(raw)
    index = (modulus - 1) // 2
    quotient, central_mod, reverse_mod, prefix_mod_square = half_prefix_residues(p, h, index, modulus)

    # Preserve the exact p**h division: reducing P_N modulo p**h first would be wrong.
    if central_mod % p == 0:
        raise ArithmeticError("C_N was unexpectedly nonunit modulo p**h")
    kernel_from_cubic = quotient * pow(8 * central_mod * central_mod % modulus, -1, modulus) % modulus
    kernel_from_andersen = reverse_mod * pow(central_mod, -1, modulus) % modulus
    if kernel_from_cubic != kernel_from_andersen:
        raise ArithmeticError("the two exact half-prefix kernels disagree")

    correction = (kernel_from_cubic * central_mod * central_mod - 1) % modulus
    convolution = verify_convolution(convolution_max_n)
    result: dict[str, object] = {
        "status": "finite_andersen_half_prefix_certified",
        "prime": p,
        "height": h,
        "modulus": modulus,
        "half_index_N": index,
        "resource_limit": resource_limit,
        "central_binomial_C_N_mod_p_h": central_mod,
        "cubic_prefix_mod_p_to_2h": prefix_mod_square,
        "cubic_prefix_divisible_by_p_h": True,
        "cubic_prefix_quotient_mod_p_h": quotient % modulus,
        "kernel_from_cubic_half_prefix": kernel_from_cubic,
        "kernel_from_andersen_sum": kernel_from_andersen,
        "andersen_sum_mod_p_h": reverse_mod,
        "kernel_times_C_N_squared_minus_1_mod_p_h": correction,
        "convolution": convolution,
        "scope": (
            "Exact finite identity and congruence for the half-prefix N=(p**h-1)/2. "
            "It does not assert a Sun full-cutoff congruence, a rounded-logarithm condition, "
            "or infinitely many violations."
        ),
        "irrationality_claim": False,
    }
    for key, value in expected.items():
        if key not in result or result[key] != value:
            raise ValueError(f"pinned field {key} did not reproduce")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(certificate(raw), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
