---
paths:
  - "**/*.md"
  - "**/*.mdx"
  - "**/*.rst"
  - "**/*.txt"
---

# Doc rules (any repo)

Loaded when a doc is read or edited. Global core: `~/.claude/CLAUDE.md`.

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

## Instruction files and doc hygiene

- **Instruction files are an index:** rules and one-line pointers; design
  to `ARCHITECTURE.md`, history to the archaeology docs, status to the
  open-items doc. Use the loading tiers: what every session needs in
  `CLAUDE.md`; rules for part of the tree in `.claude/rules/*.md` with
  `paths:` frontmatter (load when a matching file is touched); procedures in
  a skill (only its description loads until used); reference tables in a
  doc read on demand. `@imports` load in full at start and save nothing.
- **Budget per file:** under 25,000 characters, aiming for 200 lines, with
  a blocking check. Don't restate global rules in a repo file.
- **Docs stay true:** fix a doc the change made wrong or incomplete in the
  same commit; never pad one for a check (a changelog or decision-log line
  is not padding).
- **Short lines:** prose within 100 characters, markdown table rows within
  160, a lone URL or path exempt; `~/bin/line-length-check` enforces it on
  staged lines.
