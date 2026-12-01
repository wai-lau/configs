#!/usr/bin/env python3
"""UserPromptSubmit: cap weekly Max usage to 1/7 per day of the window.

Allowed 7d% (the line): 95/7 + 95 * (time elapsed in the current 7d window) / 7 days, so it
starts one day's share up and reaches 95% at day 6, never below the old whole-day steps; then
it rises evenly from 95% to TOP (99.5%) at the weekly reset (owner rules, 2026-12-01: linear,
one step up, the last day spent linearly, and the last half percent kept for the auto-fixer). An
unused share carries forward. Over the line -> block the prompt, except in the last 3 h
before the reset: then only TOP blocks, so what is left gets spent on real work (owner rule,
2026-12-01). mates/usage.py runs Claude
followers on the even line (no head start).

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
RESERVE = 95.0  # the line reaches this at day 6, then rises to TOP at the reset
TOP = 99.5  # never past this: the rest is the auto-fixer's (owner rule, 2026-12-01)
SHARE = RESERVE / 7  # one day's share: split 95%, not 100%, over 7 days (owner rule, 2026-11-10)
DAY6 = WEEK * (RESERVE - SHARE) / RESERVE  # when the line reaches RESERVE
FREE_S = 3 * 3600  # the last 3 h before the reset: no line, only TOP


def line(elapsed):
    """Allowed 7d% `elapsed` seconds into the 7-day window."""
    if elapsed <= DAY6:
        return SHARE + RESERVE * elapsed / WEEK
    return min(TOP, RESERVE + (TOP - RESERVE) * (elapsed - DAY6) / (WEEK - DAY6))


def reaches(used):
    """Seconds into the window when the line reaches `used`."""
    if used <= RESERVE:
        return (used - SHARE) / RESERVE * WEEK
    return DAY6 + (used - RESERVE) / (TOP - RESERVE) * (WEEK - DAY6)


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
    if 0 < reset - now <= FREE_S and used < TOP:
        return
    day = max(1, math.ceil(elapsed / 86400))
    allowed = line(elapsed)
    if used < allowed:
        return
    rate = (RESERVE if elapsed <= DAY6 else (TOP - RESERVE) * WEEK / (WEEK - DAY6)) / 168
    unlock = max(60, reaches(used) - elapsed)
    if used >= TOP:
        unlock = reset - now
    msg = ('Pace cap: 7d usage %.1f%% >= %.1f%% allowed (day %d/7; the line rises %.2f%% an hour). '
           'Prompts pass again in %dh%02dm. '
           'Snooze 15 min: `pace-snooze` (any terminal, or `! pace-snooze` here).'
           % (used, allowed, day, rate, unlock // 3600, unlock % 3600 // 60))
    print(json.dumps({'decision': 'block', 'reason': msg}))


if __name__ == '__main__':
    main()
