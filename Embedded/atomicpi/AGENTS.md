# AGENTS.md

Working conventions for AI agents in `Embedded/atomicpi`.

## Scope

- Work only inside this folder. The git repo root is two levels up (`home-projects`), and the wider working tree has unrelated deletions. Never touch, revert, stage, or commit anything outside this folder.
- Never commit, push, or otherwise write git history unless the user explicitly asks.

## Living docs

- Keep [README.md](README.md) current as work progresses. When something is decided, wired up, installed, or tested, update the README in the same turn: specs, power notes, OS choice, quirks, status checkboxes, and the decisions log.
- "As we go" means small updates often, not a rewrite at the end.

## How to document

- Lead with what was actually observed on this board; mark anything inferred or unverified as such.
- Record quirks and workarounds with enough detail to reproduce them (distro and version, BIOS behavior, exact error, fix).
- Keep entries concise. Tables for specs and inventories, short paragraphs or bullets for procedures.

## Safety

- This board takes 5V through GPIO pins or a breakout board with no reverse-polarity protection to assume. Double-check polarity and current rating in any power guidance, and say so explicitly.
- Never present an untested power or wiring suggestion as verified.

## Verification

- Prefer commands and configs that were actually run over ones written from memory. When verification isn't possible (board not attached), say so plainly.
- Docs-only changes need no tests. When scripts or configs arrive, verify them by execution where reasonable and note the result.
