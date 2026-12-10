#!/usr/bin/env python3
"""Keep each repo's Open Items page findable and current.

  record  (PostToolUse on the artifact publish tools): when the published page
          is an Open Items page, store repo top-level -> url + publish time in
          ~/.claude/open-items-pages.json. The statusline reads it to link the
          session title to the page.
  stale   (Stop): when the repo's OPEN-QUESTIONS.md changed after its page was
          last published, block the stop once and ask for a republish.
"""
import json
import os
import re
import subprocess
import sys
import time

REG = os.path.expanduser('~/.claude/open-items-pages.json')
URL_RE = re.compile(r'https://claude\.ai/artifact/[A-Za-z0-9_-]+')
TITLE_RE = re.compile(r'(Open Items|Open Questions)\s*$')


def toplevel(cwd):
    try:
        out = subprocess.run(['git', '-C', cwd, 'rev-parse', '--show-toplevel'],
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip() or None
    except Exception:
        return None


def load():
    try:
        with open(REG, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save(reg):
    tmp = '%s.%d' % (REG, os.getpid())
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(reg, f, indent=1, sort_keys=True)
    os.replace(tmp, REG)


def record(d):
    resp = json.dumps(d.get('tool_response'))
    m = URL_RE.search(resp)
    if not m:
        return
    url = m.group(0)
    reg = load()
    # A page already known keeps its repo, whichever session republished it.
    repo = next((k for k, v in reg.items() if v.get('url') == url), None)
    if repo is None:
        title = (d.get('tool_input') or {}).get('title') or ''
        if not title:
            t = re.search(r'\\?"title\\?":\s*\\?"([^"\\]*)', resp)
            title = t.group(1) if t else ''
        if not TITLE_RE.search(title):
            return
        repo = toplevel(d.get('cwd') or os.getcwd())
        if not repo:
            return
    reg[repo] = {'url': url, 'published': int(time.time())}
    save(reg)


def stale(d):
    if d.get('stop_hook_active'):
        return
    repo = toplevel(d.get('cwd') or os.getcwd())
    ent = load().get(repo or '')
    if not ent:
        return
    doc = os.path.join(repo, 'OPEN-QUESTIONS.md')
    try:
        mt = os.stat(doc).st_mtime
    except OSError:
        return
    if mt > ent.get('published', 0) + 2:
        print(json.dumps({'decision': 'block', 'reason': (
            'OPEN-QUESTIONS.md changed after its Open Items page (%s) was last '
            'published. Re-render it with ~/.claude/questions-page.py and '
            'republish to the same page, then finish.' % ent['url'])}))


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    try:
        {'record': record, 'stale': stale}.get(mode, lambda _: None)(d)
    except Exception:
        pass


if __name__ == '__main__':
    main()
