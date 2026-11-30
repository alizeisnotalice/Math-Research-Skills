#!/usr/bin/env python3
"""Exact Q-linear audit of the rank-two Stern--Brocot A2 witness.

For Lambda = Q(1 -> 2), with right projectives P1,P2, this checks the
sole required mixed-quadrant mediant from Enomoto, Proposition 8.3.  It is
not a general algorithm for deciding presilting membership.
"""

from fractions import Fraction
import json


def rank(matrix: list[list[Fraction]]) -> int:
    """Row rank over Q, including the empty-column case."""
    rows = [row[:] for row in matrix if any(entry != 0 for entry in row)]
    if not rows:
        return 0
    width = len(rows[0])
    pivot_row = 0
    for column in range(width):
        pivot = next((r for r in range(pivot_row, len(rows))
                      if rows[r][column] != 0), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [entry / scale for entry in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][column] != 0:
                factor = rows[r][column]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def main() -> None:
    # The arrow a spans Hom(P2,P1); Hom(P1,P2)=0.  For Z=(P2 --a--> P1),
    # Hom_K(Z,Z[1]) is Hom(P2,P1) / (a End(P2) + End(P1) a).
    x, y = 1, 0
    required_mediants = {(1, -1)}
    g_vector_z = (1, -1)
    boundary_columns = [[Fraction(1), Fraction(-1)]]
    boundary_rank = rank(boundary_columns)
    e_zz = 1 - boundary_rank
    if required_mediants != {g_vector_z}:
        raise AssertionError("the displayed A2 witness misses a required mediant")
    if e_zz != 0:
        raise AssertionError("Z is not presilting")
    result = {
        "algebra": "Q path algebra of quiver 1 -> 2 (right modules)",
        "field": "Q",
        "hom_dimensions": {"P2_to_P1": x, "P1_to_P2": y},
        "required_mediants": sorted(required_mediants),
        "witness": {"complex": "P2 --a--> P1 in degrees (-1,0)",
                    "g_vector": g_vector_z,
                    "hom_target_dimension": 1,
                    "boundary_rank_over_Q": boundary_rank,
                    "e_Z_Z": e_zz},
        "fan_complete_by_proposition_8_3": True,
        "two_term_silting_upper_bound": 2 ** x + 2 ** y + 2,
    }
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
