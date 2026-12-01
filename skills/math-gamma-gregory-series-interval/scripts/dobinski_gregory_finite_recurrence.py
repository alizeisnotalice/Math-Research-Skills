#!/usr/bin/env python3
"""Compatibility entry point for finite Dobiński/Gregory coefficients.

The implementation belongs to math-harmonic-sum-recurrences. This module
preserves the historic direct-script path and its common import functions.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path


_IMPL_PATH = (
    Path(__file__).resolve().parents[2]
    / "math-harmonic-sum-recurrences"
    / "scripts"
    / "dobinski_gregory_finite_recurrence.py"
)
_SPEC = importlib.util.spec_from_file_location("_finite_dobinski_impl", _IMPL_PATH)
if _SPEC is None or _SPEC.loader is None:  # pragma: no cover - installation failure
    raise ImportError(f"cannot load finite Dobiński implementation at {_IMPL_PATH}")
_IMPL = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_IMPL)


coefficients = _IMPL.coefficients
verify_recurrence = _IMPL.verify_recurrence
main = _IMPL.main


if __name__ == "__main__":
    main()
