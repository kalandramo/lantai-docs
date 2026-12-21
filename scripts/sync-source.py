#!/usr/bin/env python3
"""Copy the source repository's documented facts into the docs repository."""

from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit


SOURCE_FILES = ("README.md", "CHANGELOG.md")
SPEC_ROOT = Path("spec")
SPEC_SECTION_TITLES = {
    "idea": "想法",
    "spec": "功能规格",
    "acceptance": "验收契约",
    "adr": "架构决策",
    "logs": "工作记录",
}
SPEC_SECTION_TITLES_EN = {
    "idea": "Ideas",
    "spec": "Feature specifications",
    "acceptance": "Acceptance contracts",
    "adr": "Architecture decisions",
    "logs": "Work logs",
}
MARKDOWN_LINK = re.compile(r"(?<!!)\]\(([^)]+)\)")


def git(source_root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(source_root), *args], text=True
    ).strip()


def committed_markdown(source_root: Path, directory: str) -> list[Path]:
    paths = git(source_root, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", directory)
    return [source_root / path for path in paths.split("\0") if path.endswith(".md")]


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


def source_permalink(source_root: Path, source_relative: Path, target: str, commit: str) -> str:
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or parsed.path.startswith("/") or not parsed.path:
        return target

    resolved = Path(posixpath.normpath(
        posixpath.join(source_relative.parent.as_posix(), parsed.path)
    ))
    source_target = source_root / resolved
    kind = "tree" if parsed.path.endswith("/") or source_target.is_dir() else "blob"
    encoded_path = quote(resolved.as_posix(), safe="/._-")
    return urlunsplit((
        "https",
        "github.com",
        f"/kalandramo/lantai/{kind}/{commit}/{encoded_path}",
        parsed.query,
        parsed.fragment,
    ))


def render_spec_page(source_root: Path, source_relative: Path, commit: str) -> str:
    source = source_root / source_relative
    text = source.read_text(encoding="utf-8")
    heading = re.search(r"^#\s+(.+?)\s*$", text, re.MULTILINE)
    title = heading.group(1).strip() if heading else source.stem
    if heading:
        text = text[:heading.start()] + text[heading.end():]

    def rewrite_link(match: re.Match[str]) -> str:
        target = match.group(1)
        return "](" + source_permalink(source_root, source_relative, target, commit) + ")"

    # Preserve fenced command examples and inline code when rewriting links.
    parts = re.split(r"(```[^\n]*\n[\s\S]*?^```[^\n]*$|~~~[^\n]*\n[\s\S]*?^~~~[^\n]*$|`+[^`\n]+`+)", text, flags=re.MULTILINE)
    text = "".join(part if i % 2 else MARKDOWN_LINK.sub(rewrite_link, part)
                   for i, part in enumerate(parts)).lstrip()
    metadata = (
        "---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"description: {json.dumps('源文件：' + source_relative.as_posix(), ensure_ascii=False)}\n"
        "type: docs\n"
        f"aliases: [{json.dumps('/zh-cn/spec/source/' + source_relative.relative_to(SPEC_ROOT).with_suffix('').as_posix().replace('/index', '/contract-index').lower() + '/', ensure_ascii=False)}]\n"
        "---\n\n"
    )
    origin = source_permalink(source_root, source_relative, source_relative.name, commit)
    return metadata + f"源文件：[{source_relative.as_posix()}]({origin}) · 提交：`{commit}`。\n\n" + text


def sync_spec_pages(source_root: Path, output_root: Path, commit: str) -> list[str]:
    if output_root.exists():
        for path in output_root.iterdir():
            if path.is_dir():
                shutil.rmtree(path)
            elif path.name not in {"_index.zh-cn.md", "_index.en.md"}:
                path.unlink()
    output_root.mkdir(parents=True, exist_ok=True)

    source_spec_root = source_root / SPEC_ROOT
    synced: list[str] = []
    for source in committed_markdown(source_root, "spec"):
        if not source.is_file():
            continue
        relative = source.relative_to(source_spec_root)
        if relative.name == "index.md":
            relative = relative.with_name("contract-index.md")
        destination = output_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(
            render_spec_page(source_root, source.relative_to(source_root), commit),
            encoding="utf-8",
        )
        synced.append(relative.as_posix())

    for section, title in SPEC_SECTION_TITLES.items():
        if any(path.startswith(section + "/") for path in synced):
            section_index = output_root / section / "_index.zh-cn.md"
            section_index.parent.mkdir(parents=True, exist_ok=True)
            section_index.write_text(
                "---\n"
                f"title: {json.dumps(title, ensure_ascii=False)}\n"
                f"description: {json.dumps('兰台源码 spec/' + section + '/ 目录的同步文档。', ensure_ascii=False)}\n"
                "type: docs\n"
                f"aliases: [/zh-cn/spec/source/{section}/]\n"
                "---\n\n"
                f"此目录同步自兰台源码仓 spec/{section}/。页面内容以各 Markdown 文件为准。\n",
                encoding="utf-8",
            )
            section_index.with_name("_index.en.md").write_text(
                "---\n"
                f"title: {json.dumps(SPEC_SECTION_TITLES_EN[section], ensure_ascii=False)}\n"
                f"description: {json.dumps('Lantai spec/' + section + '/ source documents.', ensure_ascii=False)}\n"
                "type: docs\n"
                "---\n\n"
                "The authoritative source documents in this section are currently maintained in Simplified Chinese. "
                f"Browse the [Chinese section](/zh-cn/spec/{section}/).\n",
                encoding="utf-8",
            )
    directories = set()
    for page in output_root.rglob("*.md"):
        directory = page.parent
        while directory != output_root:
            directories.add(directory)
            directory = directory.parent
    for directory in sorted(directories):
        section_index = directory / "_index.zh-cn.md"
        if not section_index.exists():
            section_index.write_text(
                "---\n" + f"title: {json.dumps(directory.name, ensure_ascii=False)}\n"
                + "type: docs\n---\n", encoding="utf-8"
            )
    return synced


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-ref", default="main")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--spec-content-output", type=Path, default=Path("content/spec"))
    args = parser.parse_args()

    source_root = args.source_root.resolve()
    output_root = args.output.resolve()
    if not (source_root / ".git").exists():
        raise SystemExit(f"source root is not a git checkout: {source_root}")

    commit = git(source_root, "rev-parse", "HEAD")
    commit_date = git(source_root, "show", "-s", "--format=%cI", "HEAD")
    dirty = git(source_root, "status", "--porcelain", "--untracked-files=all", "--", *SOURCE_FILES, "docs", "spec")
    if dirty:
        raise SystemExit("Source documentation has uncommitted changes; use a clean checkout of the desired commit.")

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
        for source in committed_markdown(source_root, "docs"):
            if source.is_file():
                files.append(copy_file(source_root, output_root, source.relative_to(source_root)))

    source_spec = source_root / SPEC_ROOT
    if source_spec.is_dir():
        for source in committed_markdown(source_root, "spec"):
            if source.is_file():
                files.append(copy_file(source_root, output_root, source.relative_to(source_root)))

    synced_spec_pages = sync_spec_pages(source_root, args.spec_content_output.resolve(), commit)

    manifest = {
        "source_repository": "github.com/kalandramo/lantai",
        "source_ref": args.source_ref,
        "source_commit": commit,
        "source_commit_date": commit_date,
        "requested_paths": ["README.md", "CHANGELOG.md", "docs/**/*.md", "spec/**/*.md"],
        "missing_paths": missing,
        "files": files,
    }
    manifest_path = (args.manifest or (output_root.parent / "data" / "source-manifest.json")).resolve()
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Synced {len(synced_spec_pages)} spec pages from {commit}.")


if __name__ == "__main__":
    main()
