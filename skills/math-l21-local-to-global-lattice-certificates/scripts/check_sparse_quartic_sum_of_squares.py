#!/usr/bin/env python3
"""Exactly compare a sparse sum of squared quadrics with an expanded polynomial.

The checker consumes caller-supplied JSON rows and a caller-supplied ASCII
expanded polynomial.  It is deliberately a finite algebraic check: it does
not decide whether the zero set represents a set, has rational points, or has
any specified Diophantine interpretation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


Sparse = dict[tuple[int, ...], int]
TERM_RE = re.compile(r"x([1-9][0-9]*)(?:\^([1-9][0-9]*))?$")
PARAMETER_RE = re.compile(r"C=([1-9][0-9]*)\^([1-9][0-9]*)$")


def require_integer(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{label} must be an integer")
    return value


def add_term(poly: defaultdict[tuple[int, ...], int], monomial: tuple[int, ...], coefficient: int) -> None:
    if coefficient:
        poly[monomial] += coefficient
        if not poly[monomial]:
            del poly[monomial]


def multiply_sparse(left: Sparse, right: Sparse) -> Sparse:
    """Multiply two exact sparse integer polynomials without symbolic algebra."""
    result: defaultdict[tuple[int, ...], int] = defaultdict(int)
    for left_monomial, left_coefficient in left.items():
        for right_monomial, right_coefficient in right.items():
            add_term(
                result,
                tuple(sorted(left_monomial + right_monomial)),
                left_coefficient * right_coefficient,
            )
    return dict(result)


def parse_parameter(value: Any) -> int:
    if not isinstance(value, str):
        raise ValueError("parameter must have the exact form C=<positive-base>^<positive-exponent>")
    match = PARAMETER_RE.fullmatch(value)
    if not match:
        raise ValueError("parameter must have the exact form C=<positive-base>^<positive-exponent>")
    return int(match.group(1)) ** int(match.group(2))


def parse_rows(payload: Any) -> tuple[int, int, list[Sparse], dict[str, Any]]:
    if not isinstance(payload, dict):
        raise ValueError("quadrics JSON must be an object")
    variables = require_integer(payload.get("variables"), "variables")
    if variables < 1:
        raise ValueError("variables must be positive")
    input_coordinate = require_integer(payload.get("input"), "input")
    if not 1 <= input_coordinate <= variables:
        raise ValueError("input must name a declared coordinate")
    parameter = parse_parameter(payload.get("parameter"))
    residuals = payload.get("residuals")
    if not isinstance(residuals, list) or not residuals:
        raise ValueError("residuals must be a nonempty list")

    rows: list[Sparse] = []
    names: list[str] = []
    for index, row in enumerate(residuals, start=1):
        if not isinstance(row, dict) or not isinstance(row.get("name"), str) or not row["name"]:
            raise ValueError(f"residual {index} must have a nonempty string name")
        terms = row.get("terms")
        if not isinstance(terms, list) or not terms:
            raise ValueError(f"residual {index} must have a nonempty term list")
        sparse: defaultdict[tuple[int, ...], int] = defaultdict(int)
        for term_index, term in enumerate(terms, start=1):
            if not isinstance(term, dict):
                raise ValueError(f"residual {index} term {term_index} must be an object")
            if set(term) != {"parameterPower", "monomial", "coefficient"}:
                raise ValueError(f"residual {index} term {term_index} has an unexpected schema")
            power = require_integer(term["parameterPower"], f"residual {index} term {term_index} parameterPower")
            if power < 0:
                raise ValueError(f"residual {index} term {term_index} parameterPower must be nonnegative")
            coefficient_value = term["coefficient"]
            if isinstance(coefficient_value, bool) or not isinstance(coefficient_value, (int, str)):
                raise ValueError(f"residual {index} term {term_index} coefficient must be an integer literal")
            try:
                coefficient = int(coefficient_value)
            except ValueError as exc:
                raise ValueError(f"residual {index} term {term_index} coefficient is not an integer") from exc
            monomial_value = term["monomial"]
            if not isinstance(monomial_value, list) or any(
                isinstance(item, bool) or not isinstance(item, int) for item in monomial_value
            ):
                raise ValueError(f"residual {index} term {term_index} monomial must be a list of integers")
            if len(monomial_value) > 2:
                raise ValueError(f"residual {index} is not quadratic: a monomial has degree above two")
            if any(item < 1 or item > variables for item in monomial_value):
                raise ValueError(f"residual {index} term {term_index} uses an undeclared coordinate")
            add_term(
                sparse,
                tuple(sorted(monomial_value)),
                coefficient * parameter**power,
            )
        if not sparse:
            raise ValueError(f"residual {index} is identically zero")
        rows.append(dict(sparse))
        names.append(row["name"])
    return variables, input_coordinate, rows, {"names": names, "parameter": parameter}


def parse_expanded_expression(raw: bytes, variables: int) -> Sparse:
    """Parse the restricted canonical grammar ``[+-]?(integer|xN[^])*`` exactly."""
    if not raw or not raw.isascii():
        raise ValueError("expanded expression must be nonempty ASCII")
    # A final line feed is harmless for hand-written fixtures; the released
    # canonical one-line asset has no such terminator and therefore hashes
    # exactly as supplied when a digest is requested.
    if raw.endswith(b"\n"):
        raw = raw[:-1]
    text = raw.decode("ascii")
    if any(character.isspace() for character in text):
        raise ValueError("expanded expression must not contain whitespace")
    pieces = re.findall(r"[+-]?[^+-]+", text)
    if not pieces or "".join(pieces) != text:
        raise ValueError("expanded expression has an invalid sign layout")
    result: dict[tuple[int, ...], int] = {}
    for index, piece in enumerate(pieces, start=1):
        sign = -1 if piece.startswith("-") else 1
        body = piece[1:] if piece[:1] in "+-" else piece
        if not body:
            raise ValueError(f"expanded term {index} is empty")
        coefficient = sign
        monomial: list[int] = []
        for factor in body.split("*"):
            if not factor:
                raise ValueError(f"expanded term {index} has an empty factor")
            match = TERM_RE.fullmatch(factor)
            if match:
                coordinate, exponent = int(match.group(1)), int(match.group(2) or "1")
                if coordinate > variables:
                    raise ValueError(f"expanded term {index} uses an undeclared coordinate")
                monomial.extend([coordinate] * exponent)
            elif factor.isdigit():
                coefficient *= int(factor)
            else:
                raise ValueError(f"expanded term {index} has invalid factor {factor!r}")
        normalized = tuple(sorted(monomial))
        if not coefficient:
            raise ValueError(f"expanded term {index} has a zero coefficient")
        if normalized in result:
            raise ValueError(f"expanded expression repeats monomial {format_monomial(normalized)}")
        result[normalized] = coefficient
    return result


def format_monomial(monomial: tuple[int, ...]) -> str:
    if not monomial:
        return "1"
    factors: list[str] = []
    for coordinate in sorted(set(monomial)):
        exponent = monomial.count(coordinate)
        factors.append(f"x{coordinate}" if exponent == 1 else f"x{coordinate}^{exponent}")
    return "*".join(factors)


def sum_of_squares(rows: list[Sparse]) -> Sparse:
    aggregate: defaultdict[tuple[int, ...], int] = defaultdict(int)
    for row in rows:
        for monomial, coefficient in multiply_sparse(row, row).items():
            add_term(aggregate, monomial, coefficient)
    return dict(aggregate)


def polynomial_degree(poly: Sparse) -> int:
    return max((len(monomial) for monomial in poly), default=0)


def compare(left: Sparse, right: Sparse) -> list[dict[str, str]]:
    differences: list[dict[str, str]] = []
    for monomial in sorted(set(left) | set(right)):
        if left.get(monomial, 0) != right.get(monomial, 0):
            differences.append({
                "monomial": format_monomial(monomial),
                "sum_of_squares": str(left.get(monomial, 0)),
                "expanded": str(right.get(monomial, 0)),
            })
    return differences


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(args: argparse.Namespace) -> dict[str, Any]:
    quadrics_bytes = args.quadrics.read_bytes()
    payload = json.loads(quadrics_bytes)
    variables, input_coordinate, rows, metadata = parse_rows(payload)
    expanded_bytes = args.expanded.read_bytes()
    expanded = parse_expanded_expression(expanded_bytes, variables)
    reconstructed = sum_of_squares(rows)
    differences = compare(reconstructed, expanded)
    support = {coordinate for monomial in reconstructed for coordinate in monomial}
    degrees = {"sum_of_squares": polynomial_degree(reconstructed), "expanded": polynomial_degree(expanded)}
    coefficient_content = math.gcd(*(abs(value) for value in reconstructed.values()))
    named_input_row: Sparse | None = None
    if "inputSquare.definition" in metadata["names"]:
        named_input_row = rows[metadata["names"].index("inputSquare.definition")]
    input_binding = {
        "declared_input_coordinate": input_coordinate,
        "input_fourth_power_coefficient": str(reconstructed.get((input_coordinate,) * 4, 0)),
        "named_input_square_row_present": named_input_row is not None,
        "named_input_square_coefficient": (
            str(named_input_row.get((input_coordinate, input_coordinate), 0))
            if named_input_row is not None else None
        ),
    }
    failed: list[str] = []
    if differences:
        failed.append("expanded expression is not equal to the independently reconstructed sum of squares")
    for label, actual, expected in (
        ("variables", variables, args.expected_variables),
        ("residuals", len(rows), args.expected_rows),
        ("expanded_terms", len(expanded), args.expected_terms),
    ):
        if expected is not None and actual != expected:
            failed.append(f"{label} is {actual}, expected {expected}")
    if args.expected_degree is not None and set(degrees.values()) != {args.expected_degree}:
        failed.append(f"polynomial degrees are {degrees}, expected {args.expected_degree}")
    if args.require_full_coordinate_support and support != set(range(1, variables + 1)):
        failed.append("sum of squares does not use every declared coordinate")
    if args.require_primitive_content and coefficient_content != 1:
        failed.append(f"sum-of-squares coefficient content is {coefficient_content}, not 1")
    if args.require_input_square_binding and (
        named_input_row is None
        or named_input_row.get((input_coordinate, input_coordinate), 0) != 1
        or reconstructed.get((input_coordinate,) * 4, 0) != 1
    ):
        failed.append("declared input coordinate lacks the required normalized input-square binding")
    for label, actual, expected in (
        ("quadrics_sha256", digest(args.quadrics), args.expect_quadrics_sha256),
        ("expanded_sha256", hashlib.sha256(expanded_bytes).hexdigest(), args.expect_expanded_sha256),
    ):
        if expected is not None and actual != expected:
            failed.append(f"{label} does not match its supplied expected digest")
    return {
        "status": "verified-exact-sparse-quartic-sos" if not failed else "rejected",
        "scope": "exact finite equality of supplied sparse quadrics and supplied expanded polynomial only",
        "not_certified": [
            "a representation or definability theorem for the zero set",
            "integer-to-zero or zero-to-integer implications",
            "existence of rational points or an external arithmetic theorem",
            "a Lean proof, kernel replay, or correspondence to a manuscript",
        ],
        "variables": variables,
        "residuals": len(rows),
        "sum_of_squares_terms": len(reconstructed),
        "expanded_terms": len(expanded),
        "degrees": degrees,
        "coefficient_content": coefficient_content,
        "coordinate_support_size": len(support),
        "input_binding": input_binding,
        "quadrics_sha256": digest(args.quadrics),
        "expanded_sha256": hashlib.sha256(expanded_bytes).hexdigest(),
        "difference_count": len(differences),
        "differences_preview": differences[:5],
        "failed_checks": failed,
    }


def run_self_test(package: Path) -> int:
    examples = package / "examples"
    base = [
        "--quadrics", str(examples / "sparse-quartic-sos-positive.json"),
        "--expanded", str(examples / "sparse-quartic-sos-positive-expanded.txt"),
        "--expected-variables", "2", "--expected-rows", "2", "--expected-terms", "4",
        "--expected-degree", "4", "--require-full-coordinate-support",
        "--require-primitive-content", "--require-input-square-binding",
    ]
    parser = build_parser()
    positive = verify(parser.parse_args(base))
    if positive["status"] != "verified-exact-sparse-quartic-sos":
        raise AssertionError(positive)
    rejected = verify(parser.parse_args(base[:-2] + [
        "--expanded", str(examples / "sparse-quartic-sos-reject-expanded.txt"),
        "--require-primitive-content", "--require-input-square-binding",
    ]))
    if rejected["status"] != "rejected" or not rejected["difference_count"]:
        raise AssertionError(rejected)
    print(json.dumps({"status": "self-test-passed", "positive_terms": 4, "rejection_detected": True}))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quadrics", type=Path, help="JSON data with variables, parameter, input, and residuals")
    parser.add_argument("--expanded", type=Path, help="ASCII sparse polynomial expression")
    parser.add_argument("--expected-variables", type=int)
    parser.add_argument("--expected-rows", type=int)
    parser.add_argument("--expected-terms", type=int)
    parser.add_argument("--expected-degree", type=int)
    parser.add_argument("--expect-quadrics-sha256")
    parser.add_argument("--expect-expanded-sha256")
    parser.add_argument("--require-full-coordinate-support", action="store_true")
    parser.add_argument("--require-primitive-content", action="store_true")
    parser.add_argument("--require-input-square-binding", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.self_test:
        if args.quadrics is not None or args.expanded is not None:
            parser.error("--self-test takes no caller files")
        return run_self_test(Path(__file__).resolve().parents[1])
    if args.quadrics is None or args.expanded is None:
        parser.error("--quadrics and --expanded are required unless --self-test is used")
    try:
        report = verify(args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "invalid-input", "reason": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0 if report["status"] == "verified-exact-sparse-quartic-sos" else 1


if __name__ == "__main__":
    raise SystemExit(main())
