#!/usr/bin/env python3
"""Compatibility entry point for the canonical D01 scalar W1 certificate."""
from __future__ import annotations

from pathlib import Path
import runpy
import sys


CANONICAL = (Path(__file__).resolve().parents[2] / "math-d01-kantorovich-duality" /
             "scripts" / "finite_scalar_wasserstein.py")

if not CANONICAL.is_file():
    sys.stderr.write("certificate error: canonical math-d01-kantorovich-duality dependency is unavailable\n")
    raise SystemExit(2)

runpy.run_path(str(CANONICAL), run_name="__main__")
