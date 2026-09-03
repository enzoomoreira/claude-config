"""Post-edit dispatcher. Queue the edited file for the next flush.

Triggered on PostToolUse for Edit|Write. Only enqueues -- no formatter runs
here. The queue is flushed by pre_tool_hook.py (gated to run/test/commit
commands) or stop_hook.py (end of session, unconditional).
"""

import json
import sys
from pathlib import Path

data = json.load(sys.stdin)
file_path = data.get("tool_input", {}).get("file_path", "")
if not file_path:
    sys.exit(0)

suffix = Path(file_path).suffix.lower()
if suffix not in {".py", ".go", ".ts", ".tsx", ".vue", ".js", ".jsx"}:
    sys.exit(0)

tracking = Path.home() / ".claude" / "hooks" / ".lint_pending"
existing = set(tracking.read_text().splitlines()) if tracking.exists() else set()
existing.add(file_path)
tracking.write_text("\n".join(existing) + "\n")
