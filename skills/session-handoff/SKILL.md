---
name: session-handoff
description: Write a compact, factual checkpoint before compacting or handing off a long Claude Code session.
---

# Session Handoff

Before closing or compacting a long task, save a short Markdown checkpoint (`.claude/handoff.md` or scratch file) containing:

1. **Goal & Current Phase** (1-2 lines).
2. **Completed & Verified** (exact file paths, commits, test results, backup locations).
3. **Open Issues / Next Step** (ordered, actionable, zero guesswork).
4. **Hard Constraints** (paths not to edit, security rules, environment quirks).

Never copy secrets, raw logs, or full file dumps into the handoff file.

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-code-ship-guard)*
