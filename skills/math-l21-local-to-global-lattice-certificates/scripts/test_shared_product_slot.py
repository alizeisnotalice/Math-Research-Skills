#!/usr/bin/env python3
"""Small synthetic regression suite for check_shared_product_slot.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_shared_product_slot as checker  # noqa: E402


EXAMPLES = HERE.parent / "examples"


def read(name: str) -> dict:
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


def rejected(name: str) -> None:
    try:
        checker.check(read(name))
    except checker.InputError:
        return
    raise AssertionError(f"{name} should have been rejected")


def main() -> int:
    passed = checker.check(read("shared-product-slot-pass.json"))
    assert passed["status"] == "conditional-pass"
    assert passed["selected_W_valuation"] == 0
    # The first pass slot contains null terms, exercising +infinity for zero.
    assert passed["slots"][0]["factor_term_valuations"]["F0"]["c^5*N^4"] is None
    rejected("shared-product-slot-parity-rejected.json")
    rejected("shared-product-slot-gate-rejected.json")
    # Equality would permit cancellation, so an exact factor valuation must not be issued.
    try:
        checker.unique_finite_minimum({"constant": 0, "other": 0}, "synthetic equality")
    except checker.InputError:
        pass
    else:
        raise AssertionError("an equal minimum must be rejected")
    print("shared-product-slot synthetic tests: pass, failures, and equality rejection verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
