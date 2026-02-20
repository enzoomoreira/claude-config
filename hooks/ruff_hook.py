import json
import subprocess
import sys
from pathlib import Path

data = json.load(sys.stdin)
file_path = data.get("tool_input", {}).get("file_path", "")

if file_path.endswith(".py"):
    subprocess.run(["uvx", "ruff", "format", file_path], capture_output=True)

    tracking = Path.home() / ".claude" / "hooks" / ".ruff_pending"
    existing = set(tracking.read_text().splitlines()) if tracking.exists() else set()
    existing.add(file_path)
    tracking.write_text("\n".join(existing) + "\n")
