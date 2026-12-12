#!/usr/bin/env python3
"""PreToolUse(Bash) guard: no killing by command-line pattern.

`pkill -f PATTERN` (and `kill $(pgrep -f ...)`, `pgrep -f ... | xargs kill`)
matches the Bash tool's own shell, whose command line contains PATTERN, so it
kills the caller along with the target. That happened many times; the warning
in rules/code.md did not stop it (owner rule, 2026-12-11: make it a global
rule, stop doing this). Kill by PID instead: list with `pgrep -a NAME`, pick
the PIDs, `kill PID`.

Fails open: any error in this hook lets the command through.
"""
import json
import re
import sys

FULL = r"(?:-[a-zA-Z0-9]*f[a-zA-Z0-9]*|--full)"
SEG = r"[^;&|\n]*"
PATTERNS = [
    re.compile(rf"\b(?:pkill|killall)\b{SEG}\s{FULL}(?=\s|$)"),
    re.compile(rf"\bkill\b{SEG}\$\(\s*pgrep\b[^)]*\s{FULL}(?=\s|\))"),
    re.compile(rf"`\s*pgrep\b[^`]*\s{FULL}(?=\s|`)"),
    re.compile(rf"\bpgrep\b{SEG}\s{FULL}(?=\s){SEG}\|\s*xargs\b{SEG}\bkill\b"),
]

REASON = (
    "Blocked: killing by command-line pattern (pkill -f / pgrep -f into kill) "
    "matches this Bash tool's own shell and kills it. Kill by PID: list with "
    "`pgrep -a <name>` (no -f) or `ps`, pick the PIDs, then `kill <pid>`."
)


def blocked(cmd: str) -> bool:
    return any(p.search(cmd) for p in PATTERNS)


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        cmd = (payload.get("tool_input") or {}).get("command") or ""
        if payload.get("tool_name") != "Bash" or not blocked(cmd):
            return 0
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": REASON,
        }}))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
