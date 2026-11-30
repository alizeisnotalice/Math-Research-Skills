#!/usr/bin/env python3
"""Certify the finite slit identity on a six-tile honeycomb disk exactly.

This deliberately checks only the smallest disk whose dual honeycomb graph is
a six-cycle.  It is a finite audit of the local slit identity, not an
implementation of the polygon-nest construction in arbitrary domains.
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

from check_honeycomb_boundary_flux import (coefficient_sum, edge_key, read_domain,
                                           walk_terms)


EXPECTED_FLUX = (Fraction(-3, 2), Fraction(0), Fraction(5, 2), Fraction(0),
                 Fraction(0), Fraction(0), Fraction(-5, 2), Fraction(0))


def dual_is_six_cycle(faces, incidences):
    neighbors = {index: set() for index in range(len(faces))}
    for mates in incidences.values():
        if len(mates) == 2:
            left, right = mates
            neighbors[left[0]].add(right[0])
            neighbors[right[0]].add(left[0])
    return len(faces) == 6 and all(len(neighbors[index]) == 2 for index in neighbors)


def verify(payload):
    faces, incidences, _entry, convex = read_domain(payload)
    raw_edge = payload.get("marked_internal_edge")
    if not isinstance(raw_edge, list) or len(raw_edge) != 2:
        raise ValueError("the slit audit requires marked_internal_edge")
    if not convex or not dual_is_six_cycle(faces, incidences):
        raise ValueError("the slit audit is scoped to a convex six-tile dual cycle")
    edge = edge_key(tuple(raw_edge[0]), tuple(raw_edge[1]))
    if len(incidences.get(edge, ())) != 2:
        raise ValueError("marked_internal_edge must be shared by two tiles")

    total = [Fraction(0)] * 8
    boundary_sources = 0
    for mates in incidences.values():
        if len(mates) != 1:
            continue
        boundary_sources += 1
        entry = mates[0]
        _exits, _collisions, visiting = walk_terms(faces, incidences, entry, edge)
        flux = coefficient_sum(visiting)
        for index, value in enumerate(flux):
            total[index] += value
    total = tuple(total)

    # In this disk the only dual polygon is the six-cycle.  It crosses the
    # marked edge, so Z_e=1 (the empty avoiding configuration) and L_e=rho^6.
    # With s=sqrt(2), rho^2=(2+s)^(-1)=1-s/2 and
    # 2+s*rho^6 = -3/2+5s/2.  The real part of EXPECTED_FLUX at z=e^(i*pi/8)
    # is the same expression because Re(z^2)=s/2 and Re(z^6)=-s/2.
    result = {
        "scope": "convex six-tile disk with one marked internal honeycomb edge",
        "boundary_sources": boundary_sources,
        "signed_visit_flux_coefficients": [str(value) for value in total],
        "expected_coefficients": [str(value) for value in EXPECTED_FLUX],
        "Z_e": "1",
        "L_e": "rho^6",
        "T_e": "-3/2 + (5/2)*sqrt(2)",
        "2_Z_e_plus_sqrt2_L_e": "-3/2 + (5/2)*sqrt(2)",
        "slit_identity_verified": total == EXPECTED_FLUX,
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = verify(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return 0 if result["slit_identity_verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
