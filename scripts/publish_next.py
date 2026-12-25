#!/usr/bin/env python3
"""Publish the next queued algorithm problems from fundamentals.

queue/manifest.txt lists problem paths relative to the fundamentals
algorithm root. Each run copies the first N entries (default 4) from
the fundamentals checkout into problems/ at the same relative path
and removes them from the manifest. The latest fundamentals content
is what gets published. Prints published entries, one per line, or
nothing when the queue is empty.
"""
from __future__ import annotations

import argparse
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

SKIP_NAMES = {"__pycache__", ".DS_Store"}


def copy_problem(src: Path, dest: Path) -> int:
    copied = 0
    for path in sorted(src.rglob("*")):
        if any(part in SKIP_NAMES for part in path.parts):
            continue
        if not path.is_file() or path.suffix == ".pyc":
            continue
        if path.stat().st_size == 0:
            continue
        target = dest / path.relative_to(src)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
        copied += 1
    return copied


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--count",
        type=int,
        default=int(os.environ.get("PUBLISH_COUNT", "4")),
        help="how many queued problems to publish (default 4)",
    )
    args = parser.parse_args()
    if args.count < 1:
        print("--count must be at least 1", file=sys.stderr)
        return 1
    if not MANIFEST.exists():
        return 0

    lines = [
        line.strip()
        for line in MANIFEST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if not lines:
        return 0

    entries = lines[: args.count]
    source_root = FUNDAMENTALS_DIR / ALGORITHM_PREFIX

    # Validate everything before copying anything.
    for entry in entries:
        src = source_root / entry
        if not src.is_dir():
            print(f"manifest entry not found in fundamentals: {entry}", file=sys.stderr)
            return 1
        if (PROBLEMS / entry).exists():
            print(f"destination already exists: problems/{entry}", file=sys.stderr)
            return 1

    for entry in entries:
        if copy_problem(source_root / entry, PROBLEMS / entry) == 0:
            print(f"no files copied for: {entry}", file=sys.stderr)
            return 1

    remaining = lines[len(entries) :]
    MANIFEST.write_text(
        "".join(f"{line}\n" for line in remaining), encoding="utf-8"
    )
    for entry in entries:
        print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
