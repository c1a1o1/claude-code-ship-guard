# Claude Code Ship Guard

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freeclaudeskills.top-c85a32)](https://www.freeclaudeskills.top)

A **compositional Claude Code starter pack** that combines lean `CLAUDE.md` engineering rules, deterministic `PostToolUse` / `Stop` hooks, and three modular `SKILL.md` workflows so shipping changes stays small, verified, and secret-free.

> Curated alongside the [Free Claude Skills Directory](https://www.freeclaudeskills.top) — discover more tested Claude Code skills, hooks, and MCP servers.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| Lean Project Rules | [`CLAUDE.md`](CLAUDE.md) | Stops silent assumptions, drive-by refactors, and verbose chatter |
| Hook Wiring (valid JSON) | [`.claude/settings.json`](.claude/settings.json) | Runs secret scan after edits and blocks stop until checks pass |
| Secret Scan Hook | [`hooks/secret-scan.py`](hooks/secret-scan.py) | Catches accidental API keys, private keys, and tokens on `Edit`/`Write` |
| Stop Verification Gate | [`hooks/stop-verify.sh`](hooks/stop-verify.sh) | Executes repo lint/tests before declaring a task complete |
| Plan Interview Skill | [`skills/plan-interview/SKILL.md`](skills/plan-interview/SKILL.md) | Forces requirement & edge-case alignment before writing code |
| TDD Surgical Fix Skill | [`skills/tdd-surgical-fix/SKILL.md`](skills/tdd-surgical-fix/SKILL.md) | Reproduces bugs with a failing test, applies minimal patch, re-verifies |
| Session Handoff Skill | [`skills/session-handoff/SKILL.md`](skills/session-handoff/SKILL.md) | Writes compact state snapshots before long sessions lose context |

## Quick Install

```bash
git clone https://github.com/c1a1o1/claude-code-ship-guard.git
cd claude-code-ship-guard
python3 scripts/validate.py
```

Copy into any project:

```bash
cp CLAUDE.md /path/to/your-repo/
mkdir -p /path/to/your-repo/.claude /path/to/your-repo/hooks
cp .claude/settings.json /path/to/your-repo/.claude/
cp hooks/secret-scan.py hooks/stop-verify.sh /path/to/your-repo/hooks/
chmod +x /path/to/your-repo/hooks/stop-verify.sh
cp -r skills /path/to/your-repo/.claude/skills
```

> **More in this category:** Browse **106+ free CLAUDE.md & Rules skills** (848+ total in the directory) on [Free Claude Skills](https://www.freeclaudeskills.top/category/claude-md-rules).

## Verify

```bash
python3 scripts/validate.py
```

The validator checks RFC 8259 JSON syntax (zero comments), YAML frontmatter on every `SKILL.md`, and runs `hooks/secret-scan.py` against both clean and secret-bearing test fixtures.

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Claude Skills — claude-code-ship-guard](https://www.freeclaudeskills.top/tool/claude-code-ship-guard)
- **Browse Category**: [CLAUDE.md & Rules on Free Claude Skills](https://www.freeclaudeskills.top/category/claude-md-rules)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freeclaudeskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Claude Skills](https://www.freeclaudeskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freeclaudeskills.top/submit) · [Custom engineering & integrations](https://www.freeclaudeskills.top/custom-dev)
