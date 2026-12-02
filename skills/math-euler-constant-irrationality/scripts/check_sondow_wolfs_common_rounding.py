#!/usr/bin/env python3
"""Certify finite common-scale Sondow/Wolfs nearest-integer data exactly.

This checker implements the R133 finite certificate, not its missing
infinite nonvanishing step.  Sondow's logarithm is enclosed by the installed
rational-log routine; the Wolfs reference is an exact rational finite sum.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
import importlib.util
import json
from math import comb, floor, gcd, isqrt, lcm
from pathlib import Path
import sys
from typing import Any


Q = Fraction
MODE = "sondow_wolfs_common_rounding"
METHOD = "r133_common_scale_nearest_integer_v1"


def load_sibling(filename: str, module_name: str) -> Any:
    location = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(module_name, location)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_wolfs() -> Any:
    location = (Path(__file__).resolve().parents[2] / "math-gamma-multiple-laguerre-approximants"
                / "scripts" / "check_wolfs_power_determinant.py")
    spec = importlib.util.spec_from_file_location("wolfs_exact_finite_sum", location)
    if spec is None or spec.loader is None:
        raise ImportError("cannot load the installed Wolfs finite-sum routine")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def factors(value: int) -> list[int]:
    answer: list[int] = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            while value % divisor == 0:
                answer.append(divisor)
                value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        answer.append(value)
    return answer


@cache
def harmonic(index: int) -> Q:
    return sum((Q(1, term) for term in range(1, index + 1)), Q())


@cache
def sondow_terms(n: int) -> tuple[int, int, int, dict[int, int]]:
    """Return d_(2n), B_n, M_n and the prime exponents of log S_n."""
    d = lcm(*range(1, 2 * n + 1))
    scale = d * comb(2 * n, n)
    m = d * sum((comb(n, index) ** 2 * harmonic(n + index) for index in range(n + 1)), Q())
    if m.denominator != 1:
        raise ArithmeticError("Sondow M_n was not integral")
    exponents: Counter[int] = Counter()
    for k in range(1, n + 1):
        exponent = 2 * d * sum(
            (comb(n, index) ** 2 * (harmonic(n - index) - harmonic(index))
             for index in range(min(k - 1, n - k) + 1)), Q())
        if exponent.denominator != 1 or exponent < 0:
            raise ArithmeticError("Sondow log exponent was not a nonnegative integer")
        for prime in factors(n + k):
            exponents[prime] += exponent.numerator
    return d, scale, m.numerator, dict(exponents)


def nearest_unique(lower: Q, upper: Q, label: str) -> int:
    """Nearest integer only when the closed rational enclosure avoids halves."""
    if lower > upper:
        raise ValueError(f"{label} interval endpoints are reversed")
    value = floor(lower + Q(1, 2))
    if not value - Q(1, 2) < lower or not upper < value + Q(1, 2):
        raise ArithmeticError(f"{label} meets a half-integer; nearest integer is not uniquely certified")
    return value


def nearest_rational(value: Q, label: str) -> int:
    doubled = 2 * value
    if doubled.denominator == 1 and doubled.numerator % 2:
        raise ArithmeticError(f"{label} is exactly half-integral; nearest integer is ambiguous")
    return floor(value + Q(1, 2))


def ceil_four_thirds(n: int) -> int:
    target = n ** 4
    root = isqrt(target)
    while root ** 3 < target:
        root += 1
    while (root - 1) ** 3 >= target:
        root -= 1
    return root


def is_prime(value: int) -> bool:
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def parse(raw: Any) -> tuple[int, int, int, int, int, int, dict[str, Any]]:
    allowed = {"mode", "method", "max_degree", "log_bits", "gamma_power", "gamma_terms", "gamma_log_terms", "prime_square", "expected"}
    if not isinstance(raw, dict) or set(raw) - allowed:
        raise ValueError("input may contain only common-rounding certificate fields")
    if raw.get("mode") != MODE or raw.get("method") != METHOD:
        raise ValueError(f"mode/method must be {MODE}/{METHOD}")
    n = raw.get("max_degree")
    bits = raw.get("log_bits", 384)
    power = raw.get("gamma_power", 9)
    if type(power) is not int or not 8 <= power <= 10:
        raise ValueError("gamma_power must be an integer from 8 to 10")
    terms = raw.get("gamma_terms", 4 * (1 << power))
    log_terms = raw.get("gamma_log_terms", 1024)
    p = raw.get("prime_square")
    if any(type(value) is not int for value in (n, bits, power, terms, log_terms, p)):
        raise ValueError("all numeric certificate fields must be integers")
    if not 2 <= n <= 32 or bits < 192 or terms < (1 << power) - 1 or log_terms < 1:
        raise ValueError("require 2 <= max_degree <= 32, log_bits >= 192, and a valid finite Poisson enclosure")
    if not is_prime(p) or p % 2 == 0 or (p + 1) // 2 > n:
        raise ValueError("prime_square must be an eligible odd prime with (p+1)/2 <= max_degree")
    expected = raw.get("expected", {})
    if not isinstance(expected, dict):
        raise ValueError("expected must be an object")
    return n, bits, power, terms, log_terms, p, expected


def certificate(raw: Any) -> dict[str, Any]:
    maximum, bits, gamma_power, gamma_terms, gamma_log_terms, selected_prime, expected = parse(raw)
    log_tool = load_sibling("check_sondow_adjacent_short_shift.py", "sondow_exact_log")
    poisson = load_sibling("poisson_harmonic_interval.py", "poisson_gamma_interval")
    wolfs = load_wolfs()
    gamma_lower, gamma_upper = poisson.gamma_interval(gamma_power, gamma_terms, gamma_log_terms)

    rows: list[dict[str, Any]] = []
    prime_row: dict[str, Any] | None = None
    previous: tuple[int, Q, Q, int, int] | None = None
    agreement = nonzero_sondow = 0
    for n in range(1, maximum + 1):
        d, scale, m, exponents = sondow_terms(n)
        lower = upper = Q(m)
        for prime, coefficient in exponents.items():
            log_lower, log_upper = log_tool.log_interval(prime, bits)
            lower -= coefficient * log_upper
            upper -= coefficient * log_lower
        sondow_integer = nearest_unique(lower, upper, f"Sondow n={n}")
        wolfs_index = ceil_four_thirds(n)
        wolfs_integer = nearest_rational(scale * wolfs.wolfs_ratio(wolfs_index), f"Wolfs n={n}")
        gamma_integer = nearest_unique(scale * gamma_lower, scale * gamma_upper, f"gamma n={n}")
        agreement += int(sondow_integer == wolfs_integer == gamma_integer)

        prime = 2 * n - 1
        if prime == selected_prime:
            if scale % (prime * prime) or scale % (prime ** 3) == 0:
                raise ArithmeticError("eligible prime did not have exactly two scale factors")
            if (m - (d // prime) * (n * n + 1)) % prime:
                raise ArithmeticError("Sondow first-order prime congruence failed")
            prime_row = {
                "p": prime,
                "n": n,
                "p_squared": prime * prime,
                "scale_has_exact_p_adic_order_two": True,
                "sondow_residue": sondow_integer % (prime * prime),
                "wolfs_residue": wolfs_integer % (prime * prime),
                "gamma_rounding_residue": gamma_integer % (prime * prime),
                "both_route_residues_nonzero": bool(sondow_integer % (prime * prime) and wolfs_integer % (prime * prime)),
            }
        if previous is not None:
            old_scale, old_lower, old_upper, old_sondow, old_wolfs = previous
            common = gcd(old_scale, scale)
            u, v = scale // common, old_scale // common
            gap_lower = v * lower - u * old_upper
            gap_upper = v * upper - u * old_lower
            if not Q() < gap_lower <= gap_upper:
                raise ArithmeticError(f"unrounded adjacent logarithmic gap was not strictly positive at {n - 1},{n}")
            js, jw = u * old_sondow - v * sondow_integer, u * old_wolfs - v * wolfs_integer
            nonzero_sondow += int(js != 0)
            rows.append({"left": n - 1, "right": n, "u": str(u), "v": str(v),
                         "sondow_defect": str(js), "wolfs_defect": str(jw),
                         "unrounded_log_gap_strictly_positive": True,
                         "same_right_integer": sondow_integer == wolfs_integer})
        previous = scale, lower, upper, sondow_integer, wolfs_integer
    if prime_row is None:
        raise ArithmeticError("requested eligible prime was not reached")
    result: dict[str, Any] = {
        "status": "finite_common_scale_rounding_certified",
        "construction": "B_n=d_(2n)*binom(2n,n); Sondow log interval; exact Wolfs--Van Assche rational at ceil(n^(4/3))",
        "max_degree": maximum,
        "log_bits": bits,
        "gamma_enclosure": {"method": "installed_poisson_harmonic_interval", "power": gamma_power, "terms": gamma_terms, "log_terms": gamma_log_terms},
        "triple_rounding_agreements": agreement,
        "adjacent_positive_logarithmic_gaps": len(rows),
        "nonzero_sondow_defects": nonzero_sondow,
        "selected_prime_square": prime_row,
        "last_adjacent_row": rows[-1],
        "scope": "Finite exact certificate only. A nonzero listed defect or prime-square residue does not prove gamma irrational. On either route infinitely many nonzero adjacent defects are equivalent to irrationality. Infinitely many nonzero eligible prime-square residues give a sufficient condition. The positive unrounded logarithmic gap alone leaves both infinite tests open.",
        "irrationality_claim": False,
    }
    allowed_expected = {"triple_rounding_agreements", "nonzero_sondow_defects", "selected_prime_square", "last_adjacent_row"}
    if set(expected) - allowed_expected:
        raise ValueError("expected contains an unsupported assertion")
    for key, value in expected.items():
        if result[key] != value:
            raise ValueError(f"expected {key}={value!r}, observed {result[key]!r}")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    arguments = parser.parse_args()
    try:
        print(json.dumps(certificate(json.loads(arguments.input.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ArithmeticError, OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
