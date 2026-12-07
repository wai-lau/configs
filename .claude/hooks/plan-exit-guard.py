#!/usr/bin/env python3
"""PreToolUse(ExitPlanMode) guard — never leave plan mode on my own initiative.

Standing rule (memory: feedback_no_auto_exit_plan_mode): Wai decides when
planning ends. Auto-exiting skips her review step.

Deterministic test: the LAST real user message must read as approval. Reads the
session transcript (JSONL) rather than trusting the model's own judgement.
Fail-open — a missing/unparsable transcript allows the call.
"""
import json
import re
import sys

APPROVE = re.compile(
    r"\b(exit plan|approve[ds]?|approval|go ahead|proceed|do it|make it so|"
    r"implement it|implement that|build it|write it|run it|ship it|execute|"
    r"start (?:it|now|coding|building)|begin|lgtm|sounds good|looks good|"
    r"let'?s go|let'?s do|green ?light|ok(?:ay)? go|yes,? (?:go|do|please))\b",
    re.I,
)
WRAPPERS = ("<local-command", "<command-name>", "<command-message>",
            "<system-reminder>", "<user-prompt-submit-hook>")


def last_user_text(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
    except Exception:
        return None
    for line in reversed(lines):
        try:
            rec = json.loads(line)
        except Exception:
            continue
        if rec.get("type") != "user":
            continue
        content = (rec.get("message") or {}).get("content")
        if isinstance(content, list):
            content = " ".join(
                b.get("text", "") for b in content
                if isinstance(b, dict) and b.get("type") == "text"
            )
        if not isinstance(content, str):
            continue
        text = content.strip()
        if not text or text.startswith(WRAPPERS):
            continue
        return text
    return None


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    path = payload.get("transcript_path")
    if not path:
        return 0
    text = last_user_text(path)
    if text is None or APPROVE.search(text):
        return 0
    reason = (
        "ExitPlanMode was not asked for. Wai invokes the exit herself when the plan "
        "is ready — auto-exiting skips her review. Present the plan in the response "
        "and stop; call this again only after she says to proceed. "
        f"(Last thing she said: \"{text[:120]}\")"
    )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
