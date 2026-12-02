#!/usr/bin/env python3
"""Locate verified local originals for selected literature-evidence identities.

The resulting JSON is a private operational worklist: it deliberately contains
absolute local paths only after the file at that path has been re-fingerprinted.
It never updates an index, a review receipt, or either of its inputs.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path, PurePosixPath
import stat
from dataclasses import dataclass
from typing import Any

from build_literature_archive_inventory import fingerprint
from skill_common import write_json


VERIFIED = "verified_local_original"
NO_CANDIDATE = "no_recorded_local_candidate"
UNAVAILABLE = "path_or_root_unavailable"
MISMATCH = "read_or_hash_mismatch"


@dataclass(frozen=True)
class Candidate:
    root: Path
    inventory_path: str
    expected_sha256: str
    expected_bytes: int | None
    inventory_name: str
    invalid_reason: str | None = None


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path,
                        help="Private JSON from audit_literature_evidence.py --output.")
    parser.add_argument("output", type=Path,
                        help="Private JSON worklist to create atomically.")
    parser.add_argument("--local-inventory", nargs=2, action="append", metavar=("ROOT", "FILE"),
                        required=True,
                        help="Archive root and its inventory JSON; repeat for each local archive.")
    parser.add_argument("--classification", action="append", default=[],
                        help="Select only this index classification; repeat to allow several.")
    parser.add_argument("--without-current-disposition", action="store_true",
                        help="Select only identities without a current route-bound disposition.")
    parser.add_argument("--workers", type=int, default=4)
    arguments = parser.parse_args()
    if arguments.workers < 1:
        parser.error("--workers must be positive")
    if arguments.output.suffix.lower() != ".json":
        parser.error("output must have a .json extension")
    return arguments


def safe_relative_path(raw: object) -> str | None:
    """Return a normalized inventory path, or reject paths that can escape a root."""
    if not isinstance(raw, str) or not raw:
        return None
    path = PurePosixPath(raw)
    if path.is_absolute() or ".." in path.parts or "\\" in raw:
        return None
    normalized = path.as_posix()
    return normalized if normalized not in ("", ".") else None


def load_candidates(specifications: list[list[str]]) -> tuple[dict[str, list[Candidate]], int]:
    """Read inventories without touching their referenced local files."""
    candidates: dict[str, list[Candidate]] = defaultdict(list)
    rows_read = 0
    seen: set[tuple[Path, str, str]] = set()
    for root_text, inventory_text in specifications:
        inventory = Path(inventory_text).resolve(strict=True)
        root = Path(root_text).resolve(strict=False)
        payload = json.loads(inventory.read_text(encoding="utf-8"))
        if not isinstance(payload, list):
            raise ValueError(f"local inventory is not an array: {inventory}")
        for row in payload:
            rows_read += 1
            if not isinstance(row, dict) or not isinstance(row.get("sha256"), str):
                raise ValueError(f"invalid local inventory row in {inventory}")
            claimed_sha = row["sha256"].lower()
            if len(claimed_sha) != 64 or any(character not in "0123456789abcdef" for character in claimed_sha):
                raise ValueError(f"invalid SHA-256 in local inventory: {inventory}")
            relative = safe_relative_path(row.get("path"))
            expected_bytes = row.get("bytes")
            if expected_bytes is not None and (not isinstance(expected_bytes, int) or expected_bytes < 0):
                raise ValueError(f"invalid byte count in local inventory: {inventory}")
            display_path = row.get("path") if isinstance(row.get("path"), str) else "<invalid>"
            key = (root, relative or display_path, claimed_sha)
            if key in seen:
                continue
            seen.add(key)
            candidates[claimed_sha].append(Candidate(
                root=root,
                inventory_path=relative or display_path,
                expected_sha256=claimed_sha,
                expected_bytes=expected_bytes,
                inventory_name=inventory.name,
                invalid_reason=None if relative is not None else "unsafe_inventory_path",
            ))
    return candidates, rows_read


def candidate_result(candidate: Candidate) -> tuple[str | None, dict[str, str]]:
    """Re-fingerprint one candidate, retaining a small private diagnostic receipt."""
    receipt = {"inventory": candidate.inventory_name, "path": candidate.inventory_path}
    if candidate.invalid_reason is not None:
        receipt["status"] = candidate.invalid_reason
        return None, receipt
    try:
        root = candidate.root.resolve(strict=True)
    except (OSError, RuntimeError):
        receipt["status"] = "root_unavailable"
        return None, receipt
    if not root.is_dir():
        receipt["status"] = "root_unavailable"
        return None, receipt
    try:
        path = root.joinpath(*PurePosixPath(candidate.inventory_path).parts)
        resolved = path.resolve(strict=True)
        if not resolved.is_relative_to(root):
            receipt["status"] = "unsafe_inventory_path"
            return None, receipt
        if not stat.S_ISREG(resolved.stat().st_mode):
            receipt["status"] = "nonregular_file"
            return None, receipt
        actual = fingerprint(root, resolved)
    except (OSError, RuntimeError, ValueError):
        receipt["status"] = "path_unavailable_or_unreadable"
        return None, receipt
    if actual["sha256"] != candidate.expected_sha256:
        receipt["status"] = "sha256_mismatch"
        return None, receipt
    if candidate.expected_bytes is not None and actual["bytes"] != candidate.expected_bytes:
        receipt["status"] = "byte_count_mismatch"
        return None, receipt
    receipt["status"] = "verified"
    return str(resolved), receipt


def select_identities(payload: object, classifications: set[str], without_disposition: bool) -> list[dict[str, Any]]:
    if not isinstance(payload, dict) or not isinstance(payload.get("identities"), list):
        raise ValueError("evidence must contain an identities array")
    selected: list[dict[str, Any]] = []
    seen: set[str] = set()
    for identity in payload["identities"]:
        if not isinstance(identity, dict) or identity.get("kind") != "indexed":
            continue
        sha256 = identity.get("sha256")
        if not isinstance(sha256, str) or len(sha256) != 64:
            raise ValueError("indexed evidence identity has no valid SHA-256")
        sha256 = sha256.lower()
        classification = identity.get("classification")
        if classifications and classification not in classifications:
            continue
        flags = identity.get("evidence")
        if not isinstance(flags, dict):
            flags = {}
        if without_disposition and flags.get("current_route_bound_disposition") is True:
            continue
        if sha256 in seen:
            raise ValueError(f"duplicate selected SHA-256 in evidence: {sha256}")
        seen.add(sha256)
        selected.append(identity)
    return selected


def work_item(identity: dict[str, Any], candidates: dict[str, list[Candidate]]) -> dict[str, Any]:
    sha256 = identity["sha256"].lower()
    flags = identity.get("evidence") if isinstance(identity.get("evidence"), dict) else {}
    routes = flags.get("routes", [])
    routes = list(routes) if isinstance(routes, list) else []
    records = identity.get("index_records", [])
    records = list(records) if isinstance(records, list) else []
    attempts: list[dict[str, str]] = []
    for candidate in candidates.get(sha256, []):
        verified_path, receipt = candidate_result(candidate)
        attempts.append(receipt)
        if verified_path is not None:
            return {
                "sha256": sha256,
                "classification": identity.get("classification"),
                "routes": routes,
                "index_records": records,
                "verified_path": verified_path,
                "local_evidence_status": VERIFIED,
                "candidate_attempts": attempts,
            }
    if not attempts:
        status = NO_CANDIDATE
    elif all(attempt["status"] in {"root_unavailable", "path_unavailable_or_unreadable", "unsafe_inventory_path", "nonregular_file"}
             for attempt in attempts):
        status = UNAVAILABLE
    else:
        status = MISMATCH
    return {
        "sha256": sha256,
        "classification": identity.get("classification"),
        "routes": routes,
        "index_records": records,
        "verified_path": None,
        "local_evidence_status": status,
        "candidate_attempts": attempts,
    }


def reject_output_collision(output: Path, evidence: Path, specifications: list[list[str]]) -> Path:
    parent = output.parent.resolve(strict=True)
    if not parent.is_dir():
        raise ValueError(f"output parent directory does not exist: {parent}")
    # Do not resolve the final component: doing so would turn an output alias
    # into its target, allowing a `.json` symlink to overwrite a source file.
    destination = parent / output.name
    if destination.suffix.lower() != ".json":
        raise ValueError("output must have a .json extension")
    if destination.is_symlink():
        raise ValueError("refusing a symbolic-link output destination")
    if destination.exists() and not destination.is_file():
        raise ValueError("output destination is not a regular file")
    protected = {evidence.resolve(strict=True)}
    protected.update(Path(inventory).resolve(strict=True) for _, inventory in specifications)
    if destination in protected:
        raise ValueError("output path collides with an input JSON file")
    if destination.exists() and any(destination.samefile(source) for source in protected):
        raise ValueError("output path aliases an input JSON file")
    return destination


def main() -> None:
    arguments = parse_arguments()
    evidence = arguments.evidence.resolve(strict=True)
    output = reject_output_collision(arguments.output, evidence, arguments.local_inventory)
    payload = json.loads(evidence.read_text(encoding="utf-8"))
    selected = select_identities(payload, set(arguments.classification), arguments.without_current_disposition)
    candidates, rows_read = load_candidates(arguments.local_inventory)
    with ThreadPoolExecutor(max_workers=arguments.workers) as pool:
        items = list(pool.map(lambda identity: work_item(identity, candidates), selected))
    counts = Counter(item["local_evidence_status"] for item in items)
    result = {
        "summary": {
            "selected_identities": len(items),
            "verified_identities": counts[VERIFIED],
            "unverified_identities": len(items) - counts[VERIFIED],
            "local_inventory_sources": len(arguments.local_inventory),
            "local_inventory_rows": rows_read,
            "status_counts": dict(sorted(counts.items())),
        },
        "selection": {
            "classifications": sorted(set(arguments.classification)),
            "without_current_route_bound_disposition": arguments.without_current_disposition,
        },
        "identities": items,
    }
    write_json(output, result)
    print(json.dumps(result["summary"], ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
