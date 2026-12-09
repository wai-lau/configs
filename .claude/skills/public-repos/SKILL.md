---
name: public-repos
description: >-
  Use before pushing to a public repo, opening or editing a PR or issue,
  writing a README or other public doc, untracking files, or rewriting git
  history to remove private details. Covers PR rules, what stays local,
  quotes, logins, the pre-push leak check and history rewrites.
---

# Public repos and pull requests

## Pull requests (any repo) — docs first, drafts until Wai reviews

- Before any PR exists (draft included), update every user-facing doc the
  change makes wrong or incomplete, read it back against the code, and tick
  the template's docs box.
- PRs to other people's repos open as drafts until Wai has reviewed them,
  with no issues opened or linked, until she says so.
- When "What changed" runs past about 100 words, put a `## TL;DR` above it
  (one or two lines on what the feature does). Match the title's form and
  capitalization to the repo's recently merged PRs. When it helps, a PR that
  changes what users see gets a screenshot, taken from a demo or test
  instance with made-up data, never from her server.
- Public text under her name (issues, PRs, comments, commits) never names
  titles in her library, people on her server, or anything else from her own
  usage; use generic examples. GitHub keeps edit history: get it right first.

## Public repos (any repo) — private things stay local

Check visibility first (`gh repo view --json visibility`; no remote yet:
treat as public). In a public repo:

- **Local only** (gitignored, still on disk): the verbatim answer log,
  internal audit and review write-ups, agent briefs and session state
  (`.mates/`, and `.claude/` apart from what the repo tracks on purpose: its
  instruction file, hooks, commands, scripts), finished plans, research data
  that labels real people. Ignoring does not untrack, and an untrack deletes
  the file on the other host at its next pull or deploy: a local-only file
  found tracked goes to the open-items doc first. `git ls-files -ci
  --exclude-standard` lists candidates; most are force-added on purpose.
- **No verbatim Wai quotes**, instruction files included: not in code
  comments, docs, commit messages, changelogs, PR or issue text. State the
  decision in plain words with its
  date: `(owner rule, 2026-10-31: no shown number above about 800%)`, never
  her exact sentence in quotation marks. Her words live only in local files
  (`.archaeology/answered-questions.md`, memory, the open-items doc), backed
  up to the PRIVATE repo `wai-lau/private-archaeology` (`~/.private-archaeology`,
  nightly `sync.sh`; extra repo paths in `extra.txt`, single files in
  `files.txt`). Before cleaning quotes out of public code, copy them into
  that repo's `.archaeology/`; never straight into `~/.private-archaeology`,
  which the nightly sync rebuilds from scratch.
  This file's verbatim history is in `~/.claude/.archaeology/CLAUDE.verbatim.md`.
- **Every repo Wai owns runs `~/bin/public-leak-check` as its pre-push hook**
  (owner rule, 2026-12-08): it blocks owner quotes, logins/emails and named
  people (private list `~/.config/leak-check/names.txt`) in pushes to a
  public remote. Fix the commit, or add a visible regex to `.leak-allow`;
  never bypass. `public-leak-check --history` verifies a history rewrite
  before its force-push.
- **No SSH logins, server IPs or private details in a public repo**,
  instruction files included: keep `user@host` in `~/.secrets` and refer to
  it by variable. Private details: anyone's health, job or media usage, and
  the names of private people (guests, family). Public handles and credits
  (the repo owner, a maintainer, a licensed author) and the public site URL
  are fine. Once pushed it stays in history until rewritten.
- **Agent instruction files stay public and tracked** (`CLAUDE.md`,
  `AGENTS.md`); working words for the agent setup are fine there, and so are
  the Claude co-author and session-link lines on commits (attribution, not
  private chat; owner rule, 2026-12-08). Every other public doc (README,
  specs, results) and every commit subject reads as plain project text: no
  agent jargon (lead, peer, subagent, model names), no chat quotes, no
  private paths. Don't rewrite history to remove old copies unless Wai asks.
- **After a history rewrite**, retire or rebase every branch, worktree and
  clone that still holds the old commits (both hosts) before anyone pushes
  from them; a push of an old branch puts the removed details back.
  Keep filter-repo's commit map: move each other checkout to the mapped
  commit, fix old ids cited in local docs, then expire reflogs and gc on
  every host once the backup bundle verifies. GitHub still serves old
  commits by id until its Support purges them: put that request in the
  open-items doc. Forks keep their own copy: check them too.
- **Rewrite mechanics.** Work in a clone under `~/.cache/` (the scratchpad
  dies on reboot). The leak check reads line by line, so also scan for
  quotes whose closing mark is on a later line (skip a template whose first
  line ends at the opening mark). Verify on the rewritten clone itself:
  `--history` in the real checkout also scans stashes and old agent
  branches. Bundle only unreachable tips whose history is whole, or
  `git bundle` aborts. Run every `gh` command with `-R owner/repo`: from the
  wrong folder it edits another repo's PR.
