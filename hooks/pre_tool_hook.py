"""Pre-bash dispatcher. Flushes the formatter/linter queue from post_edit_hook.

Triggered on PreToolUse for Bash. Processes all files queued since the last
Bash call, paying each tool's startup cost once per batch:
- .py                          -> uvx ruff check --fix
- .ts/.tsx/.vue/.js/.jsx       -> bunx prettier --write (batch, one startup)

Eslint is intentionally omitted: flat config resolution is cwd-aware and
project-specific. The agent runs `bun run lint` manually when needed.
"""

import subprocess
import sys
from pathlib import Path

sys.stdin.read()  # consume stdin even if we do not use it

tracking = Path.home() / ".claude" / "hooks" / ".lint_pending"
if not tracking.exists():
    sys.exit(0)

files = [f for f in tracking.read_text().splitlines() if f.strip()]
tracking.unlink()

py_files = [f for f in files if f.endswith(".py") and Path(f).exists()]
ts_files = [
    f
    for f in files
    if f.endswith((".ts", ".tsx", ".vue", ".js", ".jsx")) and Path(f).exists()
]

# Python: ruff check --fix per file (fast, no startup cost)
for file_path in py_files:
    result = subprocess.run(
        ["uvx", "ruff", "check", "--fix", file_path],
        capture_output=True,
        text=True,
    )
    if result.stdout.strip():
        print(result.stdout.strip())

# TS/Vue/JS: run prettier in batch (one startup cost for all queued files).
# Lint (eslint) is intentionally skipped here -- flat config resolution is
# cwd-aware and project-specific; the agent runs `bun run lint` manually.
if ts_files:
    result = subprocess.run(
        ["bunx", "prettier", "--write", *ts_files],
        capture_output=True,
        text=True,
    )
    if result.stdout.strip():
        print(result.stdout.strip())
