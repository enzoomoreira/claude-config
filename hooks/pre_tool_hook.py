"""Pre-bash dispatcher. Flushes the formatter/linter queue, gated to run/test/commit.

Triggered on PreToolUse for Bash. Fires on every Bash call, but only actually
flushes the queue when the command being run looks like a test/run/build/commit
-- a plain `ls`, `git status`, `cat`, etc. leaves the queue untouched for a
later matching command (or the Stop hook, as a safety net).
"""

import json
import re
import sys

from lint_flush import flush

RUN_PATTERN = re.compile(
    r"\b("
    r"git\s+commit"
    r"|pytest"
    r"|uv\s+run"
    r"|npm\s+(run|test)"
    r"|bun\s+(run|test)"
    r"|bunx"
    r"|go\s+(run|test|build)"
    r")\b"
)

raw = sys.stdin.read()
try:
    data = json.loads(raw) if raw else {}
except json.JSONDecodeError:
    data = {}

command = data.get("tool_input", {}).get("command", "")
if RUN_PATTERN.search(command):
    flush()
