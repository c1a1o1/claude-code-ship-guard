#!/usr/bin/env python3
"""PostToolUse secret scanner for Claude Code.

Reads either:
  - Claude Code hook JSON on stdin (inspects tool_input.file_path / new_string / content), or
  - One or more file paths passed as CLI arguments.

Exits 0 if clean, exits 2 with matched rule names (never printing raw secret values) on hit.
"""
import json
import os
import re
import sys

PATTERNS = [
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github_pat", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("openai_api_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{24,}\b")),
    ("anthropic_api_key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("stripe_live_key", re.compile(r"\bsk_live_[A-Za-z0-9]{16,}\b")),
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
]


def scan_text(text, label):
    hits = []
    for name, pat in PATTERNS:
        if pat.search(text):
            hits.append(f"{label}: {name}")
    return hits


def main(argv):
    hits = []
    if len(argv) > 1:
        for fp in argv[1:]:
            if os.path.isfile(fp):
                with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                    hits.extend(scan_text(f.read(), fp))
    else:
        raw = sys.stdin.read().strip()
        if not raw:
            return 0
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            hits.extend(scan_text(raw, "stdin"))
        else:
            ti = payload.get("tool_input") if isinstance(payload, dict) else None
            if isinstance(ti, dict):
                for key in ("content", "new_string", "text"):
                    val = ti.get(key)
                    if isinstance(val, str) and val:
                        hits.extend(scan_text(val, f"tool_input.{key}"))
                fp = ti.get("file_path")
                if isinstance(fp, str) and os.path.isfile(fp):
                    with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                        hits.extend(scan_text(f.read(), fp))

    if hits:
        sys.stderr.write("SECRET_SCAN_BLOCKED:\n" + "\n".join(hits) + "\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
