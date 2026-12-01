#!/usr/bin/env python3
"""Exact finite cemetery-MDP occupation certificates.

The input intentionally describes only a finite transient state set and a
finite list of supplied stationary policies.  It is not a solver for a
general Borel MDP or an extremality theorem.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import deque
from fractions import Fraction
from pathlib import Path


class CertificateError(ValueError):
    """Malformed finite input or an invalid claimed certificate."""


def q(value, where):
    if isinstance(value, bool) or isinstance(value, float):
        raise CertificateError(f"{where}: use an exact integer or rational string, not {value!r}")
    try:
        answer = Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{where}: invalid rational {value!r}") from exc
    return answer


def render(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rational_map(mapping):
    return {key: render(value) for key, value in mapping.items() if value}


def solve(matrix, rhs):
    """Gauss--Jordan solve over Fraction; rejects singular matrices exactly."""
    n = len(rhs)
    rows = [list(matrix[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next((row for row in range(col, n) if rows[row][col]), None)
        if pivot is None:
            raise CertificateError("I-Q^T is singular; finite occupation is not certified")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [entry / scale for entry in rows[col]]
        for row in range(n):
            if row != col and rows[row][col]:
                scale = rows[row][col]
                rows[row] = [entry - scale * base for entry, base in zip(rows[row], rows[col])]
    return [row[-1] for row in rows]


def parse_model(raw):
    if not isinstance(raw, dict):
        raise CertificateError("top level must be an object")
    states = raw.get("states")
    cemetery = raw.get("cemetery")
    actions = raw.get("actions")
    transition = raw.get("transition")
    initial = raw.get("initial_distribution")
    if (not isinstance(states, list) or not states
            or not all(isinstance(state, str) and state for state in states)
            or len(states) != len(set(states))):
        raise CertificateError("states must be a nonempty duplicate-free list")
    if not isinstance(cemetery, str) or cemetery in states:
        raise CertificateError("cemetery must be a new string, distinct from states")
    if not isinstance(actions, dict) or set(actions) != set(states):
        raise CertificateError("actions must give every and only each transient state")
    for state in states:
        if (not isinstance(actions[state], list) or not actions[state]
                or not all(isinstance(action, str) and action for action in actions[state])
                or len(actions[state]) != len(set(actions[state]))):
            raise CertificateError(f"actions[{state!r}] must be a nonempty duplicate-free list")
    if not isinstance(initial, dict) or set(initial) - set(states):
        raise CertificateError("initial_distribution may name only transient states")
    mu = {state: q(initial.get(state, 0), f"initial_distribution[{state!r}]") for state in states}
    if any(value < 0 for value in mu.values()) or sum(mu.values()) != 1:
        raise CertificateError("initial_distribution must be a nonnegative probability distribution")
    if not isinstance(transition, dict):
        raise CertificateError("transition must be an object keyed as state/action")
    kernel = {}
    for state in states:
        row = transition.get(state)
        if not isinstance(row, dict) or set(row) != set(actions[state]):
            raise CertificateError(f"transition[{state!r}] must give every enabled action")
        for action in actions[state]:
            destination = row[action]
            if not isinstance(destination, dict) or set(destination) - (set(states) | {cemetery}):
                raise CertificateError(f"transition[{state!r}][{action!r}] has an invalid destination")
            values = {target: q(weight, f"transition[{state!r}][{action!r}][{target!r}]")
                      for target, weight in destination.items()}
            if any(weight < 0 for weight in values.values()) or sum(values.values()) != 1:
                raise CertificateError(f"transition[{state!r}][{action!r}] must be a probability distribution")
            kernel[state, action] = values
    return states, cemetery, actions, kernel, mu


def policy_row(policy, states, actions):
    if not isinstance(policy, dict):
        raise CertificateError("each policy must be an object")
    name = policy.get("name")
    table = policy.get("probabilities")
    if not isinstance(name, str) or not name or not isinstance(table, dict) or set(table) != set(states):
        raise CertificateError("each policy needs a unique nonempty name and probabilities for every state")
    result = {}
    for state in states:
        row = table[state]
        if not isinstance(row, dict) or set(row) - set(actions[state]):
            raise CertificateError(f"policy {name!r} has an unavailable action at {state!r}")
        weights = {action: q(row.get(action, 0), f"policy {name!r}[{state!r}][{action!r}]")
                   for action in actions[state]}
        if any(weight < 0 for weight in weights.values()) or sum(weights.values()) != 1:
            raise CertificateError(f"policy {name!r} must be a probability distribution at {state!r}")
        result[state] = weights
    return name, result


def induced_edges(states, cemetery, kernel, policy):
    targets = set(states) | {cemetery}
    return {
        state: [(action, target) for action, action_weight in policy[state].items() if action_weight
                for target, transition_weight in kernel[state, action].items()
                if transition_weight and target in targets]
        for state in states
    }


def reachable_witnesses(states, cemetery, edges, mu):
    """Finite graph proof: each reachable vertex has a positive path to cemetery."""
    reachable = {state for state in states if mu[state]}
    queue = deque(reachable)
    while queue:
        state = queue.popleft()
        for _, target in edges[state]:
            if target != cemetery and target not in reachable:
                reachable.add(target)
                queue.append(target)
    reverse = {state: [] for state in states}
    direct = set()
    for state in states:
        for action, target in edges[state]:
            if target == cemetery:
                direct.add(state)
            else:
                reverse[target].append((state, action))
    can_reach = set(direct)
    queue = deque(direct)
    while queue:
        target = queue.popleft()
        for source, _ in reverse[target]:
            if source not in can_reach:
                can_reach.add(source)
                queue.append(source)
    bad = sorted(reachable - can_reach)
    if bad:
        return reachable, None, bad
    witnesses = {}
    for start in sorted(reachable):
        queue = deque([(start, [])])
        seen = {start}
        while queue:
            state, path = queue.popleft()
            for action, target in edges[state]:
                step = {"state": state, "action": action, "next": target}
                if target == cemetery:
                    witnesses[start] = path + [step]
                    queue.clear()
                    break
                if target not in seen:
                    seen.add(target)
                    queue.append((target, path + [step]))
    return reachable, witnesses, []


def certificate_for_policy(states, cemetery, kernel, mu, name, policy):
    edges = induced_edges(states, cemetery, kernel, policy)
    reachable, witnesses, bad = reachable_witnesses(states, cemetery, edges, mu)
    if bad:
        return {
            "status": "improper-reachable-class",
            "policy": name,
            "reachable_states_without_positive_path_to_cemetery": bad,
            "scope": "rejected before occupation balance: a reachable finite closed class may retain mass"
        }
    index = {state: number for number, state in enumerate(states)}
    qmat = [[Fraction() for _ in states] for _ in states]
    for source in states:
        for action, action_weight in policy[source].items():
            for target, transition_weight in kernel[source, action].items():
                if target != cemetery:
                    qmat[index[source]][index[target]] += action_weight * transition_weight
    matrix = [[(Fraction(1) if row == column else Fraction()) - qmat[column][row]
               for column in range(len(states))] for row in range(len(states))]
    visits = solve(matrix, [mu[state] for state in states])
    occupation = {state: {action: visits[index[state]] * policy[state][action]
                          for action in policy[state]} for state in states}
    residual = {}
    for target in states:
        inflow = sum(occupation[source][action] * kernel[source, action].get(target, 0)
                     for source in states for action in policy[source])
        residual[target] = sum(occupation[target].values()) - mu[target] - inflow
    cemetery_mass = sum(occupation[source][action] * kernel[source, action].get(cemetery, 0)
                        for source in states for action in policy[source])
    if any(residual.values()) or cemetery_mass != 1:
        raise CertificateError("internal exact balance check failed")
    return {
        "status": "proper",
        "policy": name,
        "reachable_states": sorted(reachable),
        "positive_path_to_cemetery": witnesses,
        "expected_pre_cemetery_state_visits": rational_map(dict(zip(states, visits))),
        "occupation": {state: rational_map(row) for state, row in occupation.items()},
        "flow_residual_by_state": rational_map(residual),
        "cemetery_absorption_mass": render(cemetery_mass),
        "policy_consistency": "eta(s,a)=expected_visits(s)*policy(a|s), checked exactly",
        "transience_certificate": "finite reachable graph; every reachable state has a positive path to cemetery"
    }


def check(raw):
    states, cemetery, actions, kernel, mu = parse_model(raw)
    supplied = raw.get("policies")
    if not isinstance(supplied, list) or not supplied:
        raise CertificateError("policies must be a nonempty list")
    parsed, result = {}, []
    for item in supplied:
        name, policy = policy_row(item, states, actions)
        if name in parsed:
            raise CertificateError(f"duplicate policy name {name!r}")
        parsed[name] = policy
        result.append(certificate_for_policy(states, cemetery, kernel, mu, name, policy))
    mixture = raw.get("mixture")
    if mixture is None and any(entry["status"] != "proper" for entry in result):
        return {"status": "policy-rejected",
                "reason": "at least one supplied policy has a reachable class without a cemetery path",
                "policies": result,
                "scope": "finite supplied-policy certificate only; no occupation balance is asserted for rejected policy"}
    if mixture is not None:
        if not isinstance(mixture, dict) or not isinstance(mixture.get("weights"), dict):
            raise CertificateError("mixture must contain a weights object")
        weights = {name: q(weight, f"mixture.weights[{name!r}]") for name, weight in mixture["weights"].items()}
        if set(weights) - set(parsed) or any(weight < 0 for weight in weights.values()) or sum(weights.values()) != 1:
            raise CertificateError("mixture weights must be a probability distribution over supplied policies")
        chosen = [entry for entry in result if weights.get(entry["policy"], 0)]
        rejected = [entry for entry in chosen if entry["status"] != "proper"]
        if rejected:
            return {"status": "mixture-rejected", "reason": "a positive-weight supplied policy is improper",
                    "policies": result}
        combined = {state: {action: Fraction() for action in actions[state]} for state in states}
        for entry in chosen:
            weight = weights[entry["policy"]]
            for state in states:
                for action, value in entry["occupation"][state].items():
                    combined[state][action] += weight * q(value, "internal occupation")
        mixture_output = {
            "weights": rational_map(weights),
            "occupation": {state: rational_map(row) for state, row in combined.items()},
            "meaning": "convex average of separately certified supplied policy occupations; not a claim that it is stationary-policy occupation"
        }
    else:
        mixture_output = None
    return {"status": "accepted", "model": {"states": states, "cemetery": cemetery,
            "initial_distribution": rational_map(mu)}, "policies": result, "mixture": mixture_output,
            "scope": "finite supplied-policy certificate only; no Borel extremality, optimization, or J+1 assertion"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        output = check(raw)
    except (OSError, json.JSONDecodeError, CertificateError) as exc:
        print(json.dumps({"status": "invalid-input", "error": str(exc)}, indent=2))
        return 2
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0 if output["status"] == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
