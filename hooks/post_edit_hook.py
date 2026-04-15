"""Post-edit dispatcher. Route formatter/linter based on file extension.

Triggered on PostToolUse for Edit|Write. Reads the edited file path from the
tool input JSON on stdin and runs the matching formatter. Lint is deferred to the pre-bash hook (see pre_tool_hook.py) so it runs once
per command batch instead of once per file.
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
elif suffix in {".ts", ".tsx", ".vue", ".js", ".jsx"}:
    # Defer eslint/prettier to pre-bash so it runs once per command batch.
    # Formatting inline per-file is slow (eslint startup is ~1s per call).
    queue_for_lint(file_path)
else:
    sys.exit(0)
