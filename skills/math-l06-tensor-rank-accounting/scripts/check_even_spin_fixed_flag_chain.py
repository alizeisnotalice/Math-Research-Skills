#!/usr/bin/env python3
"""Check a finite fixed-flag instance of Lemmas 2.3--2.4 in type D."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


def reflect(weight: tuple[int, ...], simple: int) -> tuple[int, ...]:
    """Apply the type-D simple reflection s_simple to doubled coordinates."""
    n = len(weight)
    if not 1 <= simple <= n:
        raise ValueError(f"simple reflection {simple} is outside 1..{n}")
    result = list(weight)
    if simple < n:
        result[simple - 1], result[simple] = result[simple], result[simple - 1]
    else:
        result[n - 2], result[n - 1] = -weight[n - 1], -weight[n - 2]
    return tuple(result)


def apply_word(weight: tuple[int, ...], word: list[int]) -> tuple[int, ...]:
    for simple in word:
        weight = reflect(weight, simple)
    return weight


def positive_root(root: tuple[int, ...]) -> bool:
    return next(entry for entry in root if entry) > 0


def positive_roots(n: int) -> list[tuple[int, ...]]:
    roots: list[tuple[int, ...]] = []
    for i in range(n):
        for j in range(i + 1, n):
            minus = [0] * n
            plus = [0] * n
            minus[i], minus[j] = 1, -1
            plus[i], plus[j] = 1, 1
            roots.extend((tuple(minus), tuple(plus)))
    return roots


def coxeter_length(n: int, word: list[int]) -> int:
    return sum(not positive_root(apply_word(root, word)) for root in positive_roots(n))


def action_signature(n: int, word: list[int]) -> tuple[tuple[int, ...], ...]:
    return tuple(
        apply_word(tuple(1 if i == j else 0 for i in range(n)), word)
        for j in range(n)
    )


def vector(value: Any, n: int, name: str) -> tuple[int, ...]:
    if not isinstance(value, list) or len(value) != n or not all(
        isinstance(x, int) and not isinstance(x, bool) for x in value
    ):
        raise ValueError(f"{name} must be a length-{n} integer list")
    return tuple(value)


def word(value: Any, n: int, name: str) -> list[int]:
    if not isinstance(value, list) or not all(
        isinstance(x, int) and not isinstance(x, bool) and 1 <= x <= n for x in value
    ):
        raise ValueError(f"{name} must be a list of simple reflections in 1..{n}")
    if coxeter_length(n, value) != len(value):
        raise ValueError(f"{name} is not a reduced type-D word")
    return value


def dominant_integral(weight: tuple[int, ...]) -> bool:
    n = len(weight)
    return (
        all((entry - weight[0]) % 2 == 0 for entry in weight)
        and all(weight[i] >= weight[i + 1] for i in range(n - 2))
        and weight[n - 2] >= abs(weight[n - 1])
    )


def in_root_lattice(doubled_weight: tuple[int, ...]) -> bool:
    """For q=2x, test x in Q(D_n): x integral with even coordinate sum."""
    return all(entry % 2 == 0 for entry in doubled_weight) and sum(doubled_weight) % 4 == 0


def add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x + y for x, y in zip(left, right, strict=True))


def subtract(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x - y for x, y in zip(left, right, strict=True))


def check(payload: dict[str, Any]) -> dict[str, Any]:
    n = payload.get("rank")
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        raise ValueError("rank must be an integer at least 2 (type D_n)")
    h = vector(payload.get("h0"), n, "h0")
    target = vector(payload.get("target_xi"), n, "target_xi")
    segments = payload.get("segments")
    bridges = payload.get("bruhat_extensions")
    if not dominant_integral(h):
        raise ValueError("h0 is not a dominant integral type-D weight in doubled coordinates")
    if not dominant_integral(target):
        raise ValueError("target_xi is not a dominant integral type-D weight in doubled coordinates")
    if not isinstance(segments, list) or not segments:
        raise ValueError("segments must be a nonempty list")
    if not isinstance(bridges, list) or len(bridges) != len(segments) - 1:
        raise ValueError("bruhat_extensions must have exactly len(segments)-1 lists")

    accepted_segments: list[dict[str, Any]] = []
    total_theta = (0,) * n
    words: list[list[int]] = []
    for j, raw in enumerate(segments, start=1):
        if not isinstance(raw, dict):
            raise ValueError(f"segments[{j}] must be an object")
        theta = vector(raw.get("theta"), n, f"segments[{j}].theta")
        w = word(raw.get("weyl_word"), n, f"segments[{j}].weyl_word")
        if not dominant_integral(theta):
            raise ValueError(f"segments[{j}].theta is not a dominant integral type-D weight")
        next_h = add(h, apply_word(theta, w))
        if not dominant_integral(next_h):
            raise ValueError(
                f"segments[{j}] does not satisfy the Lemma 2.3 dominance condition h + w(theta)"
            )
        total_theta = add(total_theta, theta)
        accepted_segments.append(
            {"index": j, "h_in": list(h), "theta": list(theta), "weyl_word": w,
             "h_out": list(next_h)}
        )
        h = next_h
        words.append(w)

    for j, raw_bridge in enumerate(bridges):
        extension = word(raw_bridge, n, f"bruhat_extensions[{j}]")
        candidate = words[j + 1].copy()
        previous_length = coxeter_length(n, candidate)
        for simple in extension:
            candidate.append(simple)
            new_length = coxeter_length(n, candidate)
            if new_length != previous_length + 1:
                raise ValueError(f"bruhat_extensions[{j}] is not an increasing Bruhat chain")
            previous_length = new_length
        if action_signature(n, candidate) != action_signature(n, words[j]):
            raise ValueError(
                f"bruhat_extensions[{j}] does not witness w_{j + 1} <= w_{j} in Bruhat order"
            )

    if h != target:
        raise ValueError("the composed extremal weights do not end at target_xi")
    root_difference = subtract(add(vector(payload["h0"], n, "h0"), total_theta), target)
    if not in_root_lattice(root_difference):
        raise ValueError("h0 + sum(theta) - target_xi is not in the type-D root lattice")
    return {
        "accepted": True,
        "scope": "fixed-flag Lemmas 2.3--2.4 certificate only",
        "rank": n,
        "segments": accepted_segments,
        "root_lattice_difference": list(root_difference),
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: check_even_spin_fixed_flag_chain.py INPUT.json", file=sys.stderr)
        return 2
    try:
        payload = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("top-level JSON value must be an object")
        print(json.dumps(check(payload), sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"accepted": False, "error": str(error)}, sort_keys=True), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
