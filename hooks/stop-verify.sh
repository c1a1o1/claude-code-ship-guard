#!/usr/bin/env bash
set -euo pipefail

# Lightweight verification gate run on Claude Code Stop hook.
# Customize VERIFY_CMD in your environment to enforce your repo's check suite.
if [[ -n "${VERIFY_CMD:-}" ]]; then
  echo "[stop-verify] Running: $VERIFY_CMD"
  bash -lc "$VERIFY_CMD"
  exit $?
fi

if [[ -f "scripts/validate.py" ]]; then
  python3 scripts/validate.py
elif [[ -f "package.json" ]] && command -v npm >/dev/null 2>&1; then
  npm test --if-present
elif [[ -f "pytest.ini" || -d "tests" ]] && command -v pytest >/dev/null 2>&1; then
  pytest -q
else
  echo "[stop-verify] No default check suite detected; set VERIFY_CMD to enable."
fi
