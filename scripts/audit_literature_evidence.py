#!/usr/bin/env python3
"""Report source-index classification separately from recorded review evidence.

This audit deliberately does not alter the literature-review queue.  In
particular, an ``installed`` record denotes an adopted local route, not an
assertion that its source requires an independent proof review.  The optional
output is intended for a private work directory because it contains source
and archive paths.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

from build_literature_review_queue import (
    INACTIVE_STATES,
    SKILL_PATTERN,
    STATE_ORDER,
    read_archives,
    recorded_outcome,
    skill_fingerprint,
)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument(
        "--inventory", type=Path, action="append", required=True,
        help="Local JSON archive inventory; repeat to combine namespaces.",
    )
    parser.add_argument(
        "--output", type=Path,
        help="Private JSON identity-level evidence output (contains local paths).",
    )
    return parser.parse_args()


def optional_assets(repository: Path) -> dict[str, list[dict[str, str]]]:
    assets: dict[str, list[dict[str, str]]] = defaultdict(list)
    manifest = json.loads((repository / "provenance/optional-assets.json").read_text())
    for entry in manifest["skills"]:
        for asset in entry["assets"]:
            if asset.get("source_present") and asset.get("sha256"):
                assets[asset["sha256"]].append(
                    {"skill": entry["skill"], "path": asset["path"]}
                )
    return assets


def routes_for(repository: Path, group) -> list[str]:
    """Return repository-present SKILL.md routes cited by indexed evidence."""
    return sorted({
        match
        for item in group
        for line in item.evidence.splitlines()
        if not line.startswith(("- 复核处置。", "- 处置依据。"))
        for match in SKILL_PATTERN.findall(line)
        if (repository / "skills" / match / "SKILL.md").is_file()
    })


def preferred_state(group) -> str:
    return min(
        (item.classification or "unknown" for item in group),
        key=lambda state: STATE_ORDER.get(state, 99),
    )


def evidence_flags(repository: Path, state: str, group, fingerprint) -> dict[str, object]:
    routes = routes_for(repository, group)
    outcome = recorded_outcome(state, group, routes, fingerprint)
    openai_installed = state == "installed" and any(item.collection == "openai" for item in group)
    return {
        "dated_scope_review": any(item.reviewed_at is not None for item in group),
        "explicit_disposition": any(item.review_disposition is not None for item in group),
        "current_route_bound_disposition": (
            outcome is not None and outcome[1] == "route-bound-review"
        ),
        "current_legacy_scope_review": (
            outcome is not None and outcome[1] == "existing-reviewed-scope"
        ),
        "dependency_rechecked": any(item.dependency_rechecked for item in group),
        "adoption_recorded": any(item.adoption_recorded for item in group),
        "openai_installed_adoption": openai_installed,
        # This is a policy marker, rather than a deficit or a review action.
        "independent_proof_review_required": False if openai_installed else None,
        "routes": routes,
        "route_bound_disposition": outcome[0] if outcome else None,
        "disposition_evidence_kind": outcome[1] if outcome else None,
    }


def increment(bucket: Counter, flags: dict[str, object]) -> None:
    bucket["classified"] += 1
    for field in (
        "dated_scope_review", "explicit_disposition", "current_route_bound_disposition",
        "current_legacy_scope_review", "dependency_rechecked", "adoption_recorded",
        "openai_installed_adoption",
    ):
        if flags[field]:
            bucket[field] += 1


def main() -> None:
    arguments = parse_arguments()
    repository = arguments.repository.resolve()
    inventories = [path.resolve() for path in arguments.inventory]
    archive = read_archives(inventories)
    assets = optional_assets(repository)

    sys.path.insert(0, str(repository / "skills/math-research/scripts"))
    from find_literature_source import COLLECTIONS, current_records, source_occurrences

    records = defaultdict(list)
    for (sha256, _), item in current_records(list(source_occurrences(list(COLLECTIONS)))).items():
        records[sha256].append(item)

    fingerprints: dict[str, str] = {}

    def fingerprint(name: str) -> str:
        if name not in fingerprints:
            fingerprints[name] = skill_fingerprint(repository, name)
        return fingerprints[name]

    by_state: dict[str, Counter] = defaultdict(Counter)
    totals = Counter()
    private_identities = []
    for sha256, files in sorted(archive.items()):
        group = records.get(sha256, [])
        if not group:
            if all(kind == "project-artifact" for kind in files.values()):
                totals["registered_project_artifact"] += 1
                kind = "registered-project-artifact"
            elif sha256 in assets:
                totals["registered_local_asset"] += 1
                kind = "registered-local-asset"
            else:
                totals["unmatched"] += 1
                kind = "unmatched"
            private_identities.append({
                "sha256": sha256, "archive_paths": sorted(files), "kind": kind,
                "index_records": [],
            })
            continue

        state = preferred_state(group)
        flags = evidence_flags(repository, state, group, fingerprint)
        increment(by_state[state], flags)
        increment(totals, flags)
        if state in INACTIVE_STATES:
            totals["inactive_classified"] += 1
            if not flags["dated_scope_review"]:
                totals["inactive_without_dated_scope_review"] += 1
            if not flags["explicit_disposition"]:
                totals["inactive_without_explicit_disposition"] += 1
        private_identities.append({
            "sha256": sha256,
            "archive_paths": sorted(files),
            "kind": "indexed",
            "classification": state,
            "evidence": flags,
            "index_records": [{
                "collection": item.collection,
                "classification": item.classification,
                "review_scope": item.review_scope,
                "reviewed_at": item.reviewed_at.isoformat() if item.reviewed_at else None,
                "review_disposition": item.review_disposition,
                "reviewed_routes": dict(item.reviewed_routes),
                "dependency_rechecked": item.dependency_rechecked,
                "adoption_recorded": item.adoption_recorded,
                "index_path": str(item.path.relative_to(repository / "skills")),
                "line": item.line,
            } for item in sorted(group, key=lambda item: item.collection)],
        })

    summary = {
        "archive_distinct": len(archive),
        # Preserve the queue's broad accounting meaning: every archive identity
        # except an unmatched source is classified/accounted for.  The more
        # precise source-only value deliberately excludes local assets and
        # project artifacts, which have no paper-review disposition.
        "classified_archive_identities": len(archive) - totals["unmatched"],
        "source_classified_identities": totals["classified"],
        "indexed_archive_identities": totals["classified"],
        "registered_project_artifacts": totals["registered_project_artifact"],
        "registered_local_assets": totals["registered_local_asset"],
        "unmatched_archive_identities": totals["unmatched"],
        "evidence_counts": {
            field: totals[field] for field in (
                "dated_scope_review", "explicit_disposition", "current_route_bound_disposition",
                "current_legacy_scope_review", "dependency_rechecked", "adoption_recorded",
                "openai_installed_adoption",
            )
        },
        "inactive_evidence_absence": {
            field: totals[field] for field in (
                "inactive_classified", "inactive_without_dated_scope_review",
                "inactive_without_explicit_disposition",
            )
        },
        "classification_evidence_counts": {
            state: {field: count for field, count in sorted(counter.items())}
            for state, counter in sorted(by_state.items())
        },
        "policy": {
            "installed_is_adoption_not_independent_proof_review": True,
            "openai_installed_independent_proof_review_required": False,
            "evidence_absence_is_not_a_follow_up_queue": True,
        },
    }
    if arguments.output is not None:
        output = arguments.output.resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps({"summary": summary, "identities": private_identities},
                                     ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
