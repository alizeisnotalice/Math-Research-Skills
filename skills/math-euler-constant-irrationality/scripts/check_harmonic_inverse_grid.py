#!/usr/bin/env python3
"""Exact R58--R60 inverse-moment harmonic-grid certificates.

``grid`` constructs a point of the R60 correction grid.  ``seed`` adds an
R58 geometric seed and moves its harmonic output to an integral grid point.
Both are finite exact arithmetic checks; neither controls a real remainder.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import comb, factorial, lcm
from pathlib import Path
from typing import Any

Q = Fraction


def as_text(value: Any) -> Any:
    if isinstance(value, Q):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: as_text(item) for key, item in value.items()}
    if isinstance(value, list):
        return [as_text(item) for item in value]
    return value


def integer(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{label} must be a JSON integer")
    return value


def v2(value: int | Q) -> int:
    if not value:
        raise ValueError("the 2-adic order of zero is not finite")
    if isinstance(value, Q):
        return v2(value.numerator) - v2(value.denominator)
    absolute = abs(value)
    return (absolute & -absolute).bit_length() - 1


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def primes_through(limit: int) -> list[int]:
    return [value for value in range(2, limit + 1) if is_prime(value)]


def prime_powers(limit: int) -> list[tuple[int, int]]:
    result: list[tuple[int, int]] = []
    for prime_value in primes_through(limit):
        power = prime_value
        while power <= limit:
            result.append((power, prime_value))
            power *= prime_value
    return sorted(result, reverse=True)


def odd_lcm(limit: int) -> int:
    return lcm(*range(1, limit + 1, 2))


def odd_part(value: int) -> int:
    """Return the odd part of a positive integer."""
    if value < 1:
        raise ValueError("the odd part is only defined here for positive integers")
    return value >> v2(value)


def translated_column_denominators(M: int, r: int) -> list[int]:
    """R66 denominators d_(t,r), computed by an exact adjacent-window update."""
    if M % 2 == 0 or not 0 <= r <= (M - 5) // 2:
        raise ValueError("require odd M and 0 <= r <= (M-5)/2")
    numerator = 1
    for value in range(5, 2 * r + 6, 2):
        numerator *= value
    denominator, remainder = divmod(numerator, odd_part(factorial(r)))
    if remainder:
        raise ArithmeticError("the first translated column is not integral")
    result = []
    for t in range(2, (M - 1) // 2 - r + 1):
        result.append(denominator)
        denominator, remainder = divmod(denominator * (2 * t + 2 * r + 3), 2 * t + 1)
        if remainder:
            raise ArithmeticError("an adjacent translated column update was not integral")
    return result


def translated_grid_denominator(M: int, r: int) -> int:
    return lcm(*translated_column_denominators(M, r))


def sharp_cutoff(M: int) -> tuple[int, int]:
    """The least odd prime power Q>M/3 and its base prime."""
    qualifying = [(power, prime_value) for power, prime_value in prime_powers(M) if 3 * power > M]
    if not qualifying:
        raise ArithmeticError("no odd prime power lies above M/3")
    return min(qualifying)


def harmonic_table(limit: int) -> list[Q]:
    values = [Q()]
    for index in range(1, limit + 1):
        values.append(values[-1] + Q(1, index))
    return values


def add_scaled(destination: Counter[int], source: dict[int, int], multiple: int) -> None:
    for index, coefficient in source.items():
        destination[index] += multiple * coefficient


def packet(t: int) -> Counter[int]:
    return Counter({2 * t: 1, t: -1, 2 * t + 2: -1, t + 1: 1})


def correction_value(t: int, r: int, J: int) -> Q:
    if r < 2 * J or t < 2:
        raise ValueError("R59 requires r >= 2J and t >= 2")
    denominator = 1
    for index in range(r + 1):
        denominator *= 2 * (t + index) + 1
    return Q(2 ** (r - 2 * J) * factorial(r), denominator)


def correction_vector(t: int, r: int, J: int) -> Counter[int]:
    result: Counter[int] = Counter()
    for index in range(r + 1):
        x = t + index
        scale = (-1) ** (J - 1 + index) * comb(r, index) * (x * (x + 1)) ** J
        add_scaled(result, packet(x), scale)
    return Counter({index: coefficient for index, coefficient in result.items() if coefficient})


def residue(value: Q, prime_value: int) -> int:
    if value.denominator % prime_value == 0:
        raise ArithmeticError("a modular residue used a noninvertible denominator")
    return value.numerator * pow(value.denominator, -1, prime_value) % prime_value


def verify_log_rows(weights: dict[int, int]) -> None:
    largest = max(weights, default=1)
    for prime_value in primes_through(largest):
        total, power = 0, prime_value
        while power <= largest:
            total += sum(weights.get(index, 0) for index in range(power, largest + 1, power))
            power *= prime_value
        if total:
            raise ArithmeticError(f"prime-log row at {prime_value} did not vanish")


def verify_vector(weights: dict[int, int], harmonic: list[Q], J: int, target: Q, M: int, endpoint: int) -> dict[str, Any]:
    weights = {index: coefficient for index, coefficient in weights.items() if coefficient}
    if not weights:
        raise ArithmeticError("the requested output produced the zero vector")
    if min(weights) < 2 or max(weights) > M + 1:
        raise ArithmeticError("constructed support escaped [2, M+1]")
    actual_endpoint = sum(weights.values())
    actual_harmonic = sum(coefficient * harmonic[index - 1] for index, coefficient in weights.items())
    if actual_endpoint != endpoint or actual_harmonic != target:
        raise ArithmeticError("endpoint or harmonic output does not match the requested target")
    verify_log_rows(weights)
    inverse_moments = [sum(Q(coefficient, index ** power) for index, coefficient in weights.items()) for power in range(1, J + 1)]
    if any(inverse_moments):
        raise ArithmeticError("a prescribed inverse moment did not vanish")
    return {
        "endpoint": actual_endpoint, "harmonic_output": actual_harmonic,
        "reduced_numerator": actual_harmonic.numerator, "reduced_denominator": actual_harmonic.denominator,
        "harmonic_output_v2": None if not actual_harmonic else v2(actual_harmonic),
        "inverse_moments": inverse_moments, "all_prime_log_rows_zero": True,
        "max_abs_coefficient": max(map(abs, weights.values())),
        "sum_abs_coefficients": sum(map(abs, weights.values())),
        "nonzero_indices": len(weights), "support": [min(weights), max(weights)],
    }


def grid_lift(J: int, r: int, M: int, normalized_target: Q) -> tuple[Counter[int], list[dict[str, Any]], dict[str, Any]]:
    """Construct normalized_target times 2**nu by the R60 descending/CRT lift."""
    nu = r - 2 * J + v2(factorial(r))
    R, D = 2 * r + 5, odd_lcm(M)
    if D % normalized_target.denominator:
        raise ValueError("the normalized target is outside (1/D) Z")
    harmonic, weights, remaining = harmonic_table(M), Counter(), normalized_target
    trace: list[dict[str, Any]] = []
    for m, prime_value in prime_powers(M):
        if prime_value == 2 or m <= R:
            continue
        t = (m - 1) // 2 - r
        unit = correction_value(t, r, J) / (2 ** nu)
        if unit.numerator != 1:
            raise ArithmeticError("the R59 reduced numerator is not the expected 2-adic unit")
        digit = residue(m * remaining, prime_value) * pow(residue(m * unit, prime_value), -1, prime_value) % prime_value
        if digit:
            add_scaled(weights, correction_vector(t, r, J), digit)
            remaining -= digit * unit
        if residue(m * remaining, prime_value):
            raise ArithmeticError("descending prime-power clearing failed")
        trace.append({"stage": "descending_prime_power", "prime_power": m, "prime": prime_value,
                      "t": t, "normalized_column": unit, "digit": digit, "remaining_normalized": remaining})
    small = odd_lcm(R)
    if (small * remaining).denominator != 1:
        raise ArithmeticError("large prime-power clearing did not leave the R-small denominator")
    scaled = int(small * remaining)
    levels: dict[int, int] = {}
    for power, prime_value in prime_powers(R):
        if prime_value != 2:
            levels.setdefault(prime_value, power)

    def pure(power: int, digit: int, stage: str) -> None:
        nonlocal remaining
        multiplier = (R + power - 1) // power
        m = (multiplier + (multiplier % 2 == 0)) * power
        t = (m - 1) // 2 - r
        unit = correction_value(t, r, J) / (2 ** nu)
        if unit.numerator != 1 or unit.denominator % power:
            raise ArithmeticError("the selected CRT column does not realize 1/q")
        scale = unit.denominator // power
        if digit:
            add_scaled(weights, correction_vector(t, r, J), digit * scale)
            remaining -= Q(digit, power)
        trace.append({"stage": stage, "prime_power": power, "chosen_odd_multiple": m, "t": t,
                      "normalized_column": unit, "column_scale": scale, "digit": digit,
                      "remaining_normalized": remaining})

    for power in levels.values():
        digit = scaled * pow(small // power, -1, power) % power
        pure(power, digit, "small_prime_power_crt")
    if remaining.denominator != 1:
        raise ArithmeticError("CRT stages did not leave an integral normalized remainder")
    pure(1, int(remaining), "integral_closure")
    target = (2 ** nu) * normalized_target
    certificate = verify_vector(weights, harmonic, J, target, M, 0)
    certificate.update({"nu": nu, "R": R, "odd_lcm": D, "normalized_target": normalized_target,
                        "primitive_generator": Q(2 ** nu, D), "primitive_generator_v2": nu,
                        "target_is_in_exact_R60_grid": target * D / (2 ** nu) == int(target * D / (2 ** nu))})
    return weights, trace, certificate


def geometric_seed(h: int, J: int) -> list[int]:
    """R58 polynomial coefficients at indices 2**(h+i)."""
    polynomial = [1]
    for j in range(1, J + 1):
        next_polynomial = [0] * (len(polynomial) + 1)
        for index, coefficient in enumerate(polynomial):
            next_polynomial[index] -= coefficient
            next_polynomial[index + 1] += (2 ** j) * coefficient
        polynomial = next_polynomial
    C = sum(polynomial)
    slope = h * C + sum(index * coefficient for index, coefficient in enumerate(polynomial))
    result = [0] * (len(polynomial) + 1)
    for index, coefficient in enumerate(polynomial):
        result[index] += (C + slope) * coefficient
        result[index + 1] -= slope * coefficient
    return result


def check_parameters(raw: dict[str, Any]) -> tuple[int, int, int, int]:
    J, r, M = integer(raw.get("J"), "J"), integer(raw.get("r"), "r"), integer(raw.get("M"), "M")
    if J < 1 or r < 2 * J:
        raise ValueError("require J >= 1 and r >= 2J")
    R = 2 * r + 5
    if M < 3 * R or M % 2 == 0:
        raise ValueError("R60 requires odd M >= 3(2r+5)")
    return J, r, M, r - 2 * J + v2(factorial(r))


def certify_grid(raw: dict[str, Any]) -> dict[str, Any]:
    permitted = {"mode", "J", "r", "M", "grid_index", "expected"}
    if set(raw) - permitted:
        raise ValueError("unrecognized grid input field")
    J, r, M, nu = check_parameters(raw)
    grid_index = integer(raw.get("grid_index"), "grid_index")
    D = odd_lcm(M)
    _, trace, certificate = grid_lift(J, r, M, Q(grid_index, D))
    return {"mode": "grid", "J": J, "r": r, "M": M, "nu": nu, "odd_lcm": D,
            "grid_index": grid_index, "smallest_positive_generator": Q(2 ** nu, D),
            "certificate": certificate, "crt_trace": trace,
            "claim_scope": "Exact finite R60 correction-grid realization with zero endpoint, log rows, and inverse moments; no real remainder or irrationality claim."}


def certify_seed(raw: dict[str, Any]) -> dict[str, Any]:
    permitted = {"mode", "h", "J", "r", "odd_seed_multiplier", "integer_harmonic_index", "expected"}
    if set(raw) - permitted:
        raise ValueError("unrecognized seed input field")
    h = integer(raw.get("h"), "h")
    J, r = integer(raw.get("J"), "J"), integer(raw.get("r"), "r")
    multiple = integer(raw.get("odd_seed_multiplier"), "odd_seed_multiplier")
    integer_index = integer(raw.get("integer_harmonic_index"), "integer_harmonic_index")
    if h < 1 or J < 1 or r < 2 * J or multiple % 2 == 0:
        raise ValueError("require h,J >= 1, r >= 2J, and an odd seed multiplier")
    M = 2 ** (h + J + 1) - 1
    R, nu = 2 * r + 5, r - 2 * J + v2(factorial(r))
    if M < 3 * R or nu > 2 * h + 1:
        raise ValueError("the supplied r is not compatible with this R58 seed/R60 grid")
    harmonic = harmonic_table(M)
    coefficients = geometric_seed(h, J)
    seed = Counter({2 ** (h + index): multiple * coefficient for index, coefficient in enumerate(coefficients)})
    seed = Counter({index: coefficient for index, coefficient in seed.items() if coefficient})
    C = 1
    for j in range(1, J + 1):
        C *= 2 ** j - 1
    endpoint = C * C * multiple
    if sum(seed.values()) != endpoint:
        raise ArithmeticError("the R58 seed endpoint is wrong")
    seed_output = sum(coefficient * harmonic[index - 1] for index, coefficient in seed.items())
    D, target = odd_lcm(M), (2 ** nu) * integer_index
    normalized_correction = (target - seed_output) / (2 ** nu)
    if (normalized_correction * D).denominator != 1:
        raise ArithmeticError("the R58 harmonic output did not lie on the declared R60 grid")
    correction, trace, correction_certificate = grid_lift(J, r, M, normalized_correction)
    add_scaled(seed, correction, 1)
    final_certificate = verify_vector(seed, harmonic, J, target, M, endpoint)
    final_certificate.update({"expected_endpoint": endpoint, "expected_harmonic_output": target,
                              "numerator_v2_for_nonzero_integer_output": None if not target else v2(target)})
    return {"mode": "seed", "h": h, "J": J, "r": r, "M": M, "nu": nu,
            "odd_seed_multiplier": multiple, "integer_harmonic_index": integer_index,
            "C_squared": C * C, "seed_endpoint": endpoint, "seed_harmonic_output": seed_output,
            "seed_normalized_grid_index": seed_output * D / (2 ** nu),
            "correction_certificate": correction_certificate, "certificate": final_certificate,
            "crt_trace": trace,
            "claim_scope": "Exact finite R58 seed plus R60 arithmetic interface. It does not bound the corrected real remainder and does not prove gamma irrational."}


def certify_sharp_cutoff(raw: dict[str, Any]) -> dict[str, Any]:
    """Certify the finite R66 transition in the actual translated-column image."""
    permitted = {"mode", "M", "r", "expected"}
    if set(raw) - permitted:
        raise ValueError("unrecognized sharp_cutoff input field")
    M = integer(raw.get("M"), "M")
    if M < 101 or M % 2 == 0:
        raise ValueError("R66 sharp cutoff requires odd M >= 101")
    Q_power, lost_prime = sharp_cutoff(M)
    if 8 * Q_power + 16 > 3 * M:
        raise ValueError("R66 sharp-cutoff theorem requires 8Q+16 <= 3M")
    full = odd_lcm(M)
    before = translated_grid_denominator(M, Q_power - 1)
    at = translated_grid_denominator(M, Q_power)
    if before != full or at * lost_prime != full or at % Q_power == 0:
        raise ArithmeticError("the enumerated transition does not certify the R66 sharp cutoff")
    r_value = raw.get("r")
    selected: dict[str, Any] = {}
    if r_value is not None:
        r = integer(r_value, "r")
        selected_denominator = translated_grid_denominator(M, r)
        selected.update({
            "r": r,
            "grid_denominator": selected_denominator,
            "full_odd_grid": selected_denominator == full,
            "missing_from_full_grid": full // selected_denominator,
        })
        if r < Q_power and selected_denominator != full:
            raise ArithmeticError("a pre-cutoff translated image lost an odd denominator")
        if r >= Q_power and selected_denominator % Q_power == 0:
            raise ArithmeticError("a post-cutoff translated image retained the lost prime power")
    return {
        "mode": "sharp_cutoff",
        "M": M,
        "first_lost_power": Q_power,
        "first_lost_prime": lost_prime,
        "last_full_order": Q_power - 1,
        "full_odd_lcm": full,
        "denominator_at_last_full_order": before,
        "denominator_at_first_loss": at,
        "first_loss_factor": full // at,
        **selected,
        "claim_scope": "Exact finite R66 denominator transition for translated R59 columns. It records the rational correction image only. It supplies no corrected real-error bound, nonzero gamma form, or irrationality conclusion.",
    }


def certify(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError("input must be one JSON object")
    if raw.get("mode") == "grid":
        result = certify_grid(raw)
    elif raw.get("mode") == "seed":
        result = certify_seed(raw)
    elif raw.get("mode") == "sharp_cutoff":
        result = certify_sharp_cutoff(raw)
    else:
        raise ValueError("mode must be grid, seed, or sharp_cutoff")
    expected = raw.get("expected")
    result_text = as_text(result)
    if expected is not None:
        if not isinstance(expected, dict):
            raise ValueError("expected must be an object")
        for field, expected_value in expected.items():
            if result_text.get(field) != expected_value:
                raise ValueError(f"pinned field {field} did not reproduce")
    return result_text


def self_test() -> list[dict[str, Any]]:
    cases = [
        {"mode": "grid", "J": 1, "r": 2, "M": 31, "grid_index": 1},
        {"mode": "grid", "J": 2, "r": 4, "M": 127, "grid_index": -7},
        {"mode": "seed", "h": 4, "J": 1, "r": 2, "odd_seed_multiplier": 1, "integer_harmonic_index": 1},
        {"mode": "sharp_cutoff", "M": 239, "r": 81},
    ]
    return [certify(case) for case in cases]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--input", type=Path, help="exact JSON certificate input")
    modes.add_argument("--self-test", action="store_true", help="run small independent exact grid and seed checks")
    arguments = parser.parse_args()
    try:
        result = self_test() if arguments.self_test else certify(json.loads(arguments.input.read_text()))
        print(json.dumps(result, indent=2, sort_keys=True))
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, sort_keys=True), file=__import__("sys").stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
