"""Generate a private archive inventory with one SHA-256 and size per PDF."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
import json
import os
import re
from pathlib import Path
from tempfile import NamedTemporaryFile


def file_stamp(stat: os.stat_result) -> tuple[int, int, int, int, int]:
    return stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns


def fingerprint(root: Path, path: Path) -> dict[str, str | int]:
    if not path.resolve(strict=True).is_relative_to(root):
        raise ValueError(f"PDF path escapes the archive root: {path}")
    with path.open("rb") as stream:
        opened = os.fstat(stream.fileno())
        initial = file_stamp(opened)
        digest = file_digest(stream, "sha256").hexdigest()
        if initial != file_stamp(os.fstat(stream.fileno())) or initial != file_stamp(path.stat()):
            raise ValueError(f"PDF changed during inventory: {path}")
    return {"path": path.relative_to(root).as_posix(), "sha256": digest, "bytes": opened.st_size}


def raise_traversal_error(error: OSError) -> None:
    raise error


def build_inventory(root: Path, workers: int) -> list[dict[str, str | int]]:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"archive root is not a directory: {root}")
    paths = sorted(
        Path(directory) / filename
        for directory, _, filenames in os.walk(root, onerror=raise_traversal_error)
        for filename in filenames
        if Path(filename).suffix.lower() == ".pdf"
    )
    if not paths:
        raise ValueError(f"no PDFs found: {root}")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(lambda path: fingerprint(root, path), paths))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--namespace", help="Stable label to prefix to each relative path.")
    arguments = parser.parse_args()
    if arguments.workers < 1:
        parser.error("--workers must be positive")
    if arguments.output.suffix.lower() != ".json":
        parser.error("output must have a .json extension")

    namespace = arguments.namespace
    if namespace is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", namespace):
        parser.error("--namespace requires one label of ASCII letters, digits, dots, underscores or hyphens")
    inventory = build_inventory(arguments.archive, arguments.workers)
    if namespace is not None:
        for row in inventory:
            row["path"] = f"{namespace}/{row['path']}"
    destination = arguments.output
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=destination.parent,
                            prefix=f".{destination.name}.", delete=False) as temporary:
        staged = Path(temporary.name)
        try:
            json.dump(inventory, temporary, ensure_ascii=False, indent=2)
            temporary.write("\n")
            temporary.close()
            staged.replace(destination)
        finally:
            staged.unlink(missing_ok=True)
    print(json.dumps({"pdf_paths": len(inventory),
                      "identities": len({row["sha256"] for row in inventory}),
                      "bytes": sum(int(row["bytes"]) for row in inventory)}))


if __name__ == "__main__":
    main()
