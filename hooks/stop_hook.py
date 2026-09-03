"""Stop dispatcher. Safety net: flush any formatter/linter queue left pending
when the session ends without a matching run/test/commit command.
"""

import sys

from lint_flush import flush

sys.stdin.read()  # consume stdin even if we do not use it
flush()
