#!/usr/bin/env python3
"""Certify a supplied finite signed Poisson-to-binomial clock transfer.

The certificate is deliberately finite.  It does not turn the asymptotic
clock-comparison lemma into a rate, and it never searches for coefficients.
All input probabilities and coefficient bounds are rational; exp(-x) is
enclosed by range reduction and alternating Taylor sums using Fraction.
"""

import json
import math
import sys
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction
from pathlib import Path


def rat(value, name):
    if type(value) is int or isinstance(value, str):
        return Fraction(value)
    raise ValueError(f"{name} must be an exact integer or rational string")


def upper_decimal(value):
    with localcontext() as context:
        context.prec = 36
        context.rounding = ROUND_CEILING
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def exp_neg_interval(x, even_order):
    """Return rational lower and upper bounds for exp(-x), x >= 0."""
    if x < 0:
        raise ValueError("Poisson means must be nonnegative")
    if x == 0:
        return Fraction(1), Fraction(1)
    reduction = 0
    reduced = x
    while reduced > Fraction(1, 2):
        reduced /= 2
        reduction += 1
    factorial = 1
    term = Fraction(1)
    upper = term
    lower = None
    for index in range(1, even_order + 2):
        factorial *= index
        term = (-reduced) ** index / factorial
        if index <= even_order:
            upper += term
        if index == even_order + 1:
            lower = upper + term
    assert lower is not None
    power = 2 ** reduction
    return lower ** power, upper ** power


def scaled_interval(coefficient, lower, upper):
    if coefficient >= 0:
        return coefficient * lower, coefficient * upper
    return coefficient * upper, coefficient * lower


def poisson_intervals(mean, cutoff, even_order):
    lower_exp, upper_exp = exp_neg_interval(mean, even_order)
    lower, upper = [], []
    for index in range(cutoff + 1):
        scale = mean ** index / math.factorial(index)
        lower.append(lower_exp * scale)
        upper.append(upper_exp * scale)
    tail_upper = max(Fraction(0), Fraction(1) - sum(lower))
    return lower, upper, tail_upper


def main(path):
    data = json.loads(Path(path).read_text())
    trials = data["trials"]
    if type(trials) is not int or trials < 1:
        raise ValueError("trials must be a positive integer")
    q = rat(data["success_probability"], "success_probability")
    if not Fraction(0) < q < Fraction(1):
        raise ValueError("success_probability must lie strictly between zero and one")
    bound = rat(data["array_bound"], "array_bound")
    if bound < 0:
        raise ValueError("array_bound must be nonnegative")
    cutoff = data.get("cutoff", trials + 40)
    if type(cutoff) is not int or cutoff < trials:
        raise ValueError("cutoff must be an integer at least trials")
    even_order = data.get("series_even_order", 48)
    if type(even_order) is not int or even_order < 2 or even_order % 2:
        raise ValueError("series_even_order must be a positive even integer")
    terms = data["poisson_terms"]
    if not isinstance(terms, list) or not terms:
        raise ValueError("poisson_terms must be a nonempty list")
    coefficients = [rat(term["coefficient"], "coefficient") for term in terms]
    means = [rat(term["mean"], "mean") for term in terms]
    if any(mean < 0 for mean in means):
        raise ValueError("Poisson means must be nonnegative")
    average_bounds = [rat(value, "source_average_bound") for value in data["source_average_bounds"]]
    if len(average_bounds) != len(terms) or any(value < 0 for value in average_bounds):
        raise ValueError("source_average_bounds must be a nonnegative bound for every term")

    poisson = [poisson_intervals(mean, cutoff, even_order) for mean in means]
    l1_upper = Fraction(0)
    for index in range(cutoff + 1):
        mixture_lower = sum(
            scaled_interval(coefficient, values[0][index], values[1][index])[0]
            for coefficient, values in zip(coefficients, poisson)
        )
        mixture_upper = sum(
            scaled_interval(coefficient, values[0][index], values[1][index])[1]
            for coefficient, values in zip(coefficients, poisson)
        )
        binomial = (
            Fraction(math.comb(trials, index)) * q ** index * (1 - q) ** (trials - index)
            if index <= trials else Fraction(0)
        )
        diff_lower = binomial - mixture_upper
        diff_upper = binomial - mixture_lower
        l1_upper += max(abs(diff_lower), abs(diff_upper))
    l1_upper += sum(abs(coefficient) * values[2] for coefficient, values in zip(coefficients, poisson))
    average_part = sum(abs(coefficient) * error for coefficient, error in zip(coefficients, average_bounds))
    transfer_upper = bound * l1_upper + average_part
    result = {
        "accepted": True,
        "array_bound": str(bound),
        "certified_l1_residual_upper": upper_decimal(l1_upper),
        "certified_transfer_upper": upper_decimal(transfer_upper),
        "cutoff": cutoff,
        "input": str(path),
        "poisson_term_count": len(terms),
        "source": "d99d391c Lemma 2.3, physical p. 10 and Appendix I, pp. 154-156",
        "scope": "Finite supplied-mixture inequality only; it needs a bound on each listed Poisson average and supplies neither the source asymptotic premise nor a mixing estimate.",
    }
    target = data.get("target_upper_bound")
    if target is not None:
        target = rat(target, "target_upper_bound")
        result["target_upper_bound"] = str(target)
        result["target_met"] = transfer_upper <= target
        if transfer_upper > target:
            result["accepted"] = False
            result["reason"] = "the rigorously enclosed transfer bound exceeds target_upper_bound"
            print(json.dumps(result, indent=2, sort_keys=True))
            raise SystemExit(2)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: certify_shifted_poisson_clock.py INPUT.json")
    try:
        main(sys.argv[1])
    except (OSError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        raise SystemExit(f"rejected: {error}") from None
