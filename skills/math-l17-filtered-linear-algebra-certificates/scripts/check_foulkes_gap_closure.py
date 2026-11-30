#!/usr/bin/env python3
"""Check the finite arithmetic gates in the sixth-power gap-vector closure."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def reject(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def vector(value: object, name: str) -> list[int]:
    if not isinstance(value, list) or len(value) != 6:
        reject(f"{name} must be a list of six nonnegative integers")
    if not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in value):
        reject(f"{name} must be a list of six nonnegative integers")
    return value


def weight(d: list[int]) -> int:
    return sum((i + 1) * entry for i, entry in enumerate(d))


def main(path: str) -> None:
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, json.JSONDecodeError) as exc:
        reject(f"invalid JSON: {exc}")
    allowed = {"seed_gap", "base_gap", "seed_occurrence"}
    if not isinstance(data, dict) or set(data) != allowed:
        reject("need exactly seed_gap, base_gap, seed_occurrence")
    seed = vector(data["seed_gap"], "seed_gap")
    base = vector(data["base_gap"], "base_gap")
    if data["seed_occurrence"] is not True:
        reject("seed_occurrence must be true; this checker does not establish Q(seed_gap)>0")
    seed_weight, base_weight = weight(seed), weight(base)
    if seed_weight % 6 or base_weight % 6:
        reject("both weighted degrees must be divisible by 6")
    target = [x + y for x, y in zip(base, seed)]
    output = {
        "ok": True,
        "source_lemma": "Foulkes sixth power, Lemma 2.2",
        "seed_gap": seed,
        "base_gap": base,
        "target_gap": target,
        "seed_weight": seed_weight,
        "base_weight": base_weight,
        "target_weight": weight(target),
        "degrees": {"seed": seed_weight // 6, "base": base_weight // 6, "target": weight(target) // 6},
        "conclusion": "Under the caller-supplied Q(seed_gap)>0, Lemma 2.2 gives Q(target_gap) >= Q(base_gap).",
        "not_certified": "No multiplicity Q, source multiplicity F, Schur-positivity, or injection is computed here.",
    }
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check_foulkes_gap_closure.py INSTANCE.json", file=sys.stderr)
        raise SystemExit(2)
    main(sys.argv[1])
