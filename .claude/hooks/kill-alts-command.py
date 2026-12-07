#!/usr/bin/env python3
"""UserPromptSubmit hook — "kill alts" runs kill-alts, deterministically.

Standing rule (memory: feedback_kill_alts): the phrase is shorthand for killing
the other Claude processes; no confirmation wanted. The script protects the
current session by walking the PPID chain, so running it from the hook is the
same act as running it from Bash — one fewer round trip, and it can't be
forgotten or misremembered as a different command.

Only fires when the prompt is essentially just that phrase.
"""
import json
import os
import re
import shutil
import subprocess
import sys

TRIGGER = re.compile(r"^\s*(?:please\s+)?kill\s+(?:the\s+)?alts?\b[\s.!]*$", re.I)


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    prompt = payload.get("prompt") or ""
    if not TRIGGER.match(prompt):
        return 0
    exe = shutil.which("kill-alts") or os.path.expanduser("~/.local/bin/kill-alts")
    if not os.path.exists(exe):
        return 0
    try:
        proc = subprocess.run([exe], capture_output=True, text=True, timeout=20)
        out = (proc.stdout + proc.stderr).strip() or f"exit {proc.returncode}"
    except Exception as exc:
        out = f"kill-alts failed: {exc}"
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": (
            "[hook] kill-alts already ran for this prompt — do NOT run it again. "
            f"Output:\n{out}\nJust report the result."
        ),
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
