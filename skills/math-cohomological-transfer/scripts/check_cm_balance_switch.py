#!/usr/bin/env python3
"""Check finite all-conjugate CM balance data used by two Hodge reductions."""
import argparse
import json
from pathlib import Path


def fail(message):
    print(json.dumps({"ok": False, "error": message}))
    raise SystemExit(2)


def signs(values, size, label):
    if not isinstance(values, list) or len(values) != size or any(value not in (-1, 1) for value in values):
        fail(f"{label} must be a length-{size} list of signs")
    return values


def conjugation(data, size):
    partner = data.get("complex_conjugate")
    if not isinstance(partner, list) or len(partner) != size:
        fail("complex_conjugate must give one partner for every embedding")
    if any(type(index) is not int or not 0 <= index < size for index in partner):
        fail("complex_conjugate contains an invalid embedding index")
    if any(partner[index] == index or partner[partner[index]] != index for index in range(size)):
        fail("complex_conjugate must be a fixed-point-free involution")
    return partner


def check_odd(values, partner, label):
    if any(values[partner[index]] != -values[index] for index in range(len(values))):
        fail(f"{label} is not odd under complex conjugation")


def parse_vector(values, size, label):
    if not isinstance(values, list) or len(values) != size:
        fail(f"{label} must have one integer for every listed scalar conjugate")
    if any(type(value) is not int for value in values):
        fail(f"{label} must contain integers")
    return values


def four_factor(data, size, partner):
    factors = data.get("sign_functions")
    if not isinstance(factors, list) or len(factors) != 4:
        fail("four_factor mode requires exactly four sign_functions")
    factors = [signs(values, size, f"sign_functions[{index}]") for index, values in enumerate(factors)]
    for index, values in enumerate(factors):
        check_odd(values, partner, f"sign_functions[{index}]")
    left = [factors[0][index] + factors[1][index] for index in range(size)]
    right = [factors[2][index] + factors[3][index] for index in range(size)]
    if left != right:
        fail("v1 + v2 must equal v3 + v4 at every scalar conjugate")
    print(json.dumps({
        "ok": True,
        "mode": "four_factor",
        "embeddings": size,
        "common_sign_sum": left,
        "source_scope": "Theorem 2.5 sign gate only. It does not construct theta forms, a surface period, or an algebraic cycle.",
    }, sort_keys=True))


def determinant_balance(data, size):
    summands = data.get("determinant_imbalances")
    cm_lines = data.get("cm_line_imbalances")
    if not isinstance(summands, list) or not summands:
        fail("determinant_balance mode needs a nonempty determinant_imbalances list")
    if not isinstance(cm_lines, list):
        fail("cm_line_imbalances must be a list")
    vectors = [parse_vector(vector, size, f"determinant_imbalances[{index}]") for index, vector in enumerate(summands)]
    vectors += [parse_vector(vector, size, f"cm_line_imbalances[{index}]") for index, vector in enumerate(cm_lines)]
    balance = [sum(vector[index] for vector in vectors) for index in range(size)]
    if any(balance):
        fail("the all-conjugate determinant balance is nonzero")
    print(json.dumps({
        "ok": True,
        "mode": "determinant_balance",
        "embeddings": size,
        "determinants": len(summands),
        "cm_lines": len(cm_lines),
        "balance": balance,
        "source_scope": "Theorem 2.5 balance gate only. The caller must separately certify admissible summands, pair tensors, derived-image hypotheses, and CM supply.",
    }, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
    except (OSError, json.JSONDecodeError) as error:
        fail(f"cannot read JSON input: {error}")
    embeddings = data.get("embeddings")
    if not isinstance(embeddings, list) or not embeddings or len(set(embeddings)) != len(embeddings):
        fail("embeddings must be a nonempty list of distinct names")
    partner = conjugation(data, len(embeddings))
    mode = data.get("mode")
    if mode == "four_factor":
        four_factor(data, len(embeddings), partner)
    elif mode == "determinant_balance":
        determinant_balance(data, len(embeddings))
    else:
        fail("mode must be four_factor or determinant_balance")


if __name__ == "__main__":
    main()
