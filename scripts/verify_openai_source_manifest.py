#!/usr/bin/env python3
"""Generate and verify the public, path-free OpenAI source manifest.

The OpenAI source pages are readable by people but were previously generated
from a private audit ledger.  This command turns their public identity and
routing fields into a stable manifest and checks that the Markdown pages, the
manifest, and (when supplied) a private frozen audit agree.  It deliberately
does not read or emit local PDF paths, extracted text, or PDF contents.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from collections import Counter
from typing import Any


EXPECTED_SOURCE_COUNT = 763
OPENAI_COMMIT = re.compile(
    r"^https://raw\.githubusercontent\.com/openai/math/([0-9a-f]{40})/preprints/.+\.pdf$"
)
OFFICIAL_CDN = re.compile(r"^https://cdn\.openai\.com/pdf/.+\.pdf$")
SHA256 = re.compile(r"(?<![a-f0-9])[a-f0-9]{64}(?![a-f0-9])", re.IGNORECASE)
MARKDOWN_LINK = re.compile(r"^\[([^\]]+)\]\(([^()\s]+)\)$")
ROUTE_LINK = re.compile(r"\]\(\.\./\.\./\.\./([^()\s]+)\)")

CATEGORIES = {
    "installed": "已安装构件",
    "scoped-reference": "限定参考",
    "candidate": "待蒸馏构件",
    "held": "待整理来源",
    "version-only": "仅版本或题录核对",
    "adjacent": "邻近材料",
    "pending": "待标构件位置",
    "archive": "历史版本或状态待确认",
}


class ManifestError(ValueError):
    """A public index, manifest, or optional audit disagrees."""


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical_json(value)).hexdigest()


def identity_digest(sources: list[dict[str, Any]]) -> str:
    values = "\n".join(sorted(source["sha256"] for source in sources)) + "\n"
    return hashlib.sha256(values.encode("ascii")).hexdigest()


def unescape_markdown(value: str) -> str:
    value = html.unescape(value)
    value = re.sub(r"\\([\[\]\\|])", r"\1", value)
    return " ".join(value.split())


def cells_from_row(line: str, path: Path, line_number: int) -> list[str] | None:
    if not line.startswith("| ") or line.startswith("| ---"):
        return None
    cells = line.strip()[1:-1].split(" | ")
    if len(cells) != 5:
        return None
    return [cell.strip() for cell in cells]


def title_and_url(value: str) -> tuple[str, str | None]:
    matched = MARKDOWN_LINK.fullmatch(value)
    if matched is None:
        return unescape_markdown(value), None
    return unescape_markdown(matched.group(1)), html.unescape(matched.group(2))


def public_routes(note: str, repository: Path) -> tuple[list[str], list[str]]:
    skills: list[str] = []
    references: list[str] = []
    for target in ROUTE_LINK.findall(note):
        target = html.unescape(target)
        if ".." in target.split("/"):
            raise ManifestError(f"unsafe public route: {target}")
        route = Path(target)
        if route.name == "SKILL.md" and len(route.parts) == 2:
            skill = route.parts[0]
            if not (repository / "skills" / route).is_file():
                raise ManifestError(f"missing skill route: {target}")
            skills.append(skill)
        elif len(route.parts) >= 3 and route.parts[1] in {"references", "scripts"}:
            if not (repository / "skills" / route).is_file():
                raise ManifestError(f"missing public component route: {target}")
            references.append(route.as_posix())
    return sorted(set(skills)), sorted(set(references))


def parse_source_pages(repository: Path) -> tuple[list[dict[str, Any]], dict[str, int]]:
    directory = repository / "skills/math-research/references/openai-sources"
    result: list[dict[str, Any]] = []
    category_counts: Counter[str] = Counter()
    seen: dict[str, str] = {}
    for category, label in CATEGORIES.items():
        path = directory / f"{category}.md"
        if not path.is_file():
            raise ManifestError(f"missing public source page: {path.relative_to(repository)}")
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            cells = cells_from_row(line, path, line_number)
            if cells is None:
                continue
            sha = SHA256.search(cells[2])
            if sha is None:
                continue
            if cells[3] != label:
                raise ManifestError(
                    f"classification label mismatch at {path.relative_to(repository)}:{line_number}"
                )
            source_hash = sha.group(0).lower()
            if source_hash in seen:
                raise ManifestError(
                    f"duplicate source identity {source_hash} in {seen[source_hash]} and "
                    f"{path.relative_to(repository)}:{line_number}"
                )
            seen[source_hash] = f"{path.relative_to(repository)}:{line_number}"
            title, official_pdf = title_and_url(cells[1])
            status = unescape_markdown(cells[2].split("<br>", 1)[1]) if "<br>" in cells[2] else ""
            if not status:
                raise ManifestError(f"missing public inventory status at {path.relative_to(repository)}:{line_number}")
            if official_pdf is not None and not (OPENAI_COMMIT.fullmatch(official_pdf) or OFFICIAL_CDN.fullmatch(official_pdf)):
                raise ManifestError(f"non-canonical official PDF URL at {path.relative_to(repository)}:{line_number}")
            skill_routes, component_references = public_routes(cells[4], repository)
            result.append(
                {
                    "sha256": source_hash,
                    "family": unescape_markdown(cells[0]),
                    "title": title,
                    "status": status,
                    "official_pdf": official_pdf,
                    "classification": category,
                    "skill_routes": skill_routes,
                    "component_references": component_references,
                }
            )
            category_counts[category] += 1
    if len(result) != EXPECTED_SOURCE_COUNT:
        raise ManifestError(f"expected {EXPECTED_SOURCE_COUNT} public sources, found {len(result)}")
    return sorted(result, key=lambda item: item["sha256"]), dict(category_counts)


def read_readme_counts(repository: Path) -> dict[str, int]:
    readme = repository / "skills/math-research/references/openai-sources/README.md"
    text = readme.read_text(encoding="utf-8")
    counts: dict[str, int] = {}
    for category, label in CATEGORIES.items():
        matched = re.search(rf"^\| {re.escape(label)} \| (\d+) \| \[{re.escape(category)}\.md\]", text, re.MULTILINE)
        if matched is None:
            raise ManifestError(f"README has no count for {category}")
        counts[category] = int(matched.group(1))
    return counts


def build_manifest(repository: Path) -> dict[str, Any]:
    sources, counts = parse_source_pages(repository)
    readme_counts = read_readme_counts(repository)
    complete_counts = {category: counts.get(category, 0) for category in CATEGORIES}
    if complete_counts != readme_counts:
        raise ManifestError(f"README category counts differ from source pages: {complete_counts} != {readme_counts}")
    commits = sorted(
        {
            matched.group(1)
            for source in sources
            if source["official_pdf"] is not None
            for matched in [OPENAI_COMMIT.fullmatch(source["official_pdf"])]
            if matched is not None
        }
    )
    return {
        "schema": "openai-source-manifest-v1",
        "scope": {
            "source_count": EXPECTED_SOURCE_COUNT,
            "category_counts": complete_counts,
            "identity_list_sha256": identity_digest(sources),
            "canonical_records_sha256": digest(sources),
            "pinned_openai_math_commits": commits,
            "public_fields_only": True,
            "identity_scope": (
                "Each sha256 identifies a byte identity for one local PDF. It is not a DOI, "
                "title-equivalence, version-equivalence, or mathematical-validity claim."
            ),
            "classification_scope": (
                "classification and routes are curated public index metadata. They identify a "
                "bounded method/reference use, not a proof audit of every source conclusion."
            ),
            "excluded_data": ["local PDF paths", "PDF contents", "extracted text", "private audit notes"],
        },
        "sources": sources,
    }


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ManifestError(f"missing manifest: {path}") from error
    except json.JSONDecodeError as error:
        raise ManifestError(f"invalid JSON manifest {path}: {error}") from error
    if not isinstance(value, dict):
        raise ManifestError("manifest must be a JSON object")
    return value


def verify_manifest(manifest: dict[str, Any], expected: dict[str, Any]) -> None:
    if manifest != expected:
        raise ManifestError("manifest does not equal the canonical public source-page projection")


def normalized_title(value: Any) -> str:
    return " ".join(html.unescape(str(value)).split())


def verify_private_inventory(sources: list[dict[str, Any]], inventory_path: Path) -> None:
    try:
        rows = [json.loads(line) for line in inventory_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    except FileNotFoundError as error:
        raise ManifestError(f"missing frozen inventory: {inventory_path}") from error
    if len(rows) != EXPECTED_SOURCE_COUNT:
        raise ManifestError(f"frozen inventory has {len(rows)} rows, expected {EXPECTED_SOURCE_COUNT}")
    by_sha: dict[str, dict[str, Any]] = {}
    for row in rows:
        source_hash = row.get("SHA256")
        if not isinstance(source_hash, str) or SHA256.fullmatch(source_hash) is None:
            raise ManifestError("frozen inventory contains an invalid SHA-256")
        source_hash = source_hash.lower()
        if source_hash in by_sha:
            raise ManifestError(f"duplicate frozen inventory SHA-256: {source_hash}")
        by_sha[source_hash] = row
    public_by_sha = {source["sha256"]: source for source in sources}
    if set(by_sha) != set(public_by_sha):
        raise ManifestError("frozen inventory identity set differs from the public manifest")
    for source_hash, source in public_by_sha.items():
        frozen = by_sha[source_hash]
        frozen_family = str(frozen.get("family", "")) or "未归类"
        if frozen_family != source["family"]:
            raise ManifestError(f"frozen inventory family differs for {source_hash}")
        if str(frozen.get("status", "")) != source["status"]:
            raise ManifestError(f"frozen inventory status differs for {source_hash}")
        if normalized_title(frozen.get("title", "")) != normalized_title(source["title"]):
            raise ManifestError(f"frozen inventory title differs for {source_hash}")
        frozen_url = frozen.get("official_pdf")
        if frozen_url is not None and not isinstance(frozen_url, str):
            raise ManifestError(f"frozen inventory official_pdf is invalid for {source_hash}")
        # Historical sources intentionally suppress their old URLs in the
        # public index.  A listed public URL, in contrast, must match the
        # frozen audit exactly; the hidden historical URL is not emitted.
        if source["official_pdf"] is not None and unquote(frozen_url or "") != unquote(source["official_pdf"]):
            raise ManifestError(f"frozen inventory official_pdf differs for {source_hash}")


def verify_private_queue(sources: list[dict[str, Any]], queue_path: Path) -> None:
    try:
        queue = json.loads(queue_path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ManifestError(f"missing frozen review queue: {queue_path}") from error
    if not isinstance(queue, dict):
        raise ManifestError("frozen review queue must be a JSON object")
    components = queue.get("distilled_components")
    conditional = queue.get("reviewed_conditional_references")
    if not isinstance(components, dict) or not isinstance(conditional, dict):
        raise ManifestError("frozen review queue lacks component or conditional-reference maps")
    installed = {source["sha256"] for source in sources if source["classification"] == "installed"}
    scoped = {source["sha256"] for source in sources if source["classification"] == "scoped-reference"}
    if set(components) != installed:
        raise ManifestError("frozen component map identity set differs from installed source rows")
    if set(conditional) != scoped:
        raise ManifestError("frozen conditional-reference map identity set differs from scoped source rows")


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--write-manifest", action="store_true", help="write the canonical public projection")
    parser.add_argument("--audit-inventory", type=Path, help="optional private frozen inventory to cross-check without publishing")
    parser.add_argument("--audit-queue", type=Path, help="optional private frozen queue to cross-check without publishing")
    return parser.parse_args()


def main() -> None:
    args = arguments()
    repository = args.repository.resolve()
    manifest_path = (args.manifest or repository / "provenance/openai-source-manifest-v1.json").resolve()
    expected = build_manifest(repository)
    if args.write_manifest:
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(expected, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest = load_manifest(manifest_path)
    verify_manifest(manifest, expected)
    if args.audit_inventory is not None:
        verify_private_inventory(expected["sources"], args.audit_inventory.resolve())
    if args.audit_queue is not None:
        verify_private_queue(expected["sources"], args.audit_queue.resolve())
    print(json.dumps({
        "manifest": manifest_path.relative_to(repository).as_posix() if manifest_path.is_relative_to(repository) else str(manifest_path),
        "source_count": expected["scope"]["source_count"],
        "category_counts": expected["scope"]["category_counts"],
        "identity_list_sha256": expected["scope"]["identity_list_sha256"],
        "canonical_records_sha256": expected["scope"]["canonical_records_sha256"],
        "private_inventory_checked": args.audit_inventory is not None,
        "private_queue_checked": args.audit_queue is not None,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except ManifestError as error:
        print(f"openai source manifest verification failed: {error}", file=sys.stderr)
        raise SystemExit(2)
