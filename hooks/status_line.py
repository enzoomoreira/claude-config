import json
import os
import subprocess
import sys

data = json.load(sys.stdin)
cwd = data.get("workspace", {}).get("current_dir", "")
model = data.get("model", {}).get("display_name", "")
remaining = data.get("context_window", {}).get("remaining_percentage", "")
output_style = data.get("output_style", {}).get("name", "")

dir_name = os.path.basename(cwd)

git_branch = ""
try:
    result = subprocess.run(
        ["git", "-C", cwd, "rev-parse", "--git-dir"],
        capture_output=True,
    )
    if result.returncode == 0:
        branch_result = subprocess.run(
            ["git", "-C", cwd, "--no-optional-locks", "branch", "--show-current"],
            capture_output=True,
            text=True,
        )
        branch = branch_result.stdout.strip()
        if branch:
            git_branch = f" ({branch})"
except Exception:
    pass

status = f"{dir_name}{git_branch} | {model}"
if remaining:
    status += f" | Context: {remaining}% remaining"
if output_style and output_style != "default":
    status += f" | Style: {output_style}"
print(status)
