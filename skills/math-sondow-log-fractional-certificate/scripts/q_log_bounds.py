#!/usr/bin/env python3
"""Compatibility entry point for q-logarithm and geometric-tail bounds.

The canonical q-series implementation is outside the Sondow gamma-certificate
skill. This wrapper preserves its historic script path and common imports.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path


_IMPL_PATH = (
    Path(__file__).resolve().parents[2]
    / "math-q-series-rational-approximants"
    / "scripts"
    / "q_log_bounds.py"
)
_SPEC = importlib.util.spec_from_file_location("_q_log_bounds_impl", _IMPL_PATH)
if _SPEC is None or _SPEC.loader is None:  # pragma: no cover - installation failure
    raise ImportError(f"cannot load q-logarithm implementation at {_IMPL_PATH}")
_IMPL = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_IMPL)

parse_fraction = _IMPL.parse_fraction
require_q_and_z = _IMPL.require_q_and_z
partial_sum = _IMPL.partial_sum
q_log_bounds = _IMPL.q_log_bounds
reciprocal_tail_bounds = _IMPL.reciprocal_tail_bounds
emit = _IMPL.emit
main = _IMPL.main


if __name__ == "__main__":
    raise SystemExit(main())
