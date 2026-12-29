#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check_json(rel):
    fp = os.path.join(ROOT, rel)
    with open(fp, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict), f"{rel} must be a JSON object"


def check_skill(rel):
    fp = os.path.join(ROOT, rel)
    with open(fp, "r", encoding="utf-8") as f:
        txt = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    assert m, f"{rel} missing YAML frontmatter"
    fm = m.group(1)
    assert "name:" in fm and "description:" in fm, f"{rel} missing name/description"


def main():
    check_json(".claude/settings.json")
    for s in [
        "skills/plan-interview/SKILL.md",
        "skills/tdd-surgical-fix/SKILL.md",
        "skills/session-handoff/SKILL.md",
    ]:
        check_skill(s)

    scanner = os.path.join(ROOT, "hooks/secret-scan.py")
    clean = subprocess.run(
        [sys.executable, scanner],
        input=json.dumps({"tool_input": {"content": "const x = 42;"}}),
        text=True,
        capture_output=True,
    )
    assert clean.returncode == 0, f"clean fixture failed: {clean.returncode} {clean.stderr}"

    fake_key = "sk" + "_live_" + "ABCDEF1234567890abcd"
    dirty = subprocess.run(
        [sys.executable, scanner],
        input=json.dumps({"tool_input": {"content": f'const k = "{fake_key}";'}}),
        text=True,
        capture_output=True,
    )
    assert dirty.returncode == 2 and "stripe_live_key" in dirty.stderr, f"dirty fixture failed: {dirty.returncode} {dirty.stderr}"
    assert fake_key not in dirty.stderr, "scanner must not echo raw secret value"
    print("claude-code-ship-guard: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
