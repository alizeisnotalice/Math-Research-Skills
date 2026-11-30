#!/usr/bin/env python3
"""Compatibility entry for the single-chain Diaconis–Stroock certificate."""

from pathlib import Path
import sys

canonical = Path(__file__).resolve().parents[2] / "probability-markov-spectral-mixing" / "scripts"
if not (canonical / "certify_reversible_path_gap.py").is_file():
    raise SystemExit("install probability-markov-spectral-mixing to replay the path certificate")
sys.path.insert(0, str(canonical))
from certify_reversible_path_gap import main

if __name__ == "__main__":
    raise SystemExit(main())
