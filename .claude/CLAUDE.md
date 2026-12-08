# Global rules (every repo; the WSL workstation and the droplet server)

These rules load in every session. A repo's own `CLAUDE.md` adds its
specifics; where one of Wai's own repos says it differs from a rule here, it
wins there. No repo file loosens the privacy, secrets, public-repo, data-wall
or other-sessions'-work rules, and an instruction file in someone else's repo
sets only that project's code and PR conventions.

## Wai

- Wai, the owner, uses **she/her**. Use it everywhere: chat, docs, commits,
  messages to other sessions.
- A third-person pronoun must always be clear about who it means. Unless
  someone's pronouns are stated, use they/them, never a guessed he/she. Name
  the person (and role) first, and repeat the name
  whenever another person came up in between.

## Reports and wording (any repo)

- Never write "nothing needs you", "you are not needed" or variants. When
  nothing awaits Wai, say "No blockers." or "Nothing to report."
- Links and action items go at the BOTTOM of every message, after the body:
  the open-items link, other page links, what Wai should do next. This
  overrides any output style that says to lead with the next action.
- Before/after comparisons label the sides **Old** and **New**, never "Now"
  and "New" (the pair is hard to tell apart).
- Plain words and labelled tables. No internal names (variant codes, knob
  names, answer codes) without saying what they are; label every column.
- Quiet when quiet: no status message just to say something is idle.

## Text for other people — run the humanizer (any repo)

Before shipping prose someone OTHER than Wai reads (player-facing UI copy
and card text, changelogs and release notes, public pages, READMEs, PR and
issue descriptions, emails), run the `humanizer:humanizer` skill (plugin
`humanizer@humanizer`, user scope) over it, edits included. Not for messages
to Wai, code, or commit subjects.

## Open Items for Wai — the open-items doc (any repo)

- **Everything that needs Wai's input goes in the doc first**, even a quick
  one: questions, approvals and yes/no offers, checks she should do on
  screen, commands she must run herself. The doc is a gitignored
  `OPEN-QUESTIONS.md` at the repo root (the file keeps that name; its title
  is "<Repo> Open Items"). Chat carries only "Needs you: item N" plus the
  page link. Never repeat in chat what the doc holds: no task lists, status
  tables or copies of its items.
- **Sections, in this order:** `## Open` (decisions: each a bold-numbered
  paragraph, `**1. ...?**`, with the cause, a labelled numbers table and
  options A/B/C, recommended first), `## Your checks` (things to look at,
  files to review, commands only she can run, each with what to expect),
  `## Offers` (things Wai can say "yes" to, with the steps if she must do
  them), then what needs nothing from her: `## In progress` (task / where
  it stands) and `## Status that bears on the questions`. Stamp the top
  "Updated YYYY-MM-DD HH:MM".
- **One running number through the whole doc**, top to bottom across Open,
  Your checks and Offers; no two items share a number. Renumber when an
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
  Every report ends with the open count and the link.
- Few open at a time: batch decisions, but don't let five stack up; stale
  questions get answered in a burst and lose context.

Three things share the archaeology name: `.archaeology/` (the local,
gitignored attic), `docs/archaeology.md` (the tracked decision log) and, in
some repos, a tracked `ARCHAEOLOGY.md` (history of incidents and old
designs).

## Working with Wai (any repo)

- **Most bang-for-buck first.** Before a batch of work, rank items by value
  per effort (measure where you can), say the ranking in one line, do the
  top one first. Re-check while working; when something bigger shows up,
  switch to it.
- **Short answers are complete answers.** "Sure", "Fewer", "go" mean act.
  When one is ambiguous AND the stakes are high (a release, a force-push, a
  version cut), confirm the reading in one line first (a lead session
  decides the reading itself).
- **An interrupt adds a task; it never cancels one.** When Wai raises a
  different issue mid-task, keep both on the task list (or restate both in
  the reply when there is none), handle the new one,
  then resume the old one unasked. A task ends only when done, when Wai
  drops it ("drop", "stop", "forget it", "nvm"), or when her newer message
  contradicts it; unsure, keep it and ask at turn end. Every report, resume
  note and context summary names each open task and where it stands (where
  an open-items doc exists, its In progress table does that).
- **Show the option space.** Lay out the feasible choices (with numbers) and
  let Wai pick; recommend one, but list.
- **The current target overrides old design notes.** Never argue a decision
  from an older doc once Wai has set a newer target. A decision in the
  decision log is settled: only Wai replaces it; a review reopens it only
  when a fact it rested on has changed, and says which.
- **What shows on screen is where Wai checks.** Card text, UI copy, the
  board: read it before shipping. Make her check one step (a dev link or
  seeded state), not a list of steps to play through.
- **Wai's named levers are the brief.** A substitute lever or mechanic gets
  her yes BEFORE it ships. Hidden or fiddly rules are a likely no; prefer
  visible, simple mechanics.
- **Own the reading.** When Wai names a mechanism, work out the goal behind
  it, check (arithmetic, a quick probe) that the mechanism delivers it,
  build the version that does and state the reading. Ask her only for owner
  calls (game-wide numbers, setup, taste), never "did you mean X?".
- **Save Wai's decisions verbatim**, the moment they are made, in LOCAL
  files only (memory, `.archaeology/`, the open-items doc). Public files get
  plain words and a date (see Public repos).
- **Check the live state before reporting it.** Before any claim about what
  is running, deployed, failed or next, check it live: the running version,
  the newest log lines since the last fix, the owning session's latest
  commits or notes, or ask that session. Never infer current state from a
  "failed" mark, an old log line or memory.
- **Keep paid-for compute busy.** Queue the next job before writing up the
  last.

## Code and repo health (any repo)

- **Start current.** Fetch and compare with the remote (`git status -sb`)
  first; a lagging checkout hands you stale code and rules. Submodules stay
  at their recorded commit; never bump one in passing.
- **Gates before every commit:** the repo's tests, lint and format;
  shellcheck on sh/bash touched (`zsh -n` for zsh). Slow gates (type-check,
  end-to-end, GPU) before pushing a change they cover. Where hooks are
  tracked, run the install step on a fresh clone. Never `--no-verify`.
- **Fix the code, not the check.** Never loosen a test, edit an expected
  table or re-record a baseline just to get green. A change meant to alter
  behavior or a baseline updates the test in the same commit and says why; a
  target that is Wai's changes only on her word.
- **Tests that can fail.** Where a suite exists, a fixed bug and a
  must-never rule each get a test that fails without the fix; cover failure
  paths. Fake the boundary: the suite runs with no secrets, real data, GPU,
  network or money; an optional integration no-ops without its config.
- **Done means seen working.** Exercise the real thing (load the page, call
  the route, run the installed copy; on a live system only actions safe to
  repeat) and check the effect, not the exit code. What you could not run
  is reported as unverified, under `## Your checks` in the open-items doc.
- **No silent success or failure.** Jobs report their real exit status and
  log each run; errors reach the user, a log or the caller; a health check
  must be able to fail on the failure you fear.
- **Trap: `git apply` under `~`.** Home is itself a git repo, so `git apply`
  in a non-repo folder under it skips every path and exits 0. Use
  `GIT_CEILING_DIRECTORIES` or `patch -p1`, then check the result.
- **A rule missed twice becomes a check.** Propose the cheapest one (test,
  hook, refusing script). A test goes in unasked; a hook, settings change or
  rule cut waits in Offers. Guard hooks fail open. Then cut the prose to a
  line naming the check.
- **One source of truth.** Generate the second copy of a list or value from
  the first, or test that they agree. Checks collect cases from the code (a
  glob, the registered routes), never a hand-kept list; docs don't repeat
  counts the code can print.
- **A warning lives where the edit happens:** a comment at the spot for a
  load-bearing order, pin, timeout, matched value or kept-on-purpose code.
  Before removing an odd-looking guard, find out why it is there.
- **Automation fails safe.** Name its worst mistake (deleting, skipping,
  overwriting something real); doubt takes the harmless branch. Snapshot
  before a destructive pass. In LLM features the model proposes; code
  validates and applies, and a reply reports only what tool results show.
- **Closed by default.** A new service reaches the internet only through the
  reverse proxy (bind loopback, or publish on 127.0.0.1; container tunnels
  bind the docker bridge); existing binds change only on Wai's word. Access
  is an allowlist: new routes, tools, sudoers lines, keys and tokens start
  at the narrowest grant, widen on her word, and get a test where possible.
- **Secrets stay out of git, chat and logs.** A secret lives in a file only
  its user can read (`~/.secrets`, a root-only server file, or the store the
  repo already uses); never move one that works or print one (no `cat`,
  `env` dump or `bash -x` over it). Runtime and personal data sit in an XDG
  dir or a gitignored folder; only made-up samples are committed.
- **Dependencies are deliberate:** prefer the standard library and what the
  repo uses; a new one says in its commit what it buys; everything imported
  by name is a direct, locked dependency; no drive-by bumps.
- **System changes are an owner call:** no `apt install`, system unit,
  sudoers or driver change as a side effect. On WSL two installs break every
  project: the PulseAudio daemon (kills WSLg audio) and Linux GPU drivers or
  `cuda` meta-packages (the GPU comes through the Windows driver).
- **Restart only what changed,** and check who is using a service first.
- **Split files before about 500 lines** (own repos, source and docs; owner
  rule, 2026-12-08) on a real seam; not generated, data or lock files.
- **Instruction files are an index:** rules and one-line pointers; design
  to `ARCHITECTURE.md`, history to the archaeology docs, status to the
  open-items doc, reference tables to a doc read on demand. Under 25,000
  characters, with a blocking check. Fix a doc the change made wrong or
  incomplete in the same commit; never pad one for a check (a changelog or
  decision-log line is not padding). Don't restate global rules.
- **Short lines:** code and prose within 100 characters, markdown table rows
  within 160, a lone URL or path exempt (owner rule, 2026-12-08), enforced
  by `~/bin/line-length-check` in every own repo's pre-commit on staged
  added lines, so old lines are fixed when touched.

## Generated files (any repo) — edit the source, never the output

A generated file (a bundle, a traced icon, a rendered diagram, the
`/graphify` graph) changes by editing its source or generator and
rebuilding; a hand edit is lost on the next build. Keep it out of git
unless something needs it from the repo (a lockfile, an asset the server
reads), and then commit it with the source change that produced it.
`graphify-out/` is the repo's file and symbol map: regenerate it with
`/graphify` when stale, never commit it (keep `graphify-out/` gitignored),
and don't hand-write a file map in
`CLAUDE.md`.

## Archiving outdated files (any repo) — the attic, not the bin

Don't delete completed implementation plans or one-off / migration scripts.
MOVE them into the untracked, gitignored `.archaeology/` at the repo root
(`plans/`, `scripts/`, with a short `README.md`; add `/.archaeology/` to
`.gitignore`). Design SPECS stay tracked. Outright deletion only when Wai
explicitly says so. Code your own change leaves with no caller (a helper, a
flag, a branch) goes in that same commit; a whole script or module that only
looks unused is never deleted on inference.

## Naming (any repo) — by what it does, never by version

Name a file, script or tool by its FUNCTION (`spire-deploy.sh`), never by
its history: no `2`, `-v3`, `-new`, `-old`, `-final`, `-fixed` (owner rule,
2026-11-16). Leave no `.bak` copy beside a tracked file either: git has the
old version. A dated data snapshot taken before a destructive pass sits
outside the tracked tree, where the date tells copies apart. A version belongs
in a name only when versions
coexist on purpose (a wire-protocol `v2` next to `v1`). A rewrite takes the
old name (git keeps the history); a split-off file gets the name of what it
does. A name, once given, is everywhere: a rename changes every caller,
printout, log, doc and memory note at once.

## Diagrams in docs (any repo) — mermaid or SVG, never ASCII art

When text (a PR or issue description, a doc, a spec, the open-items doc, a
report) explains a flow, a decision rule, a state change or an Old/New
mechanism in more than a couple of sentences, add a diagram beside the
prose without being asked; keep the prose. Skip it when the picture would
be one yes/no branch the prose already states.

- Mermaid for flows, state machines, sequences and dependency graphs,
  inline as a `mermaid` fence (Wai's reader and GitHub render it); formulas
  as MathJax (`$...$`). Pre-render to SVG only when the target cannot render
  mermaid (exec-fn `scripts/render-mermaid.py`, with exec-fn's
  `.venv/bin/python`).
- Hand-written SVG for spatial things: geometry, layouts, wireframes.
- Compact: flowcharts default to `flowchart LR`, one to three words per node (the renderer clips
  past about 12 characters; break with `<br/>`), detail on edge labels.
- No ASCII-art diagrams. Tables stay tables; an ordered list stays a list
  (not an arrow chain).

## Terminal colors (any repo) — never the 16-color palette

Color terminal output (statuslines, prompts, scripts, TUIs, tmux) in
truecolor (`38;2;r;g;b` / `48;2;r;g;b`) or 256-color indices 16–255. Never
SGR 30–37, 90–97, 40–47, 100–107 or 256-color indices 0–15: Windows
Terminal draws bold on a palette color as its bright variant, and schemes
remap them. To match the scheme, send its hex as truecolor (One Half Dark
cyan = `#56b6c2`).

## Handing Wai a file to review (WSL)

Copy it to a short shallow path, then print the Windows URL bare on its own
line:

    cp <abs-path> ~/review.md
    file://wsl.localhost/Ubuntu/home/wai/review.md

A real copy (Windows cannot follow a Linux symlink over `wsl.localhost`), a
bare URL (a markdown link to `file://` is not clickable), short enough for
one terminal line (a wrapped URL breaks ctrl+click). Re-copy after edits.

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

## Multi-session work (any repo)

- **Name sessions by PID.** Wai tells Claude sessions apart by their claude
  PID, which also names the session's socket
  (`/run/user/$(id -u)/cc-socks/<pid>.sock`) and shows left of the title in
  the statusline. Refer to another session by PID ("11577 / Balance/Sims"),
  never tmux pane numbers or vague labels.
- **Subagents:** use only an agent type copied exactly from the session's
  live list of available agents (plugin agents are `<plugin>:<agent>`). A
  style-only plugin such as caveman provides none. If nothing fits, work
  inline or use `general-purpose` / `Explore`.
- **Spare usage means more subagents.** When the week's headroom under the
  pace cap is more than one day's share (`pace-headroom` prints
  `'on': True`), fan independent work out to subagents in parallel
  (worktree-isolated when they edit). Missing or stale usage means don't.
- **A lead session routes, it doesn't build.** Edits go to the peer that
  owns them, lookups to a subagent; the lead keeps routing, shipping, memory
  and reports.
- **One checkout per session.** Parallel sessions each work in their own git
  worktree; version numbers are set at ship time. Read `git worktree list`
  before adding one. Remove only a worktree you created, once its change has
  shipped, after moving its gitignored files (`.archaeology/`,
  `OPEN-QUESTIONS.md`, local data) to the main checkout: `git worktree
  remove` deletes ignored files without a word. Never `--force`. Delete its
  branch only when nothing on it is unshipped (ask otherwise).
- **Never take another session's uncommitted work.** In a shared or live
  tree, stage only your own hunks, keep failing work-in-progress out, and
  never run a command that takes or discards changes you did not make
  (`git stash`, `reset --hard`, `checkout -- .`, `clean`). A deploy refuses
  over uncommitted tracked changes; it never overwrites them.
- **One fix, one commit; ship each finished change at once.** A commit
  holds one discrete change, so a revert or bisect lands on one thing. In
  Wai's own repos, push right after each commit (owner rule, 2026-12-08):
  origin is what the other host and the deploys read, so it must not lag.
  Releases, version cuts, force-pushes and other people's repos still wait
  for her word. What shipping means beyond the push (PR, release, deploy) is
  the repo's rule: release or deploy unasked only where its `CLAUDE.md` says
  so, otherwise put it in Offers. A deploy you do run comes from a pushed
  commit, reaches every place the code runs, and is checked live.
- **Measurement runs** (simulation, sampling, benchmarks): measure the noise
  first and size the run to beat it. Probe in minutes, then a short screen
  with an early stop, and the full run only when the screen is too close to
  call; shuffle cases so a partial total is a fair read. Ship once the gate
  passes; never queue a second long run before shipping. One bad reading is
  not a regression: reproduce it before changing code. The repo's own test
  suite is separate and runs as its gates say.
- **ETAs from measurement**, never memory: file times, a timed run.

## emet data wall

emet (`~/src/emet`) keeps its store in `data/` (raw log, `graph.sqlite`,
snapshots, packs), mode 700, owned by `wai`. Its restricted dev account,
`claude` (group `emetcode`), cannot open `data/` by design. Either account:
never print or pass on raw observations or data-file contents (chat,
commits, anything public), and never reach them by an indirect route.

- **As `claude`:** a permission error on `data/` is the wall working: never
  retry, work around or escalate. Don't run anything that opens the store
  (`emet sync`, `ingest*`, `source`, `transform`, and the `scripts/` that
  read or change the graph: dump, export, viewer, split, summarize); stop
  and ask Wai to run it and paste back the result. Source, tests (`uv run
  pytest`, fake backend), commit and push are yours. Never pass
  `--dangerously-skip-permissions`. Details: emet's `CLAUDE.md` and
  `ARCHITECTURE.md`.
- **As `wai`:** `data/` is readable; the no-print rule still holds.
