#!/usr/bin/env python3
"""Exact replay of selected algebra in Baravelli, arXiv:2611.00674v2.

This checks the printed coefficient formulae in (3), (5)--(6), the
Appendix-A energy polynomial, and the rational scalar inequalities used in
the last contradiction.  It intentionally does not claim to replay the
analytic Fourier argument or the full theorem.
"""

from sympy import Rational, Symbol, binomial, diff, expand


def coefficient_of_product(power, degree, x):
    """[y^degree] P(-y) (1-y)^(-power), with P as on source p. 4."""
    base = expand((1 + (x - 1) * y + (x - 1) * y**2 + y**3) ** 2)
    return expand(sum(base.coeff(y, j) * binomial(power + degree - j - 1, degree - j)
                      for j in range(min(6, degree) + 1)))


def main():
    global y
    y = Symbol("y")
    x = Symbol("x")
    t = x - 1

    # Source p. 5: A_k, B_5 and L_5 and the increment recurrences.
    B5 = coefficient_of_product(5, 2, x)
    L5 = coefficient_of_product(5, 3, x)
    assert expand(B5 - (14 * x + (t - 1) ** 2)) == 0
    assert expand(L5 - ((36 + 6 * t) * x + (t - 1) ** 2)) == 0
    for k in range(5, 13):
        assert expand(coefficient_of_product(k, 1, x) - (k + 2 * t)) == 0
        assert expand(coefficient_of_product(k + 1, 2, x)
                      - coefficient_of_product(k, 2, x)
                      - coefficient_of_product(k + 1, 1, x)) == 0
        assert expand(coefficient_of_product(k + 1, 3, x)
                      - coefficient_of_product(k, 3, x)
                      - coefficient_of_product(k + 1, 2, x)) == 0

    # Source p. 7: exact angular average before the elementary x >= 1 bound.
    h = Symbol("h")
    omega = 4 - h
    M = (h + x) * (h - x) ** 2 / 2
    assert expand(diff(M, h) + h * diff(M, h, 2) + 2 * x * (h + x)
                  - Rational(3, 2) * (3 * h**2 + x**2)) == 0
    four_E_integrand = expand(
        omega**2 * (Rational(65, 4) * M + 3 * h * x * (h + x))
        + 2 * omega * (omega - h) * M
        + Rational(3, 2) * omega**3 * (3 * h**2 + x**2)
    )
    angular_average = sum(four_E_integrand.coeff(h, j) * binomial(2 * j, j)
                          for j in range(6))
    assert expand(4 * angular_average - (211 * x**3 + 38 * x**2 - 107 * x + 542)) == 0

    # Source p. 5: exact endpoint and final scalar comparisons.
    lower_u = Rational(13, 5)
    upper_u = Rational(10, 1)
    assert lower_u + 26 / lower_u < 14
    assert upper_u + 26 / upper_u < 14
    u = Symbol("u")
    assert expand(36 - (10 * u + 26 / u) - (u - 1) * (26 / u - 10)) == 0

    print("PASS: exact pp. 5--7 coefficient, energy, and scalar identities")


if __name__ == "__main__":
    main()
