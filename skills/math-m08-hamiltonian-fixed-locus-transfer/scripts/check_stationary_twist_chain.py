#!/usr/bin/env python3
"""Exact finite ledger for a fixed-endpoint stationary twist chain.

The input is JSON with rational strings.  ``turns`` is theta/(2*pi), so the
source endpoint condition theta_q=theta_0+2*pi*ell becomes
turns[q]=turns[0]+winding.  ``s1[j]`` and ``s2[j]`` are the two endpoint
derivatives S_1(theta_j,theta_{j+1}) and S_2(theta_j,theta_{j+1}), expressed
in one common momentum unit.  This program verifies only finite identities.
It cannot establish the invariant-graph hypothesis used in Lemma 2.3.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


POSITIVE = {
    "turns": ["0", "1/10", "1/4", "1"],
    "kappa_turns": "4/5",
    "winding": 1,
    "s1": ["-2", "-3", "-2"],
    "s2": ["3", "2", "2"],
    "require_endpoint_closure": True,
}


def parse(value: object) -> Fraction:
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise ValueError(f"not an exact rational: {value!r}")


def case_data(name: str) -> dict[str, object]:
    data = dict(POSITIVE)
    data["turns"] = list(POSITIVE["turns"])
    data["s1"] = list(POSITIVE["s1"])
    data["s2"] = list(POSITIVE["s2"])
    if name == "positive":
        return data
    if name == "bad-step":
        data["turns"][-2] = "1/5"
        return data
    if name == "bad-stationarity":
        data["s2"][0] = "4"
        return data
    if name == "bad-closure":
        data["s2"][-1] = "3"
        return data
    raise ValueError(f"unknown built-in case: {name}")


def reject(message: str) -> None:
    print(f"REJECT: {message}")
    raise SystemExit(2)


def verify(data: dict[str, object]) -> None:
    try:
        turns = [parse(x) for x in data["turns"]]
        kappa = parse(data["kappa_turns"])
        winding = int(data["winding"])
        s1 = [parse(x) for x in data["s1"]]
        s2 = [parse(x) for x in data["s2"]]
        close = bool(data.get("require_endpoint_closure", True))
    except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        reject(f"invalid exact input ({error})")
        return
    q = len(s1)
    if q < 1 or len(turns) != q + 1 or len(s2) != q:
        reject("need q>=1, q+1 turns, and q entries each for s1 and s2")
    if kappa <= 0:
        reject("kappa_turns must be positive")
    for j, step in enumerate((turns[t + 1] - turns[t] for t in range(q))):
        if not (0 < step < kappa):
            reject(f"angular step {j} is not strictly in (0, kappa_turns)")
    if turns[-1] != turns[0] + winding:
        reject("fixed endpoint advance turns[q]=turns[0]+winding fails")
    for j in range(1, q):
        if s2[j - 1] + s1[j] != 0:
            reject(f"interior stationarity fails at node {j}")
    momenta = [-s1[j] for j in range(q)] + [s2[-1]]
    for j in range(1, q):
        if momenta[j] != s2[j - 1]:
            reject(f"pass-map momentum mismatch at node {j}")
    if close and momenta[-1] != momenta[0]:
        reject("endpoint momentum closure fails")
    print("PASS: admissible_small_positive_steps")
    print("PASS: fixed_endpoint_advance")
    print("PASS: interior_stationarity")
    print("PASS: phase_space_passes")
    if close:
        print("PASS: endpoint_momentum_closure")
    print("SCOPE: finite ledger only; invariant graph and rational-rotation uniqueness are external hypotheses")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--case", choices=["positive", "bad-step", "bad-stationarity", "bad-closure"])
    group.add_argument("--input", type=Path, help="JSON exact-rational chain ledger")
    args = parser.parse_args()
    if args.case:
        verify(case_data(args.case))
    else:
        try:
            data = json.loads(args.input.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            reject(f"cannot read JSON input ({error})")
            return
        if not isinstance(data, dict):
            reject("top-level JSON must be an object")
        verify(data)


if __name__ == "__main__":
    main()
