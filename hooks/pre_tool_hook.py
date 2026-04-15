"""Pre-bash dispatcher. Runs linters on files queued by post_edit_hook.

Triggered on PreToolUse for Bash. Flushes the queue of recently-edited files,
routing each to the matching linter:
- *.py   -> uvx ruff check --fix
- *.ts|*.tsx|*.vue|*.js|*.jsx -> delegated to project's bun run lint (only if
  the file's project has a lint script). We do NOT run eslint directly --
  project-local eslint config + flat config is stack-specific; prefer the
  project's own script.

Lint output is printed to stderr so it lands in the conversation.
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

# TS/Vue/JS: delegate to the project's `bun run lint` (or skip if the command
# is expensive / project doesn't expose a script). We deliberately do NOT run
# eslint here because:
#   1. eslint flat config resolution requires cwd-aware lookup that varies
#      per project (frontend/ vs repo root).
#   2. Running eslint on a single file still pays the full startup cost.
#   3. The agent can run `bun run lint` itself when it wants to verify --
#      the hook's job is only to keep formatting clean automatically, not to
#      block on lint for every edit.
#
# If you want automatic lint on every TS/Vue edit, uncomment the block below
# and adjust the command to your project layout. For now: no-op.
#
# if ts_files:
#     # Find the nearest package.json with a `lint` script
#     ... (omitted; see comment above)
_ = ts_files  # silence unused warning
