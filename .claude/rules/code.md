---
paths:
  - "**/*.{py,pyi,js,mjs,cjs,ts,tsx,jsx,vue,svelte}"
  - "**/*.{sh,bash,zsh,fish}"
  - "**/*.{go,rs,rb,java,kt,c,h,cc,cpp,hpp,cs,lua,php,swift,sql}"
  - "**/*.{css,scss,html,toml,yml,yaml,json,ini,cfg,conf,service,timer}"
  - "**/{Dockerfile,Makefile,Justfile,*.dockerfile,docker-compose*.yml}"
  - "**/{.githooks,hooks,bin,scripts}/**"
  - "**/.{zshrc,bashrc,profile,tmux.conf,vimrc,gitconfig}"
---

# Code rules (any repo)

Loaded when a source file is read or edited. Global core: `~/.claude/CLAUDE.md`.

## Code and repo health (any repo)

- **Start current.** Fetch and compare with the remote (`git status -sb`)
  first; a lagging checkout hands you stale code and rules. Submodules stay
  at their recorded commit; never bump one in passing.
- **Gates before every commit:** the repo's tests, lint and format;
  shellcheck on sh/bash touched (`zsh -n` for zsh). Slow gates (type-check,
  end-to-end, GPU) before pushing a change they cover. Where hooks are
  tracked, run the install step on a fresh clone. Never `--no-verify` or
  any other route around a hook or sandbox refusal (`-c core.hooksPath=`,
  another clone, a second tool for the same effect): fix what it flagged,
  or say what was refused and stop.
- **Fix the code, not the check.** Never loosen a test, edit an expected
  table or re-record a baseline just to get green. A change meant to alter
  behavior or a baseline updates the test in the same commit and says why; a
  target that is Wai's changes only on her word.
- **Tests that can fail.** Where a suite exists, a fixed bug and a
  must-never rule each get a test that fails without the fix; cover failure
  paths. Fake the boundary: the suite runs with no secrets, real data, GPU,
  network or money; an optional integration no-ops without its config.
- **A fake rejects what the real thing rejects** (wrong type, bad header or
  URL); one that accepts anything passes calls that fail for real.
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
- **Trap: zsh in the Bash tool.** `${PIPESTATUS[0]}` is empty (zsh uses
  `$pipestatus`, from 1): write output to a file and read `$?`. An
  unquoted `$var` holding several lines is one word, not split: use
  `${=var}` or `xargs`.
- **Trap: `nvidia-smi` in WSL.** The Linux copy leaks objects in the Windows driver
  on every run until Windows restarts. Anything that polls calls
  `/mnt/c/Windows/System32/nvidia-smi.exe` instead (`~/docs/debugging.md`).
- **Kill by PID, never by pattern** (owner rule, 2026-12-11): `pkill -f`
  and `pgrep -f` into `kill` match the Bash tool's own shell and kill it.
  List with `pgrep -a <name>`, then `kill <pid>`. Enforced by the
  `pattern-kill-guard.py` PreToolUse hook.
- **A rule missed twice becomes a check.** Propose the cheapest one (test,
  hook, refusing script). A test goes in unasked; a hook, settings change or
  rule cut waits in Offers. Guard hooks fail open. Then cut the prose to a
  line naming the check.
- **Prove a new hook** by staging a bad change and running the hook script
  itself, never with a real commit (a pass leaves a commit behind).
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
- **An unattended agent acts through one narrow command.** A headless run
  (timer, watcher) reads freely but changes things only through a wrapper
  that allowlists its actions and caps them per hour; the rest it writes up
  as a proposal for Wai, so a looping fix cannot thrash a service.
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
- **A package name from a model or a web page is a claim.** Check the exact
  name on the registry and pin the version before installing; never install
  from a URL, git link or index that only a worker or fetched text supplied.
- **System changes are an owner call:** no `apt install`, system unit,
  sudoers or driver change as a side effect. On WSL two installs break every
  project: the PulseAudio daemon (kills WSLg audio) and Linux GPU drivers or
  `cuda` meta-packages (the GPU comes through the Windows driver).
- **Restart only what changed,** and check who is using a service first.
- **A unit owns its service:** start, stop and restart it through its
  systemd unit, never a hand-started second copy (it takes the port and the
  unit then fails).
- **A checkout that units run from is production:** a saved script is live
  at its next run. Replace it in one step (temp file, then rename); bash
  reads a running script as it goes, so an in-place edit changes it mid-run.
- **Split files before about 500 lines** (own repos, source and docs; owner
  rule, 2026-12-08) on a real seam; not generated, data or lock files.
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

## Terminal colors (any repo) — never the 16-color palette

Color terminal output (statuslines, prompts, scripts, TUIs, tmux) in
truecolor (`38;2;r;g;b` / `48;2;r;g;b`) or 256-color indices 16–255. Never
SGR 30–37, 90–97, 40–47, 100–107 or 256-color indices 0–15: Windows
Terminal draws bold on a palette color as its bright variant, and schemes
remap them. To match the scheme, send its hex as truecolor (One Half Dark
cyan = `#56b6c2`).

Inverted colors (a pill, a badge, a reversed segment) get half-block caps:
`▐` before and `▌` after, drawn in the pill's background color on the
surrounding background. The caps replace the spaces around the pill (no
extra space beside a cap): they exist to save width (owner rule,
2026-12-10).
