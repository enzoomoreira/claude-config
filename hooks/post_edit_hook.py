"""Post-edit dispatcher. Route formatter based on file extension.

Triggered on PostToolUse for Edit|Write. Reads the edited file path from stdin
(tool input JSON) and runs the matching formatter inline:
- .py  -> ruff format (instant) + queued for ruff check in pre_tool_hook
- .go  -> gofmt (instant)
- .ts/.tsx/.vue/.js/.jsx -> queued for prettier batch in pre_tool_hook
"""

import json
import subprocess
import sys
from pathlib import Path

data = json.load(sys.stdin)
file_path = data.get("tool_input", {}).get("file_path", "")
if not file_path:
    sys.exit(0)

suffix = Path(file_path).suffix.lower()

tracking = Path.home() / ".claude" / "hooks" / ".lint_pending"


def queue_for_lint(path: str) -> None:
    existing = set(tracking.read_text().splitlines()) if tracking.exists() else set()
    existing.add(path)
    tracking.write_text("\n".join(existing) + "\n")


if suffix == ".py":
    subprocess.run(["uvx", "ruff", "format", file_path], capture_output=True)
    queue_for_lint(file_path)
elif suffix == ".go":
    subprocess.run(["gofmt", "-w", file_path], capture_output=True)
elif suffix in {".ts", ".tsx", ".vue", ".js", ".jsx"}:
    # Defer prettier to pre-bash so it runs once per command batch (one startup cost).
    queue_for_lint(file_path)
else:
    sys.exit(0)
