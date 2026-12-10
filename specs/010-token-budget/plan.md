# Implementation Plan: Token budget

**Branch**: `claude/010-token-budget-d46589` | **Date**: 2026-12-11 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/010-token-budget/spec.md` (approved by Fio on 2026-12-11), with [baseline.md](baseline.md) and [findings.md](findings.md).

## Summary

Cut the guidance words a vibebiz session loads, outside packaging, by about half, without touching strategic logic. Three moves, in this order of saving:

1. **Load by branch.** Each `core/` module keeps in its main file what every path needs; each branch moves to a reference under `core/<module>/` reached by a pointer that names its trigger. Lenses, examples and the six `SKILL.md` lose duplicates and no-ops (findings F3, F5–F8, S).
2. **Select from tables, open one file.** The framework index carries each card's selection facts, generated at build; the router opens only the chosen card (F1). `help` answers from a docs question index (F3d, S12–S14).
3. **Mechanical work in code.** An optional reference command, `templates/workspace/vibebiz_ws.py` (Python 3.10 standard library), rebuilds the table of contents, writes the `status` rows and the coverage table, and lists the askable frontier; build-time tables cover what depends only on the plugin's files. Every step keeps a short rule for sessions without a shell (F4; Settled Decision 6).

A build check measures each skill's load path against its budget (FR-017). Each cut runs the eval suites that cover the modules it touches (SC-008, SC-008a). Spec 009 lands first; `src/skills/package/SKILL.md` and the working page's loads (FR-010) change only after it merges (Settled Decision 9).

## Technical Context

**Language/Version**: Markdown guidance (`SKILL.md`, `core/`, `packs/`); Python 3.10 standard library for the build, the checks and the optional reference command (the version Cowork's VM ships)

**Primary Dependencies**: none new. Builds on `scripts/build_plugin.py`, `scripts/checks/framework_map.py`, `scripts/checks/frontmatter.py`, and, for FR-010, spec 009's per-part guides and `templates/exports/pack.py`

**Storage**: the user's workspace files, unchanged (`specs/001-idea-to-prd/contracts/workspace-files.md`)

**Testing**: `scripts/checks/test_*.py` through the repository's heavy-job lock (`heavy_run.py`), one or two modules per command; eval suites of spec 001 Appendix I through `claude plugin eval` and the Agent SDK harness (suite 8); suite runs that cost money need Fio's yes

**Target Platform**: Claude Cowork (primary), Claude Code, Codex, Antigravity; claude.ai chat and Cowork on the web or a phone with no shell

**Project Type**: skills-only agent plugin

**Performance Goals**: the budgets of SC-001 to SC-006 and FR-021; −40 % input tokens per simulated session (SC-009)

**Constraints**: no lost rule (SC-007); quality unchanged per cut (SC-008, SC-008a); the path without a shell writes identical files (SC-005); no `src/templates/exports/`, `core/export-guidelines.md`, `core/package.md` §6–§9b or §11 edits (spec 009); `SKILL.md` refers only to files in its own folder; bodies under 3,000 words

**Scale/Scope**: 6 `SKILL.md` (9,899 words), 16 `core/` modules and 4 lenses (≈ 66,000 words in scope), the framework index and 41 cards, 8 docs pages

## Constitution Check

*GATE: before Phase 0 research; re-checked after Phase 1 design.*

| Principle | How this plan meets it | Result |
|---|---|---|
| I. Guided Interview, Not Theory | Framework-led questions, outcome and measure from round 1, the challenge every round, readiness and open questions are classed judgement and kept (Settled Decision 4, FR-015, FR-015a); SC-008a checks them per cut | pass |
| II. Non-Technical User First | No user-facing change (FR-018); a failing command falls back silently to the rule (US2 scenario 4) | pass |
| III. Spec Kit Compatibility by Contract | Workspace files and the snapshot unchanged; suite 5 runs before merge | pass |
| IV. Evidence Over Agreement | anti-sycophancy keeps its rules; only its duplicated restatements and the §5 checklist that repeats §1 go; suite 3 runs on every cut that touches it | pass |
| V. Self-Contained Runtime | The reference command is optional and ships inside the built skill (FR-014); every step keeps its rule for sessions without a shell (FR-013, SC-005). Relies on constitution 1.8.1's PATCH note under Principle V, which lands with spec 009 | pass, after 009 merges |
| VI. Eval-Proven Behavior | Each cut starts red: the budget check (FR-017) fails on the skill's current words before the cut, and new command behaviour starts from a failing check against fixtures; the eval suites covering each cut stay green | pass |
| VII. Clean Source-Available Repository | No new third-party content; fixtures stay fictional | pass |
| VIII. Docs Ship With Behavior | The docs keep their content; the question index is generated from them; `help`'s situation map and `docs/commands.md` unchanged | pass |

No violations; Complexity Tracking is empty.

## Project Structure

### Documentation (this feature)

```text
specs/010-token-budget/
├── spec.md              # approved 2026-12-11
├── baseline.md          # what each skill loads today
├── findings.md          # F1–F9 and the skill review S1–S21
├── plan.md              # this file
├── research.md          # Phase 0 decisions R-01 to R-08
├── data-model.md        # load path, budget, branch reference, card row, rule trace, command result
├── contracts/
│   ├── load-paths.md        # budgets per skill and how the build check counts them
│   ├── branch-references.md # where branch references live and how a pointer is worded
│   ├── card-index.md        # the generated selection table
│   └── workspace-command.md # vibebiz_ws.py: subcommands, output, fallback
├── quickstart.md        # how to verify the feature end to end
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source code (repository root)

```text
src/skills/*/SKILL.md            # S1–S21 (package: after 009 merges)
src/skills/help/situation-map.md # unchanged
core/*.md                        # main files keep what every path needs
core/<module>/<branch>.md        # new: branch references (router/, ask-protocol/, workspace/, working-page/, anti-sycophancy/, outcomes/, writing-rules/)
core/lenses/*.md                 # technique prose replaced by card pointers (F5)
core/examples/*.md               # new: on-demand worked examples (F7, S9)
packs/framework-index.md         # "Selection" table generated from card frontmatter
docs/questions.md                # new: generated question index over docs/*.md
templates/workspace/vibebiz_ws.py  # new: optional reference command
templates/workspace/prerequisites.json # new: generated frontier prerequisites
scripts/build_indexes.py         # new: generates the card Selection table, docs/questions.md, prerequisites.json (tracked outputs)
scripts/checks/load_paths.json   # new: declared load path per skill and branch
scripts/checks/test_budgets.py   # new: FR-017 budget check
scripts/checks/test_workspace_command.py  # new: command against fixtures
scripts/checks/test_rule_trace.py         # new: every removed line traced
specs/010-token-budget/rule-trace.md      # new: FR-016 trace, filled per cut
```

**Structure Decision**: branch references live in a folder named after their module (`core/router/readiness.md`), as `core/lenses/` already does, so the build copies them without change and each pointer names one file. The reference command sits in `templates/workspace/`, which the build already copies into every skill's `references/templates/workspace/`, so it exists inside each built skill (FR-014).

## Phase 0 and Phase 1 outputs

- [research.md](research.md): R-01 to R-08.
- [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md).

## Sequencing

1. **Guard first**: the load-path manifest, the budget check and the rule trace, all red against today's tree.
2. **Now, in parallel by file** (no two tasks edit one file): the skills other than `package`, the `core/` modules other than `package.md`, the card index, the docs index, the reference command.
3. **After spec 009 merges**: `src/skills/package/SKILL.md` (S19, S20), the working page's loads (FR-010), the with-guides figure of SC-002, with no change to `scripts/build_plugin.py`: the index generator is a separate script whose outputs are tracked source files the build already copies.
4. **Close**: all suites, SC-009's paid run with Fio's yes, release review.

## Complexity Tracking

None.
