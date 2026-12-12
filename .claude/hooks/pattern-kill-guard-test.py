#!/usr/bin/env python3
"""Cases for pattern-kill-guard.py: run it, expect 'all N cases ok'."""
import json
import os
import subprocess

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pattern-kill-guard.py")


def deny(cmd, tool="Bash"):
    payload = json.dumps({"tool_name": tool, "tool_input": {"command": cmd}})
    out = subprocess.run(["python3", H], input=payload, capture_output=True, text=True).stdout
    return "deny" in out


BAD = ["pkill -f 'fetch.sh IQ2_M'", "pkill -9 -f foo", "pkill --full foo", "sleep 1; pkill -f x",
       "kill $(pgrep -f run.sh)", "kill -9 `pgrep -f ollama`", "pgrep -f curl | xargs kill",
       "pgrep -af x | xargs -r kill -9", "killall -f x"]
GOOD = ["pgrep -af ollama", "pgrep -a curl", "kill 11522", "pkill ollama", "pkill -x curl",
        "git log --format=%h", "ps -ef | grep -v grep"]
# Known, accepted false positive: text that merely quotes the banned command (an echo, a
# heredoc) is blocked too; edit such files with the file tools instead.

fails = [c for c in BAD if not deny(c)] + [c for c in GOOD if deny(c)]
assert not deny("pkill -f x", tool="Read")
print(f"FAIL {fails}" if fails else f"all {len(BAD) + len(GOOD)} cases ok")
raise SystemExit(1 if fails else 0)
