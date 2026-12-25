#!/usr/bin/env python3
"""Send Discord messages only when algorithm problem code is added.

Two modes:
- ENTRIES set (weekly publish): one message per published problem.
- Otherwise (push workflow): one message when the push adds problem
  code, where problem code = source files outside automation/infra
  paths (.github/, scripts/, queue/). Docs, README, workflow and
  script changes therefore never notify. Covers BaekjoonHub/LeetHub
  solution commits and manual problem commits.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

CODE_EXTS = {".py", ".java", ".cpp", ".cc", ".c", ".js", ".ts", ".kt", ".go", ".rs", ".swift", ".rb", ".php", ".cs"}
EXCLUDE_PREFIXES = (".github/", "scripts/", "queue/")


def changed_files():
    override = os.environ.get("CHANGED_FILES")
    if override:
        return [line.strip() for line in override.splitlines() if line.strip()]
    before = os.environ.get("BEFORE", "")
    after = os.environ.get("AFTER", "HEAD")
    if before and set(before) != {"0"}:
        rng = f"{before}..{after}"
    else:
        rng = f"{after}~1..{after}"
    # -z: NUL-separated raw paths. Without it git quotes non-ASCII
    # (Korean) paths, which would hide problem files from the filter.
    out = subprocess.run(
        ["git", "diff", "--name-only", "-z", rng],
        capture_output=True, text=True, check=True,
    )
    return [name for name in out.stdout.split("\0") if name]


def is_problem_code(path):
    if path.startswith(EXCLUDE_PREFIXES):
        return False
    _, dot, ext = path.rpartition(".")
    return bool(dot) and ("." + ext.lower()) in CODE_EXTS


def send(content):
    payload = {"content": content}
    if os.environ.get("DRY_RUN") == "1":
        print(json.dumps(payload, ensure_ascii=False))
        return 0
    webhook = os.environ.get("DISCORD_WEBHOOK_URL", "")
    if not webhook:
        print("DISCORD_WEBHOOK_URL secret is not set.", file=sys.stderr)
        return 1
    req = urllib.request.Request(
        webhook,
        data=json.dumps(payload).encode("utf-8"),
        # Discord/Cloudflare rejects the default Python-urllib User-Agent (403).
        headers={
            "Content-Type": "application/json",
            "User-Agent": "17-algorithms-notify/1.0 (+https://github.com/whale5500d/17_algorithms)",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            print(f"Discord notification sent (HTTP {resp.status}).")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:500]
        print(f"Discord webhook failed (HTTP {e.code}): {body}", file=sys.stderr)
        return 1
    return 0


def main():
    commit_url = os.environ.get("COMMIT_URL", "")
    entries = [
        line.strip()
        for line in os.environ.get("ENTRIES", "").splitlines()
        if line.strip()
    ]
    if entries:
        for entry in entries:
            content = f"🧩 알고리즘 문제가 올라왔어요: {entry}"
            if commit_url:
                content += f"\n{commit_url}"
            result = send(content)
            if result != 0:
                return result
        return 0

    files = changed_files()
    matched = [f for f in files if is_problem_code(f)]
    if not matched:
        print("No algorithm problem code in this push. Skipping Discord notification.")
        return 0

    commit_message = os.environ.get("HEAD_COMMIT_MESSAGE", "").splitlines()[0] if os.environ.get("HEAD_COMMIT_MESSAGE") else ""
    content = "🧩 알고리즘 문제가 올라왔어요"
    if commit_message:
        content += f": {commit_message}"
    if commit_url:
        content += f"\n{commit_url}"
    return send(content)


if __name__ == "__main__":
    sys.exit(main())
