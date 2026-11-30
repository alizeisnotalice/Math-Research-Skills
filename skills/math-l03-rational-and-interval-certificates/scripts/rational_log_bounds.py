"""Closed rational bounds for logarithms by the atanh series."""

from fractions import Fraction


def log_unit_bounds(value: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Enclose the natural logarithm for 1 <= value <= 2."""
    if not isinstance(value, (int, Fraction)) or isinstance(value, bool) or not 1 <= value <= 2:
        raise ValueError("value must be a rational in [1,2]")
    if type(terms) is not int or terms < 1:
        raise ValueError("terms must be a positive integer")
    value = Fraction(value)
    t = (value - 1) / (value + 1)
    square = t * t
    power = t
    total = Fraction()
    for index in range(terms):
        total += power / (2 * index + 1)
        power *= square
    tail = power / ((2 * terms + 1) * (1 - square))
    return 2 * total, 2 * (total + tail)


def integer_log_bounds(value: int, terms: int, log_two) -> tuple[Fraction, Fraction]:
    """Enclose a positive integer's logarithm using supplied bounds for ln(2)."""
    if type(value) is not int or value <= 0:
        raise ValueError("value must be a positive integer")
    exponent = value.bit_length() - 1
    lower, upper = log_unit_bounds(Fraction(value, 1 << exponent), terms)
    return lower + exponent * log_two[0], upper + exponent * log_two[1]


def log2_bounds(value: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Enclose the base-two logarithm of a positive rational."""
    if not isinstance(value, (int, Fraction)) or isinstance(value, bool) or value <= 0:
        raise ValueError("value must be a positive rational")
    if type(terms) is not int or terms < 1:
        raise ValueError("terms must be a positive integer")
    value = Fraction(value)
    reciprocal = value < 1
    if reciprocal:
        value = 1 / value
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    part = value / (1 << exponent)
    if part < 1:
        part *= 2
        exponent -= 1
    if part == 1:
        exact = Fraction(-exponent if reciprocal else exponent)
        return exact, exact
    lower, upper = log_unit_bounds(part, terms)
    two_lower, two_upper = log_unit_bounds(Fraction(2), terms)
    lower = exponent + lower / two_upper
    upper = exponent + upper / two_lower
    return (-upper, -lower) if reciprocal else (lower, upper)
