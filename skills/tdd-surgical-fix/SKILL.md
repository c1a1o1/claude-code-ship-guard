---
name: tdd-surgical-fix
description: Reproduce a bug with a minimal failing test, apply the smallest possible patch, and verify zero regressions.
---

# TDD Surgical Fix

## Workflow
1. **Reproduce first**: Write or run a minimal failing check that isolates the exact bug before modifying production code.
2. **Trace root cause**: Pinpoint the faulty line/condition instead of layering defensive patches around symptoms.
3. **Minimal diff**: Edit only the code required to fix the root cause; keep surrounding formatting and unrelated helpers untouched.
4. **Verify**: Re-run the reproduction check (must pass) plus the neighboring suite for regressions.
5. **Summarize**: Report root cause, modified lines, and exact verification output.

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-code-ship-guard)*
