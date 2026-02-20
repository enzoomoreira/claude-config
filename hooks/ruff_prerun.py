import subprocess
import sys
from pathlib import Path

sys.stdin.read()

tracking = Path.home() / ".claude" / "hooks" / ".ruff_pending"
if not tracking.exists():
    sys.exit(0)

files = [f for f in tracking.read_text().splitlines() if f.strip()]
tracking.unlink()

for file_path in files:
    if Path(file_path).exists():
        result = subprocess.run(
            ["uvx", "ruff", "check", "--fix", file_path], capture_output=True, text=True
        )
        if result.stdout.strip():
            print(result.stdout.strip())
