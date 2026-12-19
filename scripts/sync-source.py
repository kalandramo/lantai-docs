#!/usr/bin/env python3
"""Copy the source repository's documented facts into the docs repository."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path


SOURCE_FILES = ("README.md", "CHANGELOG.md")


def git(source_root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(source_root), *args], text=True
    ).strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_file(source_root: Path, output_root: Path, relative: Path) -> dict[str, str]:
    source = source_root / relative
    destination = output_root / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    return {"path": relative.as_posix(), "sha256": sha256(source)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-ref", default="main")
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()

    source_root = args.source_root.resolve()
    output_root = args.output.resolve()
    if not (source_root / ".git").exists():
        raise SystemExit(f"source root is not a git checkout: {source_root}")

    commit = git(source_root, "rev-parse", "HEAD")
    commit_date = git(source_root, "show", "-s", "--format=%cI", "HEAD")

    if output_root.exists():
        for path in output_root.iterdir():
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()
    output_root.mkdir(parents=True, exist_ok=True)

    files: list[dict[str, str]] = []
    missing: list[str] = []
    for filename in SOURCE_FILES:
        relative = Path(filename)
        if (source_root / relative).is_file():
            files.append(copy_file(source_root, output_root, relative))
        else:
            missing.append(relative.as_posix())

    source_docs = source_root / "docs"
    if source_docs.is_dir():
        for source in sorted(source_docs.rglob("*.md")):
            if source.is_file():
                files.append(copy_file(source_root, output_root, source.relative_to(source_root)))

    manifest = {
        "source_repository": "github.com/kalandramo/lantai",
        "source_ref": args.source_ref,
        "source_commit": commit,
        "source_commit_date": commit_date,
        "requested_paths": ["README.md", "CHANGELOG.md", "docs/**/*.md"],
        "missing_paths": missing,
        "files": files,
    }
    manifest_path = (args.manifest or (output_root.parent / "data" / "source-manifest.json")).resolve()
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
