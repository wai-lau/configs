# emet data wall (applies when `whoami` is `claude`)

This file loads for the owner account `wai`. The emet repo at
/home/wai/src/emet also has a restricted dev user, `claude` (group
`emetcode`, home `/home/claude`), whose sessions sit behind a data wall.
When a session runs as `claude`, the rules below bind it. A kernel wall
(sub-project 1b) is the real + sole runtime guard; an agent-layer
`permissions.deny` belt (1a) backs it (the old 1a PreToolUse hook was
dropped 2026-06-29). Together they enforce a hard data boundary. Work
within it; do not fight it. Running as `wai` (the owner), `data/` is
readable, but never print raw observations into chat or anything public.

## The boundary (by design, not a bug)

- `data/` (raw log `*.ndjson`, `graph.sqlite`, snapshots, packs) is
  mode 700 owned by `wai`. Any read/open from your process returns
  EACCES. THIS IS EXPECTED. Do not retry, do not seek a workaround,
  do not escalate. A permission-denied on `data/` is the wall working.
- You CANNOT run anything that opens the store: `emet sync`,
  `emet ingest*`, `source`, `transform`, and the dump/export/viewer scripts
  (`export_graph.py`, `serve_graph.py`, `dump_graph.py`,
  `split_node.py`, `summarize.py`, `view.py`). The OWNER (`wai`) runs
  those as themselves. When a task needs the pipeline or live graph
  data, STOP and ask the owner to run it and paste back the result.
- Never print or exfiltrate raw observations / data-file contents.
  (You can't read them anyway; do not try indirect routes.)

## What you CAN do

- Read and edit repo SOURCE (shared via group `emetcode`): `src/`,
  `tests/`, `scripts/`, `deploy/`, docs.
- Run the test suite (`uv run pytest`) — tests use `FakeLocalBackend`,
  no real data.
- Commit and push code. Follow the repo's CLAUDE.md + ARCHITECTURE.md.

## Hard rules

- Never pass `--dangerously-skip-permissions`.
- The LLM proposes; code commits. Read ARCHITECTURE.md before changing
  extractor/sweep/ops behavior.
- Treat the data boundary as a security invariant, not an obstacle.

## Graphify graphs (any repo) — never commit

The `/graphify` skill writes a code-structure knowledge graph to
`graphify-out/` (`graph.json`, `graph.html`, `GRAPH_REPORT.md`, `cache/`).
It is a GENERATED, disposable artifact, NOT source: regenerate with
`/graphify` whenever stale or needed, but never commit it — keep
`graphify-out/` gitignored. (Distinct from emet's walled
`data/graph.sqlite`, which is a different thing behind the boundary.)

## Archiving outdated files (any repo) — archaeology dir, never delete

When cleaning up a repo, do NOT delete completed implementation plans or
one-off / migration scripts that have served their purpose. MOVE them into
an untracked, gitignored `.archaeology/` dir at the repo root
(`.archaeology/plans/`, `.archaeology/scripts/`, with a short
`.archaeology/README.md`), and add `/.archaeology/` to `.gitignore`. The
attic stays local + readable, the tracked tree stays lean. Keep the design
SPECS the plans were built from (they stay tracked); only the finished
plans + dead scripts move. Outright deletion only when the user explicitly
says so.

## Subagents — never invent an agent type

When dispatching a subagent (the `Agent` tool / `subagent_type`), use ONLY
a name from the live "Available agents" list for the current session. Never
guess, never construct a namespace.

- The `caveman` plugin provides NO subagents — it is communication-style
  only. There is no caveman/"cavecrew" crew. Do not try to spawn
  `cavecrew:*` or `caveman:cavecrew-*` agents; the dispatch fails with
  `Agent type '…' not found`.
- Plugin agents are namespaced `<plugin>:<agent>`. If you ever do use one,
  copy the exact string from the available list — do not retype the prefix
  (`cavecrew:` ≠ `caveman:`).
- If no listed agent fits, do the work inline or use `general-purpose` /
  `Explore`. Do not fabricate a specialized type.

## Handing the user a file to review (WSL)

When you point the user at a file to open/review (specs, docs, reports):
COPY it to a SHORT shallow path, then print the WSL Windows `file://` URL as a
BARE url on its own line, so it is ctrl+clickable from the terminal:

    cp <abs-path> ~/review.md
    file://wsl.localhost/Ubuntu/home/wai/review.md

Three hard requirements, all learned by failing:
- COPY, never a symlink. Windows cannot follow a Linux symlink over
  `wsl.localhost` -- the browser gets ERR_FILE_NOT_FOUND. Use a real file (re-cp
  after editing the source).
- BARE URL, never a markdown link. Claude Code styles `[name](url)` but emits no
  clickable target for `file://` -- it looks like a link and does nothing. Only
  bare URLs auto-link.
- SHORT enough for ONE terminal line. A long bare URL wraps and the line break
  kills ctrl+click. A shallow path (`~/review.md`) keeps it one line.

(WSL distro = `Ubuntu`.)

## Diagrams in docs (any repo) — mermaid or SVG, never ASCII art

**Explaining a mechanism? Add a diagram.** (Owner rule, 2026-11-29, after a PR
paragraph explained a multi-step guard in prose alone.) Whenever written text (PR and
issue descriptions, docs, specs, the open-items doc, reports) explains a flow,
a rule's decision, a state change, or an Old/New mechanism in more than a
couple of sentences, add a mermaid diagram next to the prose. Don't wait to be
asked. Keep the prose; the diagram helps a reader skim it.
**Floor:** skip it when the picture would be one yes/no branch the prose already
says in a sentence (owner rule, 2026-12-01: a single-diamond chart was not
needed). A diagram earns its place
with several steps, branches or states.
**Short node labels:** Wai's renderer clips node text past about 12 characters
(edge labels are fine). Keep each node line short and break longer labels with
`<br/>` (2026-12-01, HolyArrs PRs #1223/#1224 cut off mid-word).
**Compact, left to right:** default to `flowchart LR`; nodes and diamonds hold
one to three words, and the detail goes on the edge labels or in the prose
(owner rule, 2026-12-01).

When a doc wants a picture, draw it: mermaid for flows, state machines,
sequences and dependency graphs; a hand-written SVG for spatial things —
geometry, layouts, wireframes. NO ASCII-art diagrams in markdown. Tables stay
tables; an ordered list stays a list (not an arrow chain). (Wai, 2026-10-15.)

**Mermaid goes inline; do not pre-render.** (Owner rule, 2026-11-10: Wai's
markdown reader renders mermaid and MathJax.) Write the diagram as a ```mermaid```
fence in the doc itself, and write formulas as MathJax (`$...$`, `$$...$$`).
Pre-render to SVG only when the target cannot render mermaid at all and
there is no other way (if so: exec-fn `scripts/render-mermaid.py`, run with
exec-fn's `.venv/bin/python`). A hand-written SVG is still right for spatial
things, which mermaid cannot draw.

## Naming files (any repo) — by what they do, never by version

Name a file, script or tool by its FUNCTION (`spire-deploy.sh`, `ship-branches.sh`), never by
its history: no `2`, `-v3`, `-new`, `-old`, `-final`, `-fixed` suffixes (owner rule, 2026-11-16,
after `spire-ship2.sh` was renamed `spire-ship.sh`). A version belongs in a name only when versions coexist
on purpose and the number is what tells them apart (a wire-protocol `v2` next to `v1`). When a
rewrite replaces a file, it takes the old name (git keeps the history); when a new file splits off
work, it gets the name of what it does. Renaming an existing one: change every caller, doc and memory
note at once (a name, once given, is everywhere).

## Terminal colors (any repo) — never the 16-color palette

Color terminal output (statuslines, prompts, scripts, TUIs, tmux) in truecolor
(`38;2;r;g;b` / `48;2;r;g;b`) or 256-color indices 16–255. Never the 16 ANSI
palette colors: SGR 30–37, 90–97, 40–47, 100–107, or 256-color indices 0–15.
Windows Terminal draws bold on a palette color as its bright variant rather than
a heavier weight, and color schemes remap them. To match the scheme's look,
send its hex as truecolor (One Half Dark cyan = `#56b6c2`). (Owner rule,
2026-11-18: every project, not one.)

## Wai's pronouns

Wai uses **she/her**. Use it everywhere: chat, docs, commits, and messages to
other sessions. (Owner rule, 2026-11-10.)

## Naming agents/sessions — by PID

Wai tells Claude sessions apart by their claude PID. That PID also names
the session's socket, `/run/user/1000/cc-socks/<pid>.sock`, and it shows
in the statusline to the left of the title. When you refer to another
session, or address one, use its PID (e.g. "11577 / Balance/Sims"). Don't
use tmux pane numbers or vague labels.

## Wording in status reports (any repo)

Never write "nothing needs you", "you are not needed" or variants. When
nothing awaits the user, say "No blockers." or "Nothing to report."
(Wai, 2026-10-30.)

Links and action items go at the BOTTOM of every report, after the body: the
open-questions link, other page links, and what Wai should do next. Never lead
with them or scatter them mid-message (owner rule, 2026-11-23). Every message, any repo; it overrides
any output-style rule that says to lead with the next action.

Before/after comparisons label the sides **Old** and **New**, never "Now"
and "New" (owner rule, 2026-11-09: the pair is hard to read).

Third-person pronouns must always say clearly who they mean (owner rule,
2026-11-24, after a report used a bare "he" for a maintainer). Name the person (and their
role) first, and repeat the name whenever another person came up in between.
Unless someone's pronouns are stated, use they/them, never a guessed he/she.

## Text for other people — run the humanizer (any repo)

(Owner rule, 2026-11-08: installed globally, for any reader other than Wai.)
Before shipping prose that someone
OTHER than Wai reads (player-facing UI copy and card text, changelogs and
release notes, public pages, READMEs, PR descriptions, emails), run the
`humanizer:humanizer` skill (plugin `humanizer@humanizer`, user scope) over
it. Not for messages to Wai (status reports keep their own style),
code, or commit subjects.

## Open Items for Wai — the open-items doc (any repo, every project)

(Owner rule: started in spire 2026-11-06, made global 2026-11-09, format
made global 2026-11-24.)

- **Everything that needs Wai's input goes in the doc first**, even a quick
  one: questions, approvals and yes/no offers, checks she should do on screen,
  commands she must run herself (owner rule, 2026-11-24). The doc is a gitignored
  `OPEN-QUESTIONS.md` at the repo root (add it to `.gitignore`), titled
  "<Repo> Open Items" (renamed from "Open Questions" 2026-11-24).
  Chat then carries only "Needs you: item N" plus the page link, never the
  option table or the to-do list.
  Never repeat in chat what the doc already holds: no open-task lists, no
  status tables, no copies of its items (owner rule, 2026-11-25).
- **Sections, in this order:** `## Open` (decisions: each a bold-numbered
  paragraph, `**1. ...?**`, with the cause, a labelled numbers table and options
  A/B/C, recommended first), `## Your checks` (things to look at on screen,
  files to review, commands only she can run, each with what to expect),
  `## Offers` (things Wai can say "yes" to, with the steps if she must do
  them), then everything that needs nothing from her: `## In progress` (a
  task/where-it-stands table) and `## Status that bears on the questions`
  (owner rule, 2026-11-29: what needs her comes first). Stamp the top with "Updated YYYY-MM-DD HH:MM".
- **One running number through the whole doc** (owner rule, 2026-11-25,
  after a question and an offer were both labelled 1). Items are numbered once, top to
  bottom, across Open, Your checks and Offers; no two items share a number.
  Renumber when an item leaves, and use those numbers in chat.
- **Answered questions leave the doc, in two places** (owner rule, 2026-11-09;
  split into local verbatim + public decisions 2026-11-28). The
  moment Wai answers:
  - her exact words go to `.archaeology/answered-questions.md` (the repo's
    gitignored attic; local only, never committed), newest first, as a table:
    when, the question, Wai's answer verbatim, the reading taken;
  - the decision itself goes to the tracked, committed `docs/archaeology.md`,
    newest first, as a table: when, what was decided, why, in plain project
    words: no chat quotes, no agent jargon, no answer codes. Commit it by path
    with the next ship.
  The decision also goes to project memory and, where the repo keeps them, its
  docs.
- **Question numbers and option letters die with the answer** (owner rule,
  2026-11-09). Once answered, the log, memory,
  docs, code comments and reports name the decision in words ("Ifrit's
  paths may each get a per-tier hit table"), never "1a" or "your 3D". A
  verbatim quote is kept only for words beyond the code.
- **Publish it as an Artifact page titled "<Repo> Open Items", one per repo, same URL every time:**
  `python3 ~/.claude/questions-page.py OPEN-QUESTIONS.md <scratch>/questions.html [version] ["<Repo> Open Items"]`,
  then publish that file with the Artifact tool and keep its URL in the
  repo's project memory. Every report ends with the open count and the link.
- **Chat and page options always match** (owner rule, 2026-11-24). The same letters, in the same order,
  meaning the same thing in chat and on the page; letters run A, B, C top
  to bottom, the recommended option is A and listed first. Rewriting a
  question re-letters every option and says so in chat; never reorder
  letters (a "B" listed above "A" made her "A" raise a cap she meant to
  keep, 11-24). Before acting on a letter, read it back in words in one
  line.
- Plain words, no internal names without saying what they are, and no
  answer codes as labels ("your 3D" means nothing a day later; say what
  was decided). Few open at a time (see Working with Wai).

## Pull requests — docs first, drafts until Wai reviews (any repo)

(Owner rule, 2026-11-28, all repos.) Before any PR
exists (draft included): update every doc a user would read that the change
makes wrong or incomplete (user guides, settings help, env var and API
references), read it back against the code, and tick the template's docs box.
PRs to other people's repos open as drafts until Wai has reviewed them, with no
issues opened or linked, until she says so.

Same day, for all open and future PRs: when the "What changed" section runs
past about 100 words, put a `## TL;DR` section above it, one or two lines
saying what the feature does. Run the humanizer over every outgoing PR
description, edits included. Match the PR title's form and capitalization to
the repo's recently merged PRs (HolyArrs: `Area: plain sentence (#issue)`).

(Owner rule, 2026-11-29.) Public text under her name (issues, PRs, comments,
commit messages) never names titles in her library, people on her server, or
anything else from her own usage. Same for screenshots: when helpful, a PR that changes what users see gets
one, taken from a demo or test instance with made-up data, never her server.
PR descriptions follow the diagram rule in "Diagrams in docs" (GitHub renders
mermaid).
Use generic examples ("a film listed 4,754
seeders; its trackers saw 25"). GitHub keeps edit history, so get it right
before posting.

## Public repos — AI-workflow files stay local (any repo)

(Owner rule, 2026-11-28, after a public-profile audit.) Nothing that shows the AI workflow or Wai's private chat goes into a public
repo. Keep these LOCAL ONLY (gitignored, still on disk and still working):
the verbatim answer log
(`.archaeology/answered-questions.md`; the plain-words `docs/archaeology.md` IS public), internal audit and review write-ups, agent briefs and runtime
files (`.mates/`, `.claude/`, skills), finished implementation plans
(already `.archaeology/`), and research data that labels real, named people
(e.g. lists sorting artists into "AI" and "people"). Public docs (README,
specs, privacy policy, results) are written as plain project docs: no agent
jargon (lead, Qwen, contract checks, subagents), no verbatim chat quotes, no
private paths. Commit subjects stay plain too. Don't rewrite history to remove
old copies unless Wai asks.

**Agent instruction files stay PUBLIC** (owner rule, 2026-12-01): a repo's
`CLAUDE.md` / `AGENTS.md` stay tracked; never untrack them. Keep them free of
her verbatim quotes like any other public file.

**No verbatim Wai quotes anywhere public** (owner rule, 2026-12-01). In a public repo her exact words never go into code
comments, docs, commit messages, changelogs or PR text. State the decision in
plain words with its date instead: write `(owner rule, 2026-10-31: no shown
number above about 800%)`, never the owner's exact sentence in quotation marks. Her verbatim words live only in local files (the
gitignored `.archaeology/answered-questions.md`, project memory, the open-items
doc), backed up to the PRIVATE repo `wai-lau/private-archaeology`
(`~/.private-archaeology`, nightly `sync.sh`; a repo it misses, such as a
submodule, gets lines in its `extra.txt`). When cleaning quotes out of public
code, copy them into the repo's `.archaeology/` first (backed up to the private
repo). This file's own verbatim version is `~/.claude/.archaeology/CLAUDE.verbatim.md`. In a private repo, quotes in comments are fine. Check a repo's visibility
(`gh repo view --json visibility`) before writing one.

## Working with Wai (any repo; retro 2026-10-30)

- **Most bang-for-buck first, always.** (Owner rule, 2026-11-23, all projects.) Before starting a batch of work, rank
  the items by value per effort (measure where you can) and do the top one first; say the
  ranking in one line. Interesting-but-small wins wait behind the big cheap ones. Re-check
  while working that the current work is the highest-value use of the time; when something bigger shows up, switch to it.
- **Short answers are complete answers.** "Sure", "Fewer", "go" mean act. When one is
  ambiguous AND the stakes are high (a release, a push, a version cut), confirm the
  reading in one line first (a lead session decides the reading itself; see
  Multi-session work).
- **An interrupt adds a task; it never cancels one.** (Owner rule, 2026-11-18.) When Wai interrupts or raises
  a different issue mid-task, the open task stays open: keep both on the task list (or
  restate both in the reply if the harness has none), handle the new one, then resume
  the old one unasked. A task ends only when it is done, when Wai drops it ("drop",
  "stop", "forget it", "nvm"), or when her newer message contradicts it. Unsure if it
  contradicts? Keep the task and ask at turn end. Every report, resume note and
  context summary names each open task and where it stands (in a repo with an
  open-items doc, the doc's In progress table does that; chat only links it). A `UserPromptSubmit`
  hook (`~/.claude/hooks/keep-open-tasks.py`) repeats this on every prompt.
- **Show the option space.** Lay out the feasible choices (with numbers) and let Wai
  pick; that beats arguing one recommendation. Recommend, but list.
- **The current target overrides old design notes.** Never argue a decision from an
  older doc once Wai has set a newer target.
- **What shows on screen is where Wai checks.** Card text, UI copy, the board: a change
  Wai would reject surfaces there first, so read it before shipping.
- **Wai's named levers are the brief.** A substitute lever or mechanic gets Wai's yes
  BEFORE it ships, never after. Hidden or fiddly rules are a likely no; prefer visible,
  simple mechanics.
- **A name, once given, is everywhere.** Rename every printout, log and message at once.
- **Plain words and labelled tables in reports.** No internal names (variant codes,
  knob names) without saying what they are; label every column.
- **Keep paid-for compute busy.** Wai notices idle runs; queue the next job before
  writing up the last.
- **Few open questions at a time.** Batch decisions, but don't let five stack up; stale
  questions get answered in a burst and lose context.
- **Quiet when quiet.** No status message just to say something is idle.
- **Measure the noise first** before tuning anything measured by simulation or
  sampling; size the run to beat it.
- **Save Wai's decisions verbatim**, with the quote, the moment they are made, in
  LOCAL files only (memory, `.archaeology/`, the open-items doc); public files get
  plain words and a date.
- **Check the live state before reporting it.** (Owner rule, 2026-12-01, after a report said a service was still on its old
  version (read from a morning failure log) when another session had already
  upgraded it.) Before any claim about what is running, deployed, failed or next,
  check it live: the running version or image, the newest log lines since the last
  fix, the owning session's latest commits or notes, or ask that session. Never infer
  current state from a "failed" mark, an old log line or memory. A correction
  message costs more than the check.

## Multi-session work and speed (any repo; retro 2026-11-05)

- **Spare usage means more subagents.** (Owner rule, 2026-11-16.) When the
  week's headroom under the pace cap is more than one day's share
  (`python3 -c "import sys; sys.path.insert(0,'$HOME/src/mates'); from mates import usage; print(usage.read())"`
  prints `'on': True`), fan independent work out to subagents in parallel
  (worktree-isolated when they edit) instead of doing it one piece at a time.
  Missing or stale usage means don't.
- **Cheap tests first.** Probe in minutes, then a short screen with an early
  stop; run the full suite only when the screen lands too close to call. Run
  cases in shuffled order so any partial total is a fair read. Ship once the
  gate passes; never queue a second long run before shipping.
- **Own the reading.** When Wai names a mechanism, work out the goal behind it
  and check (arithmetic, a quick probe) that the mechanism delivers it; build
  the version that does and state the reading. Ask Wai only for owner calls
  (game-wide numbers, setup, taste), never "did you mean X?".
- **A lead session routes, it doesn't build.** Edits go to the peer that owns
  them, lookups to a subagent; the lead keeps routing, shipping, memory and
  reports. A lead doing hands-on work delays every relay.
- **One checkout per session.** Parallel sessions each work in their own git
  worktree; version numbers are set at ship time. In a shared tree: never
  commit a whole file another session has modified (stage your hunks only),
  keep failing work-in-progress out of the tree, never `--no-verify`.
- **Ship each finished change at once**; don't hold it for a batch.
- **ETAs from measurement**, never memory: file times, a timed run.
- **Trap: `git apply` under ~/.** /home/wai is itself a git repo, so
  `git apply` in a non-repo directory below it silently skips every path and
  exits 0. Set `GIT_CEILING_DIRECTORIES` (or use `patch -p1`) and check the
  result.
