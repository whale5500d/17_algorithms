#!/usr/bin/env python3
"""Publish the next queued algorithm problem.

queue/manifest.txt lists one entry per line: a path relative to queue/,
which may be a file or a directory (one problem). Each run moves the
first entry to problems/ preserving its relative path and removes the
line from the manifest. Prints the published entry name, or nothing
when the queue is empty.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue"
PROBLEMS = ROOT / "problems"
MANIFEST = QUEUE / "manifest.txt"


def main() -> int:
    if not MANIFEST.exists():
        return 0
    lines = [
        line.strip()
        for line in MANIFEST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if not lines:
        return 0

    entry = lines[0]
    src = QUEUE / entry
    if not src.exists():
        print(f"manifest entry not found: {entry}", file=sys.stderr)
        return 1

    dest = PROBLEMS / entry
    if dest.exists():
        print(f"destination already exists: {dest}", file=sys.stderr)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dest))

    remaining = lines[1:]
    MANIFEST.write_text(
        "".join(f"{line}\n" for line in remaining), encoding="utf-8"
    )
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
