"""Shared flush logic for the queued formatter/linter.

Called from pre_tool_hook.py (gated by command pattern) and stop_hook.py
(unconditional, safety net for end of session). Consumes the queue written by
post_edit_hook.py and applies each tool once per batch:
- .py                    -> ruff format + ruff check --fix
- .go                    -> gofmt -w
- .ts/.tsx/.vue/.js/.jsx -> prettier --write (batch, one startup cost)

Eslint is intentionally omitted: flat config resolution is cwd-aware and
project-specific. The agent runs `bun run lint` manually when needed.
"""

import subprocess
from pathlib import Path

TRACKING = Path.home() / ".claude" / "hooks" / ".lint_pending"


def flush() -> None:
    if not TRACKING.exists():
        return

    files = [f for f in TRACKING.read_text().splitlines() if f.strip()]
    TRACKING.unlink()

    py_files = [f for f in files if f.endswith(".py") and Path(f).exists()]
    go_files = [f for f in files if f.endswith(".go") and Path(f).exists()]
    ts_files = [
        f for f in files if f.endswith((".ts", ".tsx", ".vue", ".js", ".jsx")) and Path(f).exists()
    ]

    for file_path in py_files:
        subprocess.run(["uv", "run", "ruff", "format", file_path], capture_output=True)
        result = subprocess.run(
            ["uv", "run", "ruff", "check", "--fix", file_path],
            capture_output=True,
            text=True,
        )
        if result.stdout.strip():
            print(result.stdout.strip())

    for file_path in go_files:
        subprocess.run(["gofmt", "-w", file_path], capture_output=True)

    if ts_files:
        result = subprocess.run(
            ["bunx", "prettier", "--write", *ts_files],
            capture_output=True,
            text=True,
        )
        if result.stdout.strip():
            print(result.stdout.strip())
