#!/usr/bin/env python3
"""Check a finite symmetric or uniform-cube directional mass witness."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from enclose_ball_far_direction_budget import positive_int, rational, show, vector


def squared_distance(point: tuple[Q, ...], center: tuple[Q, ...]) -> Q:
    return sum(((a-b)**2 for a,b in zip(point,center,strict=True)),Q())


def dot(left: tuple[Q, ...], right: tuple[Q, ...]) -> Q:
    return sum((x*y for x,y in zip(left,right,strict=True)),Q())


def parse_atoms(raw, dimension):
    if not isinstance(raw,list) or not raw:
        raise ValueError("atoms must be a nonempty list")
    atoms = defaultdict(Q)
    for atom in raw:
        if not isinstance(atom,dict) or set(atom)!={"point","mass"}:
            raise ValueError("each atom must have point and mass")
        point = vector(atom["point"],dimension,"atom point")
        mass = rational(atom["mass"],"atom mass")
        if mass <= 0:
            raise ValueError("every atom needs positive mass")
        atoms[point] += mass
    return atoms


def cube_dimension(raw_edges, dimension, atoms, center):
    if not isinstance(raw_edges,list) or not 1 <= len(raw_edges) <= dimension:
        raise ValueError("provide one edge vector per cube dimension")
    edges = [vector(e,dimension,"cube edge vector") for e in raw_edges]
    side_squared = dot(edges[0],edges[0])
    orthogonal = all(dot(edge,other)==0 for i,edge in enumerate(edges) for other in edges[:i])
    if side_squared <= 0 or any(dot(e,e)!=side_squared for e in edges) or not orthogonal:
        raise ValueError("cube edges must be nonzero, pairwise orthogonal and equal in length")
    if len(atoms)!=1<<len(edges) or len(set(atoms.values()))!=1:
        raise ValueError("uniform cube mode requires every vertex with the same mass")
    for point in atoms:
        delta = tuple(x-y for x,y in zip(point,center,strict=True))
        coords = [dot(delta,e)/side_squared for e in edges]
        if any(abs(u)!=Q(1,2) for u in coords):
            raise ValueError("an atom has a nonvertex cube coordinate")
        expanded = tuple(sum((u*e[j] for u,e in zip(coords,edges,strict=True)),Q()) for j in range(dimension))
        if expanded!=delta:
            raise ValueError("an atom has a component outside the cube span")
    return len(edges)


def certify(data):
    if not isinstance(data,dict):
        raise ValueError("input must be an object")
    mode=data.get("mode")
    required={"mode","dimension","query_center","core_center","radius_squared","threshold_scaled","atoms"}
    allowed=required|({"edges"} if mode=="uniform_cube" else set())
    if set(data)!=allowed or mode not in {"central_symmetry","uniform_cube"}:
        raise ValueError("input fields must match the chosen mode")
    n=positive_int(data["dimension"],"dimension")
    query=vector(data["query_center"],n,"query_center")
    center=vector(data["core_center"],n,"core_center")
    radius_squared=rational(data["radius_squared"],"radius_squared")
    tau=rational(data["threshold_scaled"],"threshold_scaled")
    if radius_squared<=0 or tau<=0:
        raise ValueError("radius_squared and threshold_scaled must be positive")
    atoms=parse_atoms(data["atoms"],n)
    if any(squared_distance(p,query)>radius_squared for p in atoms):
        raise ValueError("some mass lies outside the closed query ball")
    mass=sum(atoms.values(),Q())
    if mass**2<=tau**2*radius_squared**n:
        raise ValueError("the witness fails the strict scaled mass threshold")
    rho_squared=max(squared_distance(point,center) for point in atoms)
    if mode=="central_symmetry":
        for point,weight in atoms.items():
            reflected=tuple(2*c-x for x,c in zip(point,center,strict=True))
            if atoms.get(reflected)!=weight:
                raise ValueError("reflected positions and masses must agree")
        if 2*rho_squared>radius_squared:
            raise ValueError("central symmetry branch requires 2*rho_squared <= radius_squared")
        delta=Q(1) if rho_squared==0 else Q(1,2)
        d=None
    else:
        d=cube_dimension(data["edges"],n,atoms,center)
        positive_part=max(Q(),2*rho_squared-radius_squared)
        if positive_part**2*d>rho_squared**2:
            raise ValueError("uniform cube branch fails the directional radius inequality")
        delta=Q(3,32)
    return show({
        "status":"certified",
        "mode":mode,
        "mass":mass,
        "ambient_dimension":n,
        "cube_dimension":d,
        "support_radius_squared":rho_squared,
        "query_radius_squared":radius_squared,
        "directional_mass_fraction":delta,
        "weak_type_ratio_upper_for_qualified_witness_union":1/delta,
    })


def from_path(path: Path):
    return certify(json.loads(path.read_text()))


def self_test():
    examples=Path(__file__).resolve().parents[1]/"examples"
    sym=from_path(examples/"ball-directional-core-symmetric.json")
    cube=from_path(examples/"ball-directional-core-cube.json")
    try:
        from_path(examples/"ball-directional-core-rejected.json")
    except ValueError as error:
        rejected="reflected positions" in str(error)
    else:
        rejected=False
    ok=(sym["weak_type_ratio_upper_for_qualified_witness_union"]=="2"
        and cube["weak_type_ratio_upper_for_qualified_witness_union"]=="32/3"
        and 2*Q(cube["support_radius_squared"])>Q(cube["query_radius_squared"])
        and rejected)
    return {"status":"self-test","all_checks_passed":ok,"symmetry_bound":"2","cube_bound":"32/3"}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    flags=parser.add_mutually_exclusive_group(required=True)
    flags.add_argument("--input",type=Path)
    flags.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    try:
        result=self_test() if args.self_test else from_path(args.input)
    except (OSError,ValueError,ArithmeticError) as error:
        print(json.dumps({"status":"rejected","reason":str(error)}),file=sys.stderr)
        return 2
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if not args.self_test or result["all_checks_passed"] else 1


if __name__=="__main__":
    raise SystemExit(main())
