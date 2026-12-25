#!/usr/bin/env python3
"""Sync the publish queue manifest from the fundamentals repository.

The source of truth for personally organized problems is
whale5500d/fundamentals under
06_Programing_Language/03_Algorithms/03_알고리즘/.
A problem is a folder containing a non-empty 01_docstring.py.
Only such problem folders are queued: other fundamentals commits
(docs, notes, other topics) never enter the queue.

queue/ holds only manifest.txt, one problem path per line relative
to the fundamentals algorithm root (== relative to problems/ here).
New problems found in fundamentals that are neither published in
problems/ nor already queued are inserted in sorted (structure)
order. Queued entries whose source folder disappeared from
fundamentals are dropped so the weekly publish cannot stall.
Any other files under queue/ are removed.

Prints newly queued entries, one per line.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue"
PROBLEMS = ROOT / "problems"
MANIFEST = QUEUE / "manifest.txt"

FUNDAMENTALS_DIR = Path(os.environ.get("FUNDAMENTALS_DIR", ROOT / ".fundamentals"))
ALGORITHM_PREFIX = Path(
    os.environ.get(
        "FUNDAMENTALS_ALGORITHM_PREFIX",
        "06_Programing_Language/03_Algorithms/03_알고리즘",
    )
)


def problem_entries(base: Path) -> set[str]:
    """Problem folder paths relative to base (non-empty 01_docstring.py)."""
    entries = set()
    if not base.exists():
        return entries
    for docstring in base.rglob("01_docstring.py"):
        if "__pycache__" in docstring.parts:
            continue
        if docstring.parent == base:
            continue  # root template file, not a problem
        if docstring.stat().st_size == 0:
            continue  # empty placeholder, not yet a problem
        entries.add(docstring.parent.relative_to(base).as_posix())
    return entries


def read_manifest() -> list[str]:
    if not MANIFEST.exists():
        return []
    return [
        line.strip()
        for line in MANIFEST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]


def clean_queue() -> None:
    """queue/ keeps manifest.txt only."""
    QUEUE.mkdir(parents=True, exist_ok=True)
    for child in QUEUE.iterdir():
        if child.name == "manifest.txt":
            continue
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()
        print(f"removed from queue/: {child.name}", file=sys.stderr)


def main() -> int:
    source_root = FUNDAMENTALS_DIR / ALGORITHM_PREFIX
    if not source_root.exists():
        print(f"fundamentals algorithm root not found: {source_root}", file=sys.stderr)
        return 1

    in_fundamentals = problem_entries(source_root)
    if not in_fundamentals:
        print("no problems found in fundamentals; refusing to sync", file=sys.stderr)
        return 1
    published = problem_entries(PROBLEMS)
    queued = read_manifest()

    kept = []
    for entry in queued:
        if entry in in_fundamentals and entry not in published:
            kept.append(entry)
        else:
            print(f"dropped from queue: {entry}", file=sys.stderr)

    new = sorted(in_fundamentals - published - set(kept))
    merged = sorted(set(kept) | set(new))

    clean_queue()
    MANIFEST.write_text(
        "".join(f"{entry}\n" for entry in merged), encoding="utf-8"
    )
    for entry in new:
        print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
