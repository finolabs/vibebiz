# Research: Template redesign

**Feature**: `009-template-redesign` | **Plan**: [plan.md](plan.md) | **Spec**: [spec.md](spec.md)

Measured on 2026-12-11 in the worktree on branch `009-template-redesign` (base `origin/main` 9b6c009).

## Baselines

| Measure | Value | Source |
| --- | --- | --- |
| Export-path guidance words (SC-009 scope, spec 010 Q1) | 10,471 | `core/export-guidelines.md` 5,068; `core/package.md` §6–§9b 4,665 and §11 738 |
| Words packaging always loads (all) | 29,456 | `src/skills/package/SKILL.md` 1,195; `core/package.md` 10,972; `core/export-guidelines.md` 5,068; `core/plan.md` 3,922; `core/writing-rules.md` 2,520; `core/analyze.md` 2,284; `core/checklist.md` 1,887; `core/anti-sycophancy.md` 1,608 |
| Words in package §7 (write files, reference command) | 1,242 | `core/package.md` lines 175–256; the agent retypes a Python heredoc of about 60 lines each time it assembles |
| Built board deck | 531,794 bytes | `templates/exports/board-deck.html` |
| Built tech view | 472,287 bytes | `templates/exports/tech-prd.html` |
| Source parts | 49 folders | 43 blocks, 3 `lib-`, `core`, 3 views |

SC-006 (view size), SC-009 (guidance words) and SC-010 (packaging tokens) are judged against these numbers. The token baseline for SC-010 is taken in stage 2 by packaging the fictional example once in a fresh Claude Code session and reading the session's token count before any guidance change.

## R1. Where judgement ends and code begins (FR-031, FR-032)

- **Decision**: The model writes only `frameworks[]`, `title`, `message` and block content (text and figure references). Code fills `type/form`, `composition` and the variant from the framework map when the model left them out, assembles the views, measures fit and runs the package check, then prints one summary line per problem.
- **Rationale**: Framework choice, story order, titles, messages and challenge are the strategic logic Fio named as vibebiz's value; picking the part for a recorded framework is a table lookup. Today the agent does the lookup by reading a 41-row table and copying values, and retypes the assembly code.
- **Alternatives**: Let code also choose frameworks (rejected: that is the interview's judgement, spec 004). Keep the model filling every field (rejected: tokens on a lookup).

## R2. How the reference command ships (Principle V)

- **Decision (Fio, 2026-12-11, "Ship pack.py")**: Ship the reference command as one file, `templates/exports/pack.py` (Python 3.10 standard library), copied into `package`'s `references/` by the build, and have `core/package.md` §7 tell the agent to run it with `python3`. Sessions without a shell keep the file-tool path. The heredoc leaves `package.md`.
- **Rationale**: A file costs a one-line command; the heredoc costs about 60 lines of model output on every packaging. Principle V forbids *requiring* scripts or a shell; an optional file with a no-shell path keeps to its letter, but "Runtime behavior MUST be instructions and file operations" reads as a stronger line than today's inline snippet, so this is Fio's call and may want a constitution PATCH clarifying that an optional shipped script with a no-shell path is allowed.
- **Alternatives**: Keep the inline heredoc (no constitution question, keeps the cost). Move only mapping and fit into the heredoc (longer heredoc, more tokens).

## R3. Part guides (FR-029, FR-030)

- **Decision**: Each block part gets `guide.md` beside `part.json`: data shape, variants, when to use, fallback, one example object. The build copies it to `templates/exports/parts/<id>/guide.md`. `export-guidelines.md` keeps the shared rules (one source, answer first, slide map, look, word-fit, before handing over) and the framework map as a compact table; the 41-row prose moves to `parts/framework-map.json` read by code (R1) and to a short table for the no-shell path.
- **Rationale**: Material that only some decks need moves behind a pointer (writing-for-agents: disclose by branch). One guide per part is the single source for its shape, so the contract `exports.md` points to it instead of restating it.
- **Alternatives**: One guide per family (`chart`, `matrix`): fewer files but loads variants the deck does not use.

## R4. Coverage check (FR-027a, SC-011)

- **Decision**: A new check in `scripts/checks/` fails the build when any registered block key, layout name, cover/closing page, optional field or new working-page or tech element has no case in the guidance: for a block key, a `guide.md` and at least one framework-map row or a named general use; for a layout, a map row or a rule naming it; for a field, a line in package §6 naming the answer it comes from.
- **Rationale**: Turns "everything approved is reachable" into a red/green test.

## R5. Fonts (FR-021, FR-022)

- **Decision**: Subset at build time with `pyftsubset` (available on the maintainer's machine; never shipped) to Latin + Vietnamese, WOFF2, embedded as `data:` URLs in `shared.css`; CSP `font-src data:`. Font sources are the official OFL releases on GitHub (Be Vietnam Pro, IBM Plex Sans); Fio approved the download on 2026-12-11 ("Cho tải"); the files go under `assets/fonts/` with their licence.
- **Reserved Font Name**: IBM Plex Sans is licensed with the Reserved Font Name "Plex"; a subset is a Modified Version under the OFL, so the subset's font name table and the CSS `font-family` use another name (`VB Sans`), and the notice credits IBM Plex Sans as its origin. Be Vietnam Pro declares no Reserved Font Name.
- **Rationale**: Zero network requests (SC-005). Subset size is measured against SC-006 before and after.

## R6. Stage order and release

- **Decision**: Four stages as the spec's Assumptions say. Stage 2 carries everything a user's agent needs for new decks (US2, US8, US9), so a PATCH release after stage 2 gives users the new decks.
- **Rationale**: Fio's goal is users' agents packaging the new decks; stages 3–4 do not block that.

## R7. Mocks as reference

- **Decision**: Each task names its mock: `.finolabs/mocks/v2-part2a/`, `.finolabs/mocks/v2-part2b/`, `.finolabs/mocks/v4-part1/` (git-ignored, maintainer-local). UI review compares the shipped render with the mock render side by side.

## R8. Demo data for checks

- **Decision**: The fictional example plus the three gallery sets `scripts/readme_gallery_data/w1|w2|w3.json`; the six real demo cases exist only as images and are used by eye, not as fixtures.
