#!/usr/bin/env python3
"""Exactly combine the two numerical inputs in the delayed sign-passage bound."""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path


def fail(message):
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def parse_unit_fraction(value, name):
    if not isinstance(value, str) or not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:/(?:[1-9][0-9]*))?", value):
        fail(f"{name} must be a nonnegative rational string such as '3/5'")
    answer = Fraction(value)
    if answer > 1:
        fail(f"{name} must be at most 1")
    return answer


def fraction_text(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main(path):
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"invalid JSON input: {exc}")
    required = {"mixed_and_selected_lower_bound", "clock_overrun_upper_bound"}
    if set(data) != required:
        fail("input must contain exactly mixed_and_selected_lower_bound and clock_overrun_upper_bound")
    mixed_selected = parse_unit_fraction(data["mixed_and_selected_lower_bound"], "mixed_and_selected_lower_bound")
    clock_overrun = parse_unit_fraction(data["clock_overrun_upper_bound"], "clock_overrun_upper_bound")
    raw = mixed_selected / 4 - clock_overrun
    certified = max(Fraction(0), raw)
    print(json.dumps({
        "ok": True,
        "assumed_mixed_and_selected_lower_bound": fraction_text(mixed_selected),
        "assumed_clock_overrun_upper_bound": fraction_text(clock_overrun),
        "raw_sign_passage_lower_bound": fraction_text(raw),
        "certified_nonnegative_lower_bound": fraction_text(certified),
        "certificate": "Conditional arithmetic only: independently establish stationarity, sign symmetry, future-update independence of reference selection, the TV event, and the clock-tail bound."
    }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: stationary_sign_passage.py INSTANCE.json", file=sys.stderr)
        raise SystemExit(2)
    main(sys.argv[1])
