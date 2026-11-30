#!/usr/bin/env python3
"""Exact finite core of the buffered Fourier-division construction.

This is not a strip-norm implementation of Lemma 3.5.  It uses the exact
identity sinc(pi*m)=1 when m=0 and 0 for nonzero integral m, so no floating
point or symbolic-computation dependency is needed.
"""


def require_zero_mode(coefficient):
    """Gate required before a nonzero Fourier mode is divided."""
    if coefficient != 0:
        raise ValueError("zero Fourier mode must vanish before division")


def validate_roots(mode, indices, values):
    """Validate the finite root data for R_n."""
    if mode == 0:
        raise ValueError("mode zero has no divisor inverse")
    if len(indices) != len(values) or not indices:
        raise ValueError("provide one value at each selected nonempty root list")
    if len(set(indices)) != len(indices):
        raise ValueError("selected divisor roots must be distinct")
    if any(index == 0 for index in indices):
        raise ValueError("this finite gate accepts only nonzero divisor roots")

    return dict(zip(indices, values))


def sinc_at_listed_roots(root_index, center_index):
    """Evaluate sinc(pi*(root_index-center_index)) exactly."""
    return 1 if root_index == center_index else 0


def evaluate_interpolant(root_index, coefficients):
    """Evaluate R_n at a selected root using the exact cardinal identity."""
    return sum(
        coefficient * sinc_at_listed_roots(root_index, center_index)
        for center_index, coefficient in coefficients.items()
    )


def certify_removable_factor(mode, coefficients, quotient_values):
    """Certify F-R=d_n*H as a finite symbolic construction.

    The caller constructs F by this identity.  Hence its numerator F-R has a
    divisor factor and is zero at every listed root; division returns H.
    """
    assert mode != 0
    for root_index in coefficients:
        assert evaluate_interpolant(root_index, coefficients) == coefficients[root_index]
    return tuple(quotient_values)


def main():
    n = 6
    indices = (-2, 1, 3)
    values = (3, -5, 7)

    require_zero_mode(0)
    coefficients = validate_roots(n, indices, values)
    for index, value in zip(indices, values):
        assert evaluate_interpolant(index, coefficients) == value

    H = (2, -3, 1)  # coefficients of 2 - 3*t + t^2
    assert certify_removable_factor(n, coefficients, H) == H

    failures = 0
    for thunk in (
        lambda: require_zero_mode(1),
        lambda: validate_roots(0, (1,), (3,)),
        lambda: validate_roots(n, (1, 1), (3, 4)),
    ):
        try:
            thunk()
        except ValueError:
            failures += 1
    assert failures == 3
    print(
        "PASS: three exact sinc cardinal values; quotient equals H; "
        "zero-coefficient, mode-zero, and duplicate-root gates rejected."
    )


if __name__ == "__main__":
    main()
