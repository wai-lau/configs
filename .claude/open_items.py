"""The one count of what waits on Wai in an open-items doc: numbered items under Open and Offers.

Used by questions-page.py (the page's header), hooks/open-items-page.py (records the count of each
published page) and statusline-command.sh (the number on the tab that links to the page), so the
tab always shows the number on the page it opens.
"""
import json
import os
import re

REG = os.path.expanduser("~/.claude/open-items-pages.json")
MARK = re.compile(r'data-open-items="(\d+)"')


def count(doc):
    """Bold-numbered paragraphs ("**1. ...") under ## Open and ## Offers."""
    n = 0
    for m in re.finditer(r"^## (?:Open|Offers)\b[^\n]*\n(.*?)(?=^## |\Z)", doc, re.M | re.S):
        n += len(re.findall(r"^\*\*\d+\.", m.group(1), re.M))
    return n


def doc_count(top):
    try:
        with open(os.path.join(top, "OPEN-QUESTIONS.md"), encoding="utf-8") as f:
            return count(f.read())
    except OSError:
        return 0


def label(top, reg=REG):
    """(text, url) for the tab: the published page's count, with "*" when the doc has a different
    one that is not on the page yet; the doc's own count when no published count is known."""
    try:
        with open(reg, encoding="utf-8") as f:
            ent = json.load(f).get(top) or {}
    except (OSError, ValueError):
        ent = {}
    now = doc_count(top)
    shown = ent.get("count")
    if not isinstance(shown, int):
        shown = now
    star = "*" if shown != now else ""
    return (f"{shown}{star}" if shown or star else "", ent.get("url", ""))
