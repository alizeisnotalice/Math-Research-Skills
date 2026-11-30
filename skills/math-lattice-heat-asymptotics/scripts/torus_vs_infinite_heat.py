#!/usr/bin/env python3
"""Compare a periodic nearest-neighbour heat kernel with its Bessel images.

This is a high-precision numerical diagnostic, not an interval certificate.
The two full formulae agree exactly by Fourier aliasing; the finite image
box intentionally leaves a nonnegative tail.
"""

import argparse
import itertools
import json

import mpmath as mp


def _require(t, side, dimension, cutoff):
    if t <= 0:
        raise ValueError("time must be positive")
    if side < 2:
        raise ValueError("side must be an integer at least 2")
    if dimension < 1:
        raise ValueError("dimension must be positive")
    if cutoff < 0:
        raise ValueError("image cutoff must be nonnegative")


def periodic_spectral_return(t, side, dimension):
    """Exact finite Fourier formula, evaluated numerically at current precision."""
    total = mp.mpf("0")
    for q in itertools.product(range(side), repeat=dimension):
        energy = sum(1 - mp.cos(2 * mp.pi * a / side) for a in q)
        total += mp.exp(-2 * t * energy)
    return total / (side ** dimension)


def bessel_image_box(t, side, dimension, cutoff):
    """Image formula restricted to [-cutoff, cutoff]^dimension."""
    one_axis = [
        mp.besseli(abs(m) * side, 2 * t)
        for m in range(-cutoff, cutoff + 1)
    ]
    return mp.exp(-2 * dimension * t) * sum(
        mp.fprod(entry) for entry in itertools.product(one_axis, repeat=dimension)
    )


def compare(t, side, dimension, cutoff):
    _require(t, side, dimension, cutoff)
    spectral = periodic_spectral_return(t, side, dimension)
    images = bessel_image_box(t, side, dimension, cutoff)
    infinite = mp.exp(-2 * dimension * t) * mp.besseli(0, 2 * t) ** dimension
    return {
        "dimension": dimension,
        "image_cutoff": cutoff,
        "image_gap": mp.nstr(spectral - images, 30),
        "infinite_lattice_return": mp.nstr(infinite, 30),
        "periodic_minus_infinite": mp.nstr(spectral - infinite, 30),
        "side": side,
        "time": mp.nstr(t, 30),
        "torus_spectral_return": mp.nstr(spectral, 30),
        "truncated_bessel_images": mp.nstr(images, 30),
    }


def self_test():
    mp.mp.dps = 80
    # An exact finite Fourier reduction: a two-cycle has eigenvalues 0 and 4.
    t = mp.mpf("1.25")
    expected = (1 + mp.exp(-4 * t)) / 2
    if abs(periodic_spectral_return(t, 2, 1) - expected) > mp.mpf("1e-70"):
        raise AssertionError("two-site periodic spectrum check failed")
    # Independent representations converge for a genuinely multidimensional case.
    report = compare(t, 7, 3, 6)
    if mp.mpf(report["image_gap"]) < 0 or mp.mpf(report["image_gap"]) > mp.mpf("1e-55"):
        raise AssertionError("Bessel image comparison failed")
    for bad in [(0, 7, 3, 1), (1, 1, 3, 1), (1, 7, 0, 1), (1, 7, 3, -1)]:
        try:
            compare(*bad)
        except ValueError:
            continue
        raise AssertionError("invalid input was accepted")
    return {"status": "ok", "two_site_identity": "ok", "rejections": 4}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time", type=str, default="1.25")
    parser.add_argument("--side", type=int, default=7)
    parser.add_argument("--dimension", type=int, default=3)
    parser.add_argument("--image-cutoff", type=int, default=6)
    parser.add_argument("--precision", type=int, default=80)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.precision < 30:
        parser.error("precision must be at least 30 decimal digits")
    mp.mp.dps = args.precision
    try:
        answer = self_test() if args.self_test else compare(
            mp.mpf(args.time), args.side, args.dimension, args.image_cutoff
        )
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(answer, sort_keys=True))


if __name__ == "__main__":
    main()
