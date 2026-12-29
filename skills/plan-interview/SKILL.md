---
name: plan-interview
description: Clarify requirements, edge cases, and failure modes with focused questions before editing code.
---

# Plan Interview

Use this skill whenever a task involves architecture choices, schema changes, payments, permissions, or ambiguous acceptance criteria.

## Steps
1. Summarize the requested outcome in 1-2 sentences.
2. Identify the 3-5 highest-impact unknowns (data invariants, backward compatibility, rollback path, security boundary, UX error state).
3. Ask concise multiple-choice questions with a recommended default first.
4. Once confirmed, list the exact files to edit, tests to run, and stop conditions before writing the first line of code.

## Guardrails
- Do not ask trivia you can inspect directly from the repository.
- Never start editing until critical ambiguity is resolved.

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-code-ship-guard)*
