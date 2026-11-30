#!/usr/bin/env python3
"""Compatibility entry point for the shared Gregory interval implementation."""

from pathlib import Path
from runpy import run_path

implementation = (
    Path(__file__).resolve().parents[2]
    / "math-euler-constant-irrationality"
    / "scripts"
    / "gregory_series_interval.py"
)
namespace = run_path(str(implementation))
gregory_coefficients = namespace["gregory_coefficients"]
enclosure = namespace["enclosure"]
as_pair = namespace["as_pair"]
main = namespace["main"]
__doc__ = namespace["__doc__"]

if __name__ == "__main__":
    main()
