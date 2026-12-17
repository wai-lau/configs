---
name: open-items
description: >-
  Use whenever something needs Wai's input (a question, approval, yes/no
  offer, a check on screen, a command only she can run), when she answers one,
  or when reporting open items. Runs the repo's OPEN-QUESTIONS.md open-items
  doc and its published page.
---

# Open items for Wai

- **Everything that needs Wai's input goes in the doc first**, even a quick
  one: questions, approvals and yes/no offers, checks she should do on
  screen, commands she must run herself. The doc is a gitignored
  `OPEN-QUESTIONS.md` at the repo root (the file keeps that name; its title
  is "<Repo> Open Items"). Chat carries only "Needs you: item N" plus the
  page link. Never repeat in chat what the doc holds: no task lists, status
  tables or copies of its items.
- **Sections, in this order:** `## Open` (decisions: each a bold-numbered
  paragraph, `**1. ...?**`, with the cause, a labelled numbers table and
  options A/B/C, recommended first), `## Offers` (things Wai can say "yes"
  to, with the steps if she must do them), `## Your checks` (only what
  Claude cannot check itself: her eyes on a screen, her taste, a command only
  she can run, each with what to expect; anything Claude can read, run or
  test, it checks itself and reports the result instead (owner rule,
  2026-12-10); order: Open, then Offers, then checks), then what needs
  nothing from her: `## In progress` (task / where
  it stands; only unfinished work: a task leaves the moment it finishes,
  owner rule 2026-12-10) and `## Context` (only facts another item in the
  doc rests on), and last
  `## Paused` for items of work Wai paused (still bold-numbered, never
  `###` headings). Stamp the top
  "Updated YYYY-MM-DD HH:MM".
- **Prune In progress and Context on every update** (owner rule,
  2026-12-11), in every open-items doc. In progress: check each row
  against the live state (commits, running jobs, the owning session) and
  drop or restate anything finished or stale. Context: a fact stays only
  while an item in Open, Offers, Your checks, In progress or Paused still
  rests on it; drop the rest.
- **One running number through the whole doc**, top to bottom across Open,
  Offers and Your checks; no two items share a number. Renumber when an
  item leaves; use those numbers in chat.
- **Chat and page options always match:** same letters, same order, same
  meaning. Letters run A, B, C top to bottom, never out of order; the
  recommended option is A.
  Rewriting a question re-letters every option and says so in chat. Before
  acting on a letter, read it back in words in one line.
- **Answered questions leave the doc, in two places:** Wai's exact words go
  to the gitignored `.archaeology/answered-questions.md` (a table, newest
  first: when, question, answer verbatim, reading taken); the decision in
  plain project words (no quotes, no jargon, no answer codes) goes to the
  tracked `docs/archaeology.md` (a table, newest first: when, what, why),
  committed by path with the next ship. In a repo Wai does not own, ignore
  the attic through `.git/info/exclude` and keep no tracked decision log.
  The decision also goes to project memory and, where kept, the repo docs.
- **Question numbers and option letters die with the answer.** Afterwards,
  logs, memory, docs, code and reports name the decision in words ("the
  boss's paths may each get a per-tier hit table"), never "1a" or "your 3D".
  The answer log keeps her words beyond the letter itself.
- **Publish it as an Artifact page titled "<Repo> Open Items"**, one per
  repo, same URL every time. Render it with `~/.claude/questions-page.py
  OPEN-QUESTIONS.md <out.html> "<version>" "<Repo> Open Items"` (both
  positional; pass `""` for no version; out.html in the scratchpad), then
  publish that file and keep its URL in the repo's project memory.
  `hooks/open-items-page.py` records each publish (the statusline title
  links to the page) and blocks a stop while the doc is newer than the page.
  A report ends with the open count and the link only when something waits on
  Wai: an open question, an offer or a check. With only In progress,
  preferences or context on the page, no link (owner rule, 2026-12-17).
- Few open at a time: batch decisions, but don't let five stack up; stale
  questions get answered in a burst and lose context.

Three things share the archaeology name: `.archaeology/` (the local,
gitignored attic), `docs/archaeology.md` (the tracked decision log) and, in
some repos, a tracked `ARCHAEOLOGY.md` (history of incidents and old
designs).
