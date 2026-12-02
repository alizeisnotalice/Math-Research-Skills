"""Build a per-identity literature follow-up queue from the installed indexes.

The queue records the status that is already present in the source index. It
does not treat a version check, a citation, or an associated historical skill
as evidence that a paper supplies a reusable mathematical method.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from hashlib import file_digest, sha256
import json
from pathlib import Path
import re
import sys


STATE_ORDER = {
    name: index for index, name in enumerate(
        [
            "installed", "adopted-local", "existing", "scoped-reference",
            "candidate", "preprint-dependent", "reference", "citation",
            "version-only", "adjacent", "archive", "excluded", "unknown",
        ]
    )
}
INACTIVE_STATES = {"installed", "adopted-local", "archive", "excluded"}
SKILL_PATTERN = re.compile(r"(?<![a-z0-9-])(?:math|probability)-[a-z][a-z0-9-]+")


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("repository", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--inventory",
        type=Path,
        action="append",
        required=True,
        help="Local JSON archive inventory of SHA-256 and PDF paths. Repeat to combine inventories.",
    )
    return parser.parse_args()


def read_archives(inventories: list[Path]) -> dict[str, dict[str, str]]:
    """Combine path occurrences by SHA, letting a paper sighting widen its role."""
    by_hash: dict[str, dict[str, str]] = defaultdict(dict)
    path_hashes: dict[str, str] = {}
    for inventory in inventories:
        rows = json.loads(inventory.read_text())
        if not isinstance(rows, list):
            raise ValueError(f"inventory must contain a list of entries: {inventory.name}")
        for row in rows:
            path, digest = row["path"], row["sha256"]
            kind = row.get("kind", "paper")
            if kind not in {"paper", "project-artifact"}:
                raise ValueError(f"unknown inventory kind for {path}: {kind}")
            if path_hashes.setdefault(path, digest) != digest:
                raise ValueError(f"conflicting identities for archive path {path}; use distinct namespaces")
            if by_hash[digest].get(path) != "paper":
                by_hash[digest][path] = kind
    return by_hash


def source_policy(group) -> str:
    evidence = "\n".join(item.evidence for item in group).casefold()
    if "arxiv" in evidence or "preprint" in evidence or "预印本" in evidence:
        return "preprint-content-requires-scoped-dependency-check"
    if "doi" in evidence or "published" in evidence or "期刊" in evidence:
        return "published-identity-and-citation-check-only"
    return "local-identity-and-scope-check-only"


def promotion_gate(state: str, group, skills: list[str]) -> dict[str, object]:
    evidence = "\n".join(item.evidence for item in group).casefold()
    active_route = bool(skills)
    if state == "existing":
        reasons = []
        if not any(item.dependency_rechecked for item in group):
            reasons.append("actual-dependency-not-rechecked")
        if not any(item.review_scope for item in group):
            reasons.append("method-scope-not-recorded")
        if not any(item.reviewed_at for item in group):
            reasons.append("current-review-status-not-recorded")
        action = "recheck-existing-method" if not reasons else "resolve-existing-method-gates"
        return {"action": action, "promotion": "unresolved", "reasons": reasons}
    if state in {"scoped-reference", "candidate", "preprint-dependent", "unknown"}:
        return {
            "action": "check-remaining-conditions",
            "promotion": "scoped-only",
            "reasons": ["full-method-conditions-not-yet-established"],
        }
    if state == "citation":
        return {
            "action": "audit-routed-citation-role" if active_route else "retain-citation-only",
            "promotion": "cite-only",
            "reasons": ([] if active_route else ["no-active-installed-skill-route"]),
        }
    if state == "version-only":
        superseded = "supersed" in evidence or "取代" in evidence or "provenance only" in evidence
        return {
            "action": "retain-version-relation" if superseded else "screen-finite-component",
            "promotion": "version-only",
            "reasons": (["known-superseded-or-provenance-only"] if superseded
                        else ["version-identity-is-not-component-verification"]),
        }
    if state == "adjacent":
        reasons = []
        if "incompatib" in evidence or "不相容" in evidence or "fails" in evidence:
            reasons.append("known-hypothesis-or-consistency-gate")
        if "external" in evidence or "外部" in evidence:
            reasons.append("external-dependency-not-rechecked")
        if "not independently" in evidence or "未独立" in evidence:
            reasons.append("proof-not-independently-rechecked")
        if "background" in evidence or "背景" in evidence:
            reasons.append("background-context-only")
        if not reasons:
            reasons.append("no-reusable-component-recorded")
        return {
            "action": "close-or-screen-adjacent-component",
            "promotion": "no-promote-pending-gates",
            "reasons": reasons,
        }
    raise ValueError(f"unsupported active state: {state}")


def skill_fingerprint(repository: Path, name: str) -> str:
    """Digest installed resources, excluding ledgers used to store reviews."""
    root = repository / "skills" / name
    review_ledgers = {
        "math-euler-constant-irrationality": "references/source-scope-gamma.md",
        "math-research": "references/openai-sources/review-dispositions.md",
    }
    ledger_records = tuple(label.encode() for label in ("- 复核记录。", "- 复核处置。", "- 处置依据。"))
    digest = sha256()
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if path.is_file() and "__pycache__" not in path.parts and relative != review_ledgers.get(name):
            digest.update(relative.encode())
            digest.update(b"\0")
            with path.open("rb") as stream:
                if name == "math-research" and relative.startswith("references/") and path.suffix == ".md":
                    # A review may route to this very skill. Dated receipts
                    # must not enter the digest that they contain.
                    content = b"\n".join(line for line in stream.read().splitlines()
                                         if line.strip() and not line.startswith(ledger_records))
                    digest.update(sha256(content).digest())
                else:
                    digest.update(file_digest(stream, "sha256").digest())
    return digest.hexdigest()


def recorded_outcome(state, group, routes, fingerprint):
    """Only close the dated role actually reviewed and bound to the current routes."""
    typed = [item for item in group if item.review_disposition is not None]
    options = [item for item in typed if item.classification == state]
    for item in options:
        bound = tuple(name for name, _ in item.reviewed_routes)
        if item.review_disposition in {"adopted-component-rechecked", "adopted-statement-rechecked", "adopted-citation-rechecked"}:
            if not bound or not set(bound).issubset(routes):
                continue
        elif bound != tuple(routes):
            continue
        if all(fingerprint(name) == digest for name, digest in item.reviewed_routes):
            return item.review_disposition, "route-bound-review", item
    if typed or routes or state not in {"citation", "adjacent"}:
        return None
    # Earlier source ledgers already contain explicit dated role reviews.
    # Preserve them only if the same scoped disposition holds in every
    # indexed collection and none of those collections is an active route.
    scope = {"citation": "citation", "adjacent": "context"}[state]
    eligible = []
    for item in group:
        if item.classification != state or item.review_scope != scope or item.reviewed_at is None or item.collection == "active" or item.adoption_recorded or item.dependency_rechecked:
            return None
        marker = f"- 复核记录。{item.reviewed_at.isoformat()}。{state}。{scope}。"
        basis = item.evidence.partition(marker)[2]
        if not basis or not any(line.startswith(("- 本次依据。", "- 引用核对。")) and len(line) > 40
                                for line in basis.splitlines()):
            return None
        eligible.append(item)
    outcome = {"citation": "citation-only", "adjacent": "adjacent-reviewed"}[state]
    return outcome, "existing-reviewed-scope", eligible[0]


def concise(item, repository: Path) -> dict[str, object]:
    return {
        "collection": item.collection,
        "classification": item.classification,
        "review_scope": item.review_scope,
        "last_review": item.reviewed_at.isoformat() if item.reviewed_at else None,
        "index_path": str(item.path.relative_to(repository / "skills")),
        "line": item.line,
        "dependencies_rechecked": item.dependency_rechecked,
        "review_disposition": item.review_disposition,
    }


def main() -> None:
    arguments = parse_arguments()
    repository = arguments.repository.resolve()
    output = arguments.output.resolve()
    inventories = [path.resolve() for path in arguments.inventory]
    archive = read_archives(inventories)

    sys.path.insert(0, str(repository / "skills/math-research/scripts"))
    from find_literature_source import COLLECTIONS, current_records, source_occurrences

    optional_assets = defaultdict(list)
    manifest = json.loads((repository / "provenance/optional-assets.json").read_text())
    for entry in manifest["skills"]:
        for asset in entry["assets"]:
            if asset.get("source_present") and asset.get("sha256"):
                optional_assets[asset["sha256"]].append(
                    {"skill": entry["skill"], "path": asset["path"]}
                )

    records = defaultdict(list)
    for (sha256, _), item in current_records(list(source_occurrences(list(COLLECTIONS)))).items():
        records[sha256].append(item)

    by_status = Counter()
    action_counts = Counter()
    openai_scope = 0
    follow_up_items = []
    local_only_assets = []
    project_artifacts = []
    resolved_items = []
    resolved_counts = Counter()
    fingerprints = {}

    def fingerprint(name):
        if name not in fingerprints:
            fingerprints[name] = skill_fingerprint(repository, name)
        return fingerprints[name]

    for sha256, files in sorted(archive.items()):
        group = records[sha256]
        if not group:
            if all(kind == "project-artifact" for kind in files.values()):
                by_status["registered-project-artifact"] += 1
                project_artifacts.append({"sha256": sha256, "archive_paths": sorted(files)})
            elif sha256 in optional_assets:
                by_status["registered-local-asset"] += 1
                local_only_assets.append(
                    {
                        "sha256": sha256,
                        "archive_paths": sorted(files),
                        "installed_asset_records": optional_assets[sha256],
                    }
                )
            else:
                by_status["unmatched"] += 1
                action = "identify-unindexed-source"
                action_counts[action] += 1
                paths = sorted(files)
                follow_up_items.append(
                    {
                        "sha256": sha256,
                        "title": Path(paths[0]).stem,
                        "archive_paths": paths,
                        "current_state": "unmatched",
                        "source_policy": "local-identity-and-scope-check-only",
                        "skill_routes": [],
                        "follow_up": {
                            "action": action,
                            "promotion": "unresolved",
                            "reasons": ["no-source-index-record"],
                        },
                        "index_records": [],
                    }
                )
            continue

        preferred = min(
            group,
            key=lambda item: STATE_ORDER.get(item.classification or "unknown", 99),
        )
        state = preferred.classification or "unknown"
        by_status[state] += 1
        if any(item.collection == "openai" and item.classification == "scoped-reference" for item in group):
            openai_scope += 1
        if state in INACTIVE_STATES:
            continue

        skills = sorted(
            {
                match
                for item in group
                for line in item.evidence.splitlines()
                if not line.startswith(("- 复核处置。", "- 处置依据。"))
                for match in SKILL_PATTERN.findall(line)
                if (repository / "skills" / match / "SKILL.md").is_file()
            }
        )
        outcome = recorded_outcome(state, group, skills, fingerprint)
        if outcome is not None:
            decision, evidence_type, item = outcome
            resolved_counts[evidence_type + ":" + decision] += 1
            resolved_items.append({"sha256": sha256, "title": item.title, "outcome": decision,
                                   "evidence": evidence_type, "skill_routes": skills,
                                   "index_record": concise(item, repository)})
            continue

        gate = promotion_gate(state, group, skills)
        if any(item.review_disposition for item in group):
            gate["reasons"].append("reviewed-route-or-scope-changed")
        action_counts[gate["action"]] += 1
        follow_up_items.append(
            {
                "sha256": sha256,
                "title": preferred.title,
                "archive_paths": sorted(files),
                "current_state": state,
                "source_policy": source_policy(group),
                "skill_routes": skills,
                "follow_up": gate,
                "index_records": [
                    concise(item, repository) for item in sorted(group, key=lambda row: row.collection)
                ],
            }
        )

    labels = [path.name for path in inventories]
    sources = {"inventory_source": labels[0]} if len(labels) == 1 else {"inventory_sources": labels}
    payload = {
        **sources,
        "archive_distinct": len(archive),
        "indexed_archive_identities": len(archive) - len(local_only_assets) - len(project_artifacts) - by_status["unmatched"],
        "classified_archive_identities": len(archive) - by_status["unmatched"],
        "best_status_counts": dict(sorted(by_status.items())),
        "scoped_openai_archive_identities": openai_scope,
        "follow_up_counts": dict(sorted(action_counts.items())),
        "follow_up_items": follow_up_items,
        "reviewed_role_counts": dict(sorted(resolved_counts.items())),
        "reviewed_role_items": resolved_items,
        "registered_local_assets": local_only_assets,
    }
    if project_artifacts:
        payload["registered_project_artifacts"] = project_artifacts
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(
        json.dumps(
            {key: value for key, value in payload.items()
             if key not in {"follow_up_items", "reviewed_role_items", "registered_local_assets",
                            "registered_project_artifacts"}},
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
