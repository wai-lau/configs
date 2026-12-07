#!/usr/bin/env python3
"""PreToolUse(AskUserQuestion) guard — one question per call, never a batch.

Standing rule (memory: feedback_one_question): "too many questions, one at a
time". Batched questions read as an interrogation; Wai wants a back-and-forth.

Deterministic: deny any call carrying more than one question, naming the one to
ask first. Fail-open on a parse problem.
"""
import json
import sys


def main():
    try:
        payload = json.load(sys.stdin)
        questions = (payload.get("tool_input") or {}).get("questions") or []
    except Exception:
        return 0
    if len(questions) < 2:
        return 0
    first = ""
    if isinstance(questions[0], dict):
        first = questions[0].get("question") or questions[0].get("header") or ""
    reason = (
        f"{len(questions)} questions in one call. Ask ONE at a time — wait for the "
        "answer before the next. Re-send with just the first question"
        + (f': "{first}"' if first else "")
        + ". (Better still for a visual/layout ask: build the best-guess version and "
        "let the rendered result be the question.)"
    )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
