#!/usr/bin/env python3
"""UserPromptSubmit: cap weekly Max usage to 1/7 per day of the window.

Allowed 7d% = 95/7 + 95 * (time elapsed in the current 7d window) / 7 days, at most
95: a line that starts one day's share up and rises evenly, so it never sits below the old
whole-day steps (owner rule, 2026-12-01). An unused share carries
forward. Over the line -> block the prompt.
RESERVE: from 95% of the week on, the cap blocks on any day (day 7 too);
only a snooze spends the last 5% (Wai, 2026-11-09).
ENDGAME: in the last 3 h before the weekly reset the line rises from 95% to
99% at the reset, and prompts under it pass (owner rule, 2026-11-17: aim for
99% at the reset). mates/usage.py runs Claude followers on the even line (no head start).

Exempt: the droplet's Exec web UI, which runs as `cc-agent` (owner rule,
2026-11-16: the cap is for chats only -- a terminal chat on the droplet IS
capped; only the web UI's convos are not). Headless
(`claude -p`) runs are exempt too. `pace-snooze [min]` (~/bin) snoozes the cap by writing an
expiry epoch to ~/.claude/cache/pace-snooze.

Data: ~/.claude/cache/statusline_usage.json, refreshed every 60s by the
statusline. Missing/stale (>10 min) data -> allow (never brick on outage).
"""
import json, math, os, pwd, sys, time
from datetime import datetime

CACHE = os.path.expanduser('~/.claude/cache/statusline_usage.json')
SNOOZE = os.path.expanduser('~/.claude/cache/pace-snooze')
WEEK = 7 * 86400
RESERVE = 95.0  # Wai 2026-11-09: at 95% of the week the cap always engages; only `pace-snooze N` spends the last 5%
ENDGAME_S = 3 * 3600  # Wai 2026-11-17: the last 3 h before the reset pace up to ENDGAME_TARGET
ENDGAME_TARGET = 99.0


def endgame_line(left):
    """The pace line `left` seconds before the weekly reset, in the last ENDGAME_S."""
    return RESERVE + (ENDGAME_TARGET - RESERVE) * (1 - left / ENDGAME_S)


def snoozed():
    try:
        return float(open(SNOOZE).read()) > time.time()
    except Exception:
        return False


def web_ui():
    # the droplet's Exec panel agent (claude-box sidecar) runs as cc-agent
    try:
        return pwd.getpwuid(os.getuid()).pw_name == 'cc-agent'
    except Exception:
        return False


def headless():
    # Walk ancestors to the claude process; -p/--print = headless run.
    pid = os.getppid()
    while pid > 1:
        try:
            comm = open('/proc/%d/comm' % pid).read().strip()
            if comm == 'claude':
                args = open('/proc/%d/cmdline' % pid).read().split('\0')
                return '-p' in args or '--print' in args
            pid = int(open('/proc/%d/stat' % pid).read().rsplit(')', 1)[1].split()[1])
        except Exception:
            return False
    return False


def main():
    json.load(sys.stdin)
    if snoozed() or web_ui() or headless():
        return
    try:
        if time.time() - os.stat(CACHE).st_mtime > 600:
            return
        sd = json.load(open(CACHE))['usage']['seven_day']
        used = float(sd['utilization'])
        reset = datetime.fromisoformat(sd['resets_at']).timestamp()
    except Exception:
        return
    now = time.time()
    elapsed = max(0.0, now - (reset - WEEK))
    day = max(1, math.ceil(elapsed / 86400))
    share = RESERVE / 7  # Wai 2026-11-10: split 95%, not 100%, over 7 days
    allowed = share + RESERVE * elapsed / WEEK
    if used < min(allowed, RESERVE):
        return
    left = reset - now
    if 0 < left <= ENDGAME_S:
        line = endgame_line(left)
        if used < line:
            return
        msg = ('Pace cap (endgame): 7d usage %.0f%% >= the %.1f%% pace line, which rises to %.0f%% '
               'at the reset in %dh%02dm. Snooze: `pace-snooze N`.'
               % (used, line, ENDGAME_TARGET, left // 3600, left % 3600 // 60))
        print(json.dumps({'decision': 'block', 'reason': msg}))
        return
    if used >= RESERVE:
        # the last 5% is a reserve: only an explicit snooze spends it, on any day
        left = reset - now
        msg = ('Pace cap: 7d usage %.0f%% >= the %.0f%% reserve line. The last %.0f%% '
               'is spent only by snoozing: `pace-snooze N` (N minutes; any terminal, or '
               '`! pace-snooze N` here). Week resets in %dh%02dm.'
               % (used, RESERVE, 100 - RESERVE, left // 3600, left % 3600 // 60))
    else:
        unlock = max(60, (used - share) / RESERVE * WEEK - elapsed)  # when the line reaches usage
        msg = ('Pace cap: 7d usage %.0f%% >= %.1f%% allowed (day %d/7; the line rises %.1f%% an hour). '
               'Prompts pass again in %dh%02dm. '
               'Snooze 15 min: `pace-snooze` (any terminal, or `! pace-snooze` here).'
               % (used, allowed, day, RESERVE / 168, unlock // 3600, unlock % 3600 // 60))
    print(json.dumps({'decision': 'block', 'reason': msg}))


if __name__ == '__main__':
    main()
