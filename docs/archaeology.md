# Decisions

Newest first. Plain-words record of owner decisions about this repo and the
global agent rules it carries.

| When | Decision | Why |
|---|---|---|
| 2026-12-10 | Sessions open a local file they want the owner to see in Chrome themselves (`xdg-open`), rather than leaving a file link to click. | Windows Terminal refuses the Linux file links Claude Code prints. |
| 2026-12-10 | The open-items section of background facts is called Context and is pruned every update to what open or paused items rest on. | The old name was unclear and the section had grown into a work log. |
| 2026-12-10 | Open-items docs list only unfinished work under In progress; a task leaves as soon as it finishes. | Finished rows piled up and hid what is still running. |
| 2026-12-08 | Public repos carry no personal health statement about the owner, even as a project's purpose; prompt text that needs it lives in private config. | Health details are private. |
| 2026-12-08 | Unasked work is limited to low-risk changes the tests cover, in every repo. | Spare time should not produce changes the owner must review. |
| 2026-12-08 | mates public history is rewritten to remove owner quotes; test fixtures are allowed by path. | The repo is public. |
| 2026-12-08 | Global rules split: core file, path-scoped code and doc rules, two skills. | Only on-demand parts save context; imports do not. |
| 2026-12-08 | After a history rewrite, retire or rebase old branches and worktrees. | An old branch would push the removed details back. |
| 2026-12-08 | Lines stay within 100 chars (table rows 160), checked on staged lines. | Long lines hide bloat and read badly in diffs. |
| 2026-12-08 | Instruction files stay under 25,000 characters. | They load in full every session. |
| 2026-12-08 | Own repos: push right after every commit; releases and force-pushes wait. | Origin is what the other host and deploys read. |
| 2026-12-08 | Claude co-author and session lines stay on public commits. | Attribution, not private chat. |
| 2026-12-08 | Split files before about 500 lines in the owner's repos. | Small files review and load better. |
| 2026-12-08 | Clean logins, names and personal notes from other public repos, history too. | Same leak this repo had. |
| 2026-12-07 | Quotes, a guest's identity, a profile and the droplet login left history. | The repo is public. |
