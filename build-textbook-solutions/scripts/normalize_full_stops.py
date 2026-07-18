#!/usr/bin/env python3
"""Normalize Chinese and full-width sentence stops to ASCII periods."""

from __future__ import annotations

import argparse
from pathlib import Path


TEXT_SUFFIXES = {
    ".tex",
    ".md",
    ".bib",
    ".json",
    ".yaml",
    ".yml",
    ".py",
    ".ps1",
    ".txt",
}
SKIP_PARTS = {".git", "__pycache__", "build", "output", "work"}
REPLACEMENTS = {"\u3002": ".", "\uff0e": ".", "\uff61": ".", "\ufe52": "."}


def candidates(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file()
        and path.suffix.lower() in TEXT_SUFFIXES
        and not any(part in SKIP_PARTS for part in path.relative_to(root).parts)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument(
        "--check",
        action="store_true",
        help="report remaining non-ASCII full stops without changing files",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    changed_files = 0
    replaced = 0
    remaining: list[str] = []
    for path in candidates(root):
        text = path.read_text(encoding="utf-8")
        count = sum(text.count(old) for old in REPLACEMENTS)
        if not count:
            continue
        relative = path.relative_to(root).as_posix()
        if args.check:
            remaining.append(f"{relative}: {count}")
            continue
        normalized = text
        for old, new in REPLACEMENTS.items():
            normalized = normalized.replace(old, new)
        path.write_text(normalized, encoding="utf-8", newline="\n")
        changed_files += 1
        replaced += count

    if args.check:
        if remaining:
            print("\n".join(remaining))
            print(f"non-ASCII full stops remain in {len(remaining)} files")
            return 1
        print("full-stop check: OK (zero U+3002/U+FF0E/U+FF61/U+FE52)")
        return 0

    print(f"normalized {replaced} full stops in {changed_files} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
