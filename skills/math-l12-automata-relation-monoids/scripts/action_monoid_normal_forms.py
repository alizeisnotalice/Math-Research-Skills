#!/usr/bin/env python3
"""Exact finite-action replay of the normal form in Lemma 3.4."""
from __future__ import annotations

import argparse
import json
from typing import Any


def fail(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, sort_keys=True))
    raise SystemExit(2)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def load_fixture(path: str) -> tuple[
    list[str],
    list[str],
    str,
    dict[str, dict[str, str]],
    dict[str, dict[str, str]],
    list[dict[str, str]],
]:
    with open(path, encoding="utf-8") as handle:
        data: dict[str, Any] = json.load(handle)
    points = data.get("points")
    group = data.get("group")
    identity = data.get("identity")
    action = data.get("action")
    word = data.get("word")
    require(
        isinstance(points, list)
        and points
        and all(isinstance(x, str) for x in points)
        and len(set(points)) == len(points),
        "points must be distinct nonempty strings",
    )
    require(
        isinstance(group, dict) and group and all(isinstance(x, str) for x in group),
        "group must be a nonempty named multiplication table",
    )
    names = list(group)
    require(isinstance(identity, str) and identity in group, "identity must name a group element")
    require(
        isinstance(action, dict) and set(action) == set(names),
        "action must specify every group element",
    )
    for left in names:
        row = group[left]
        require(
            isinstance(row, dict)
            and set(row) == set(names)
            and all(row[right] in group for right in names),
            "group multiplication table is malformed",
        )
        image = action[left]
        require(
            isinstance(image, dict)
            and set(image) == set(points)
            and set(image.values()) == set(points),
            "each action row must be a permutation of points",
        )
    for left in names:
        for right in names:
            product = group[left][right]
            for point in points:
                require(
                    action[product][point] == action[left][action[right][point]],
                    "multiplication table and left action disagree",
                )
    for element in names:
        require(
            group[identity][element] == element and group[element][identity] == element,
            "declared identity fails",
        )
        for other in names:
            for third in names:
                require(
                    group[group[element][other]][third]
                    == group[element][group[other][third]],
                    "multiplication table is not associative",
                )
    require(isinstance(word, list), "word must be a list")
    tokens: list[dict[str, str]] = []
    for token in word:
        require(
            isinstance(token, dict)
            and set(token) == {"kind", "value"}
            and isinstance(token["kind"], str)
            and isinstance(token["value"], str),
            "each token needs string kind and value",
        )
        kind, value = token["kind"], token["value"]
        require(kind in {"s", "t", "g", "zero"}, "token kind must be s, t, g, or zero")
        if kind in {"s", "t"}:
            require(value in points, "s/t token names an unknown point")
        elif kind == "g":
            require(value in group, "g token names an unknown group element")
        else:
            require(value == "0", "zero token value must be 0")
        tokens.append(token)
    return points, names, identity, group, action, tokens


def inverse_of(
    element: str,
    names: list[str],
    identity: str,
    multiplication: dict[str, dict[str, str]],
) -> str:
    candidates = [
        other
        for other in names
        if multiplication[element][other] == identity
        and multiplication[other][element] == identity
    ]
    require(len(candidates) == 1, "each listed group element must have a two-sided inverse")
    return candidates[0]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Normalize a finite action-monoid word exactly."
    )
    parser.add_argument("fixture")
    args = parser.parse_args()
    _points, names, identity, multiplication, action, tokens = load_fixture(args.fixture)
    inverse = {
        element: inverse_of(element, names, identity, multiplication)
        for element in names
    }
    left_s: list[str] = []
    middle = identity
    right_t: list[str] = []
    zero = False
    for token in tokens:
        if zero:
            break
        kind, value = token["kind"], token["value"]
        if kind == "zero":
            zero = True
        elif kind == "t":
            right_t.append(value)
        elif kind == "g":
            inv = inverse[value]
            right_t = [action[inv][point] for point in right_t]
            middle = multiplication[middle][value]
        else:  # Move s_value left through t letters, then through the group label.
            if any(point != value for point in right_t):
                zero = True
            else:
                right_t = []
                left_s.append(action[middle][value])
    if zero:
        normal_form: dict[str, Any] = {"zero": True}
    else:
        normal_form = {
            "zero": False,
            "s": left_s,
            "g": None if middle == identity else middle,
            "t": right_t,
        }
    print(
        json.dumps(
            {"ok": True, "normal_form": normal_form, "tokens": len(tokens)},
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
