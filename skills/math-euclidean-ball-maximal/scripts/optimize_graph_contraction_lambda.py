#!/usr/bin/env python3
"""Choose a rational contraction parameter with an exact Jacobian comparison."""
from __future__ import annotations

from fractions import Fraction

from certify_ball_common_line_frame import psd_schur_certificate


Q = Fraction


def determinant_with_log_derivative(matrix: list[list[Q]], scale: Q) -> tuple[Q, Q] | None:
    """Return det(I-scale*H) and its logarithmic derivative on the PD domain."""
    size = len(matrix)
    values = [[Q(i == j) - scale * value for j, value in enumerate(row)] for i, row in enumerate(matrix)]
    slopes = [[-value for value in row] for row in matrix]
    determinant = Q(1)
    log_derivative = Q()
    for pivot in range(size):
        diagonal = values[pivot][pivot]
        if diagonal <= 0:
            return None
        diagonal_slope = slopes[pivot][pivot]
        determinant *= diagonal
        log_derivative += diagonal_slope / diagonal
        tail = range(pivot + 1, size)
        for i in tail:
            for j in range(i, size):
                left, right = values[i][pivot], values[j][pivot]
                term_slope = (
                    (slopes[i][pivot] * right + left * slopes[j][pivot]) / diagonal
                    - left * right * diagonal_slope / diagonal**2
                )
                slopes[i][j] = slopes[j][i] = slopes[i][j] - term_slope
                values[i][j] = values[j][i] = values[i][j] - left * right / diagonal
    return determinant, log_derivative


def optimize_matrix(matrix: list[list[Q]], steps: int) -> dict:
    """Enclose the minimal squared inverse Jacobian for this fixed matrix."""
    if not matrix or any(len(row) != len(matrix) for row in matrix):
        raise ValueError("H must be a nonempty square matrix")
    if any(matrix[i][j] != matrix[j][i] for i in range(len(matrix)) for j in range(i)):
        raise ValueError("H must be symmetric")
    if not psd_schur_certificate(matrix)["is_psd"]:
        raise ValueError("H must be positive semidefinite")
    if type(steps) is not int or steps < 0:
        raise ValueError("steps must be a nonnegative integer")

    trace = sum((matrix[i][i] for i in range(len(matrix))), Q())
    base = Q(1) / (2 * (1 + trace))

    def usable(scale):
        info = determinant_with_log_derivative(matrix, scale)
        if info is None:
            return None
        determinant, log_derivative = info
        derivative = Q(1) / (scale * (1 + scale)) + log_derivative
        return determinant, derivative

    def factor(scale):
        info = usable(scale)
        return None if info is None else scale * info[0] / (1 + scale)

    if trace == 0:
        selected = Q(1 << steps)
        return {
            "minimizing_lambda_bracket": None,
            "selected_lambda": selected,
            "optimal_inverse_jacobian_squared_lower": Q(1),
            "selected_inverse_jacobian_squared_upper": 1 / factor(selected),
            "baseline_inverse_jacobian_squared": 1 / factor(base),
            "infimum_attained": False,
            "steps": steps,
        }

    lo, hi = Q(0), base
    while (current := usable(hi)) is not None and current[1] > 0:
        lo, hi = hi, 2 * hi
    if current is not None and current[1] == 0:
        lo = hi
    for _ in range(steps):
        if lo == hi:
            break
        mid = (lo + hi) / 2
        current = usable(mid)
        if current is None or current[1] < 0:
            hi = mid
        elif current[1] > 0:
            lo = mid
        else:
            lo = hi = mid

    candidates = ((factor(scale), scale) for scale in {base, lo, hi, (lo + hi) / 2} if scale > 0)
    best_factor, selected = max((value, scale) for value, scale in candidates if value is not None)
    lo_data = determinant_with_log_derivative(matrix, lo)
    assert lo_data is not None
    optimum_factor_upper = min(Q(1), hi * lo_data[0] / (1 + hi))
    return {
        "minimizing_lambda_bracket": [lo, hi],
        "selected_lambda": selected,
        "optimal_inverse_jacobian_squared_lower": 1 / optimum_factor_upper,
        "selected_inverse_jacobian_squared_upper": 1 / best_factor,
        "baseline_inverse_jacobian_squared": 1 / factor(base),
        "infimum_attained": True,
        "steps": steps,
    }


def optimize_input(raw: dict, steps: int) -> dict:
    """Emit a compatible graph-query certificate candidate."""
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    n = raw.get("base_dimension")
    h = raw.get("H")
    if type(n) is not int or n < 1 or not isinstance(h, list) or len(h) != n:
        raise ValueError("H must have the supplied positive base_dimension")
    matrix = []
    for row in h:
        if not isinstance(row, list) or len(row) != n:
            raise ValueError("H must be a square matrix")
        if any(type(value) not in {str, int} for value in row):
            raise ValueError("H entries must be rational strings or JSON integers")
        matrix.append([Q(value) for value in row])
    result = optimize_matrix(matrix, steps)
    candidate = {
        **raw,
        "lambda": str(result["selected_lambda"]),
        "claimed_squared_inverse_jacobian_cap": str(result["selected_inverse_jacobian_squared_upper"]),
    }
    from certify_ball_graph_ellipsoid_transfer import certificate

    proof, status = certificate(candidate)
    if status or proof["claim_verified"] is not True:
        raise ValueError("the chosen parameter did not certify the supplied graph transfer")
    return {**result, "candidate_input": candidate,
            "verified_by_graph_transfer": True,
            "verified_capture_count": len(proof["capture_witnesses"])}


def main() -> int:
    import argparse
    import json
    from pathlib import Path
    import sys

    from solve_ball_fixed_source_budget import show

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, help="save the chosen candidate for the graph checker")
    parser.add_argument("--steps", type=int, default=24)
    args = parser.parse_args()
    try:
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        raw = json.loads(args.input.read_text(encoding="utf-8"))
        result = optimize_input(raw, args.steps)
        if args.output:
            args.output.write_text(json.dumps(result["candidate_input"], indent=2, sort_keys=True) + "\n",
                                   encoding="utf-8")
        print(json.dumps(show(result), indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, ZeroDivisionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
