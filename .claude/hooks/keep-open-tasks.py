#!/usr/bin/env python3
"""UserPromptSubmit: a new message adds a task; it never cancels an open one.

Tasks got dropped when Wai interrupted mid-task to raise a different issue
(owner rule, 2026-11-18: a task drops only when Wai
says so or contradicts it). Every prompt gets a short reminder in context, so the
rule is in view at the moment of the interrupt, deep into a long session too.
The full rule lives in ~/.claude/CLAUDE.md ("Working with Wai").
"""
import json

REMINDER = (
    'Open-task rule: this message ADDS to any unfinished task; it does not '
    'cancel one, even if it interrupted you or raises a different issue. '
    'Handle it, then resume every earlier open task without being asked. '
    'Drop a task only when Wai says to (drop / stop / forget it / nvm) or this '
    'message contradicts it. End the turn naming each task still open, '
    'unless the repo keeps an open-items doc: then the doc holds them (never '
    'duplicate it), and chat links its page only when an open question, an '
    'offer or a check waits on Wai.'
)

print(json.dumps({'hookSpecificOutput': {
    'hookEventName': 'UserPromptSubmit',
    'additionalContext': REMINDER}}))
