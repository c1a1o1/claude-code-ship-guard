# CLAUDE.md — Lean Shipping Rules

## Working Style
- Read the exact target files before editing. State assumptions clearly if anything is ambiguous.
- Prefer the smallest diff that satisfies the request. Do not refactor unrelated code or rename untouched symbols.
- If a change touches authentication, billing, migrations, or webhooks, verify failure and rollback paths explicitly.
- Keep final summaries short: what changed, exact commands run, and verification results.

## Safety
- Never commit secrets, `.env` files, private keys, or live tokens.
- Never bypass failing tests, linters, or security hooks to finish faster.
- Back up configs or database records before destructive or production edits.

## Verification
- After edits, run the narrowest relevant test/lint command first, then the broader check when warranted.
- Report exact exit codes or outputs; never claim a check passed without executing it.

## Progressive Skills
Load specialized playbooks only when needed:
- Planning ambiguous features: `.claude/skills/plan-interview/SKILL.md`
- Fixing bugs or regressions: `.claude/skills/tdd-surgical-fix/SKILL.md`
- Long session context handoff: `.claude/skills/session-handoff/SKILL.md`

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-code-ship-guard)*
