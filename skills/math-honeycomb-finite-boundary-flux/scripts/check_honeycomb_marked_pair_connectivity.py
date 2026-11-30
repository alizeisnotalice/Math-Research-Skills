#!/usr/bin/env python3
"""Exactly enumerate the finite two-mark disk-matching connectivity selector.

This is the fully occupied matching skeleton of Lemma 3.1 in the cited
source, not an evaluator for its half-cylinder vacuum or polygon mass.
"""

import argparse
import json
from math import comb


def noncrossing_matchings(vertices):
    """Generate noncrossing perfect matchings of a linearly ordered tuple."""
    if not vertices:
        yield ()
        return
    first = vertices[0]
    # An odd number of vertices must be enclosed by the matching edge.
    for index in range(1, len(vertices), 2):
        partner = vertices[index]
        for inside in noncrossing_matchings(vertices[1:index]):
            for outside in noncrossing_matchings(vertices[index + 1:]):
                yield ((first, partner),) + inside + outside


def all_pairings(vertices):
    """Independent all-pairings generator, used only for the small audit."""
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for index in range(1, len(vertices)):
        partner = vertices[index]
        rest = vertices[1:index] + vertices[index + 1:]
        for tail in all_pairings(rest):
            yield ((first, partner),) + tail


def is_noncrossing(matching):
    edges = [tuple(sorted(edge)) for edge in matching]
    for index, (a, b) in enumerate(edges):
        for c, d in edges[index + 1:]:
            if (a < c < b < d) or (c < a < d < b):
                return False
    return True


def components(left, right):
    """Return components of the alternating union of two perfect matchings."""
    left_partner = dict(left)
    left_partner.update({b: a for a, b in left})
    right_partner = dict(right)
    right_partner.update({b: a for a, b in right})
    unseen = set(left_partner)
    output = []
    while unseen:
        root = min(unseen)
        stack = [root]
        component = set()
        while stack:
            vertex = stack.pop()
            if vertex in component:
                continue
            component.add(vertex)
            stack.extend((left_partner[vertex], right_partner[vertex]))
        unseen -= component
        output.append(sorted(component))
    return sorted(output, key=lambda group: (group[0], len(group)))


def catalan(half_slots):
    return comb(2 * half_slots, half_slots) // (half_slots + 1)


def verify(slots, marks, crosscheck):
    if slots < 2 or slots % 2:
        raise ValueError("slots must be an even integer at least 2")
    if len(marks) != 2 or marks[0] == marks[1] or any(mark < 0 or mark >= slots for mark in marks):
        raise ValueError("marks must be two distinct slot indices in range")
    vertices = tuple(range(slots))
    matchings = list(noncrossing_matchings(vertices))
    if crosscheck:
        independently_filtered = {
            tuple(sorted(tuple(sorted(edge)) for edge in matching))
            for matching in all_pairings(vertices)
            if is_noncrossing(matching)
        }
        generated = {tuple(sorted(matching)) for matching in matchings}
        if generated != independently_filtered or len(matchings) != catalan(slots // 2):
            raise AssertionError("independent noncrossing-matching audit failed")

    total = marked_same = selected = rejected_unmarked = rejected_marks = 0
    component_histogram = {}
    for left in matchings:
        for right in matchings:
            total += 1
            groups = components(left, right)
            number = len(groups)
            component_histogram[str(number)] = component_histogram.get(str(number), 0) + 1
            same = any(marks[0] in group and marks[1] in group for group in groups)
            if same:
                marked_same += 1
            else:
                rejected_marks += 1
            # Lemma 3.1: a non-marked loop has k^2+k^-2=0 at k=e^(3 pi i/4).
            if same and number == 1:
                selected += 1
            elif same:
                rejected_unmarked += 1

    return {
        "slots": slots,
        "marks": list(marks),
        "noncrossing_matchings_per_half": len(matchings),
        "Catalan_check": len(matchings) == catalan(slots // 2),
        "independent_all_pairings_check": crosscheck,
        "ordered_matching_pairs": total,
        "pairs_with_marks_in_one_component": marked_same,
        "selected_marked_single_loop_pairs": selected,
        "rejected_separate_mark_components": rejected_marks,
        "rejected_by_unmarked_zero_loop_factor": rejected_unmarked,
        "union_component_histogram": component_histogram,
        "selector": "same marked component and exactly one union component",
        "zero_loop_value": "k^2+k^-2=0 at k=exp(3*pi*i/4)",
        "source_scope": "fully occupied finite disk-matching skeleton only",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slots", type=int, default=6)
    parser.add_argument("--marks", type=int, nargs=2, default=(0, 3), metavar=("P", "P_PRIME"))
    parser.add_argument("--crosscheck", action="store_true", help="independently filter all pairings (safe through 10 slots)")
    args = parser.parse_args()
    if args.crosscheck and args.slots > 10:
        parser.error("--crosscheck is deliberately limited to at most 10 slots")
    try:
        print(json.dumps(verify(args.slots, tuple(args.marks), args.crosscheck), indent=2))
    except ValueError as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
