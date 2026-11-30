#!/usr/bin/env python3
"""Check finite weighted point–tag projection inputs with exact rational comparisons."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
import math
from pathlib import Path


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("rational values must be JSON numbers or fraction strings")
    return Fraction(value)


def nonconcentrated(mass, rho, eta, scale, exponent):
    common = math.lcm(eta.denominator, exponent.denominator)
    return mass**common <= rho**int(-eta*common) * scale**int(exponent*common)


def dyadic_scales(rho):
    side = rho
    while side < 1:
        yield side
        side *= 2
    yield Fraction(1)


def grid_failures(point_mass, slope_mass, rho, eta, d, s):
    failures = set()
    for slot in dyadic_scales(rho):
        point_cells = defaultdict(Fraction)
        slope_cells = defaultdict(Fraction)
        for (x, y), mass in point_mass.items():
            point_cells[(x//slot, y//slot)] += mass
        for slope, mass in slope_mass.items():
            slope_cells[slope//slot] += mass
        if not nonconcentrated(max(point_cells.values()), rho, eta, slot, d):
            failures.add(f"point_cell_nonconcentration@r={slot}")
        if not nonconcentrated(max(slope_cells.values()), rho, eta, slot, s):
            failures.add(f"slope_interval_nonconcentration@r={slot}")
    return failures


def squared_distance(p, q):
    return (p[0]-q[0])**2 + (p[1]-q[1])**2


def circle_candidates(points):
    for x, y in points:
        yield (x, y), Fraction()
    for a, b in combinations(points, 2):
        yield ((a[0]+b[0])/2, (a[1]+b[1])/2), squared_distance(a, b)/4
    for a, b, c in combinations(points, 3):
        x, y = b[0]-a[0], b[1]-a[1]
        u, v = c[0]-a[0], c[1]-a[1]
        det = 2 * (x*v-y*u)
        if not det:
            continue
        b2, c2 = x*x+y*y, u*u+v*v
        dx, dy = (b2*v-y*c2)/det, (x*c2-b2*u)/det
        yield (a[0]+dx, a[1]+dy), dx*dx+dy*dy


def all_window_failures(point_mass, slope_mass, rho, eta, d, s):
    failures = set()
    disks = {(center, max(radius2, rho*rho))
             for center, radius2 in circle_candidates(point_mass) if radius2 <= 1}
    for center, radius2 in sorted(disks):
        mass = sum((w for point, w in point_mass.items() if squared_distance(point, center) <= radius2),
                   Fraction())
        if not nonconcentrated(mass, rho, eta, radius2, d/2):
            failures.add(f"point_ball_nonconcentration@r_squared={radius2}")
    slopes = sorted(slope_mass)
    for i, left in enumerate(slopes):
        mass = Fraction()
        for right in slopes[i:]:
            if right-left > 1:
                break
            mass += slope_mass[right]
            width = max(rho, right-left)
            if not nonconcentrated(mass, rho, eta, width, s):
                failures.add(f"slope_interval_nonconcentration@length={width}")
    return failures


def read_edges(data, n, m):
    if data.get("complete_bipartite") is True:
        if "edges" in data:
            raise ValueError("supply either edges or complete_bipartite")
        return [(i,j) for i in range(n) for j in range(m)]
    edges = []
    for edge in data["edges"]:
        if not isinstance(edge, list) or len(edge) != 2:
            raise ValueError("each edge must be a point–tag pair")
        i, j = edge
        if type(i) is not int or type(j) is not int or not (0 <= i < n and 0 <= j < m):
            raise ValueError("edge_index")
        edges.append((i,j))
    if len(set(edges)) != len(edges):
        raise ValueError("duplicate point–tag edge")
    return edges


def parse(data):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    rho, d, s, eta, alpha = (rational(data[key]) for key in ("rho","d","s","eta","alpha"))
    if not (0 < rho < 1 and 0 < d <= 2 and 0 < s <= 1 and eta > 0 and alpha > 0):
        raise ValueError("parameter_range")
    points = [(rational(row["x"]),rational(row["y"]),rational(row["mass"])) for row in data["points"]]
    tags = [(rational(row["slope"]),rational(row["mass"])) for row in data["tags"]]
    if any(w < 0 for _,_,w in points) or any(w < 0 for _,w in tags):
        raise ValueError("point and tag masses must be nonnegative")
    if sum(w for _,_,w in points)!=1 or sum(w for _,w in tags)!=1:
        raise ValueError("populations_must_have_exact_total_mass_1")
    edges = read_edges(data, len(points),len(tags))
    return (rho,d,s,eta,alpha),points,tags,edges


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--all-balls", action="store_true",
                        help="check all finite disk and slope-interval candidates for radii or lengths in [rho,1]")
    parser.add_argument("--assume-rho-in-regime", action="store_true",
                        help="record the source bound conditionally on the theorem's smallness thresholds and Ren–Wang input")
    args=parser.parse_args()
    if args.assume_rho_in_regime and not args.all_balls:
        parser.error("--assume-rho-in-regime also needs --all-balls")
    try:
        data=json.loads(args.input.read_text(encoding="utf-8"),parse_float=str)
        (rho,d,s,eta,alpha),points,tags,edges=parse(data)
    except (OSError, KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        print(f"INPUT_STATUS=REJECT malformed_input={error}")
        return 2

    point_mass = defaultdict(Fraction)
    slope_mass = defaultdict(Fraction)
    for x,y,w in points:
        if w:
            point_mass[x,y] += w
    for a,w in tags:
        if w:
            slope_mass[a] += w
    if args.all_balls:
        failures=all_window_failures(point_mass, slope_mass, rho, eta, d, s)
    else:
        failures=grid_failures(point_mass, slope_mass, rho, eta, d, s)
    graph_mass=sum((points[i][2]*tags[j][1] for i,j in edges),Fraction())
    if graph_mass**eta.denominator < rho**eta.numerator:
        failures.add("graph_product_mass")
    bins=defaultdict(set)
    for i,j in edges:
        x,y,_=points[i]
        bins[j].add((y-tags[j][0]*x)//rho)
    count=max((len(b) for b in bins.values()),default=0)
    chi=min(Fraction(1),d,(d+s)/2)

    point_status="FAIL" if any(f.startswith("point_") for f in failures) else "PASS"
    slope_status="FAIL" if any(f.startswith("slope_") for f in failures) else "PASS"
    print("SOURCE_FRAGMENT=THEOREM_3_2_PP15_17")
    print(f"AUDIT_SCOPE={'all_closed_disk_and_interval_candidates' if args.all_balls else 'dyadic_cells_only'}")
    print(f"POINT_NONCONCENTRATION={point_status}")
    print(f"SLOPE_NONCONCENTRATION={slope_status}")
    print(f"GRAPH_PRODUCT_MASS={graph_mass} required_at_least=({rho})^({eta})")
    print(f"MAX_PROJECTION_BINS={count}")
    print(f"CHI=min(1,d,(d+s)/2)={chi}")
    if failures:
        print("INPUT_STATUS=REJECT "+",".join(sorted(failures)))
        return 1
    if args.assume_rho_in_regime:
        exponent = alpha-chi
        if count**exponent.denominator < rho**exponent.numerator:
            print("INPUT_STATUS=REJECT bounds_inconsistent_with_asserted_source_regime")
            return 1
        print("CONDITIONAL_SOURCE_CONCLUSION=only under source smallness thresholds and Ren–Wang input")
        print(f"SOURCE_BOUND=M_ge_rho^({exponent})")
    print("INPUT_STATUS=PASS")
    return 0


if __name__=="__main__":
    raise SystemExit(main())
