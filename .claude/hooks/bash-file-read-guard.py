#!/usr/bin/env python3
"""PreToolUse(Bash) guard — deny cat/head/tail/sed/awk used as a bare file READ.

Standing rule (memory: feedback_no_sed): read files with the Read tool, never by
shelling out. Text PROCESSING is exempt — the rule is about reading — so a stage
whose output feeds a pipe or a redirect is allowed, as is any stage that reads
stdin rather than a file operand.

Denied:   cat f  |  sed -n '1,50p' f  |  head -20 f  |  awk '{print}' f
Allowed:  cat f | grep x  |  head -5 f > /tmp/x  |  sed -i ... f  |  tail -f log
          git show HEAD | head  |  cat <<'EOF' > f  |  wc -l < f

Fail-open: any parse problem exits 0. Never block on a hook bug.
"""
import json
import os
import sys

READERS = {"cat", "head", "tail", "more", "less", "nl", "bat", "sed", "awk", "gawk"}
# Options that take a separate value, per command.
VALUE_OPTS = {
    "head": {"-n", "-c", "--lines", "--bytes"},
    "tail": {"-n", "-c", "--lines", "--bytes", "--pid"},
    "sed": {"-e", "-f", "--expression", "--file"},
    "awk": {"-v", "-f", "--file", "--assign"},
    "gawk": {"-v", "-f", "--file", "--assign"},
    "cat": set(),
    "more": set(),
    "less": set(),
    "nl": set(),
    "bat": set(),
}


def split_stages(cmd):
    """Split on top-level | || && ; and newline, quote-aware.

    Returns [(stage_text, separator_that_follows)].
    """
    stages, buf, i, quote = [], [], 0, None
    n = len(cmd)
    while i < n:
        ch = cmd[i]
        if quote:
            buf.append(ch)
            if ch == "\\" and quote == '"' and i + 1 < n:
                buf.append(cmd[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in "'\"":
            quote = ch
            buf.append(ch)
            i += 1
            continue
        if ch == "\\" and i + 1 < n:
            buf.append(ch)
            buf.append(cmd[i + 1])
            i += 2
            continue
        two = cmd[i:i + 2]
        if two in ("&&", "||"):
            stages.append(("".join(buf), two))
            buf = []
            i += 2
            continue
        if ch in "|;\n":
            stages.append(("".join(buf), ch))
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    stages.append(("".join(buf), ""))
    return stages


def tokenize(stage):
    """Whitespace-split, quote-aware, quotes stripped."""
    toks, buf, quote, seen = [], [], None, False
    for ch in stage:
        if quote:
            if ch == quote:
                quote = None
            else:
                buf.append(ch)
            continue
        if ch in "'\"":
            quote = ch
            seen = True
            continue
        if ch.isspace():
            if buf or seen:
                toks.append("".join(buf))
                buf, seen = [], False
            continue
        buf.append(ch)
    if buf or seen:
        toks.append("".join(buf))
    return toks


def operands(name, toks):
    """File operands of a reader invocation (options and their values removed)."""
    vals = VALUE_OPTS.get(name, set())
    files, i, script_taken = [], 0, name not in ("sed", "awk", "gawk")
    while i < len(toks):
        t = toks[i]
        if t == "--":
            files.extend(toks[i + 1:])
            break
        if t.startswith("-") and len(t) > 1:
            if t in vals:
                i += 2
                continue
            if t.startswith("--") and "=" in t:
                i += 1
                continue
            i += 1
            continue
        if not script_taken:
            # sed/awk: first non-option token is the program, not a file.
            script_taken = True
            i += 1
            continue
        files.append(t)
        i += 1
    return files


def strip_prefixes(toks):
    """Drop leading env assignments and privilege/timing wrappers."""
    wrappers = ("sudo", "command", "time", "nohup")
    while toks:
        head = toks[0]
        if head in wrappers or ("=" in head and not head.startswith("-")):
            toks = toks[1:]
            continue
        break
    return toks


def bare_read(text):
    """(reader, file) if this stage reads a file for its own sake, else None."""
    toks = strip_prefixes(tokenize(text))
    if not toks:
        return None
    name = os.path.basename(toks[0])
    if name not in READERS:
        return None
    args = toks[1:]
    if name == "sed" and any(a.startswith("-i") or a == "--in-place" for a in args):
        return None  # in-place edit, not a read
    if name in ("tail", "head") and any(a in ("-f", "-F", "--follow") for a in args):
        return None  # following a live log — Read cannot do this
    files = operands(name, args)
    return (name, files[0]) if files else None  # no operand → stdin consumer


def offending(cmd):
    if "<<" in cmd:  # heredoc — a write or an inline script, not a read
        return None
    stages = split_stages(cmd)
    for idx, (stage, sep) in enumerate(stages):
        text = stage.strip()
        if not text:
            continue
        if sep == "|":  # output is piped onward → processing, allowed
            continue
        if ">" in text or "<" in text:  # redirect → not a bare read
            continue
        if idx and stages[idx - 1][1] == "|":  # downstream: reads stdin
            continue
        hit = bare_read(text)
        if hit:
            return hit
    return None


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = (payload.get("tool_input") or {}).get("command") or ""
    if not cmd:
        return 0
    try:
        hit = offending(cmd)
    except Exception:
        return 0
    if not hit:
        return 0
    name, path = hit
    reason = (
        f"`{name}` is being used to READ `{path}`. Use the Read tool instead "
        "(offset/limit for a range) — it needs no permission prompt and is the "
        "standing preference. Shell text PROCESSING is still fine: this guard only "
        "fires on a bare read, so piping the output onward (`| grep`, `| jq`), "
        "redirecting it to a file, `sed -i`, and `tail -f` all pass."
    )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
