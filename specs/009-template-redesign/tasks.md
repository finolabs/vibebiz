---
description: "Tasks for spec 009 template redesign"
---

# Tasks: Template redesign

**Input**: `specs/009-template-redesign/` (spec, plan, research, data-model, contracts, quickstart)
**Delivery**: one branch `009-template-redesign`, four internal stages, **one pull request at the end** with one review round and one test pass (Fio, 2026-12-11). Commit atomically after each task group; run `python3 scripts/build_templates.py --check` and `python3 scripts/build_plugin.py` before each commit. Run test modules through the heavy-job lock only, at most two per command; the full quickstart runs once, at the end (Phase 11).

**Mock references** (git-ignored, maintainer-local, under `.finolabs/mocks/`): `v2-part2b/index.html#<id>` for core, views and six layouts; `v3-samples/index.html` for `annotated`, `title-rail`, `statement`; `v2-part2a/index.html#<id>` for 2a parts; `v4-part1/parts/<id>.html` (built page `v4-part1/index.html`) for part 1 parts. Where a mock and the spec differ, raise it with Fio; do not settle it.

**Tests**: included where the spec sets a measurable criterion (SC-002, SC-004, SC-008 to SC-012).

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup

- [ ] T001 Record the baselines before any change in `specs/009-template-redesign/research.md` "Baselines": built view sizes, always-loaded guidance words (29,456), and packaging tokens from one packaging of `examples/` in a fresh Claude Code session with the current built plugin (SC-006, SC-009, SC-010)
- [x] T002 [P] Download the OFL releases of Be Vietnam Pro (600, 700) and IBM Plex Sans (400, 600) from their official GitHub repositories into `assets/fonts/` with each `OFL.txt`; record source URL, release tag and SHA-256 in `assets/fonts/SOURCES.md` (R5, approved 2026-12-11)
- [x] T003 [P] Amend `.specify/memory/constitution.md` Principle V with a PATCH note: an optional script shipped in the plugin is allowed when every step it does also has a no-shell path; bump the version line and Sync Impact Report (R2, approved 2026-12-11)
- [x] T004 [P] Fix `.finolabs/moodboard/style/style.md` lines 51 and 71 to the D5 gap form: dashed ring, `--gap-ink`, no pill, no border (local file, not committed)

---

## Phase 2: Foundational (blocks all stories)

- [x] T005 Add the frame tokens to `src/templates/exports/shared.css`: title top 80, 40/48 700 `--acc-ink`; message top 224, 24/32 600; content 304–648; footer top 672, 12/16; section label top 48, 12/16 600; 8 px grid and 64 px majors; `--target-ink`, band tokens `--mark-2`/`--mark`/`--rule`, `--gap-ink`, hatch pattern (mock `v2-part2b/index.html#shared-css`, `#core`)
- [x] T006 Add a grid and footer check `scripts/checks/grid_check.js` run by `scripts/checks/render_harness.js`: every non-exempt left-aligned text top on the 8 px grid and x on a 64 px major; every footer on one line; reports overflow instead of wrapping (SC-002, edge case "footer does not fit")
- [x] T007 Add the coverage check `scripts/checks/coverage.py` and `scripts/checks/test_coverage.py`: fail when a registered block key, layout, cover/closing page, optional field or new tech/working element has no case in the guidance (research R4, FR-027a, SC-011); wire it into `scripts/build_templates.py --check`

**Checkpoint**: tokens and both checks exist; the coverage check is expected red until Phase 4.

---

## Phase 3: User Story 1 — One frame for every board slide (P1) [stage 1]

**Goal**: every board slide uses the core v4 frame. **Independent test**: render the example and `scripts/readme_gallery_data/w1|w2|w3.json`; T006 passes.

- [x] T008 [US1] Rebuild the slide frame in `src/templates/exports/parts/view-board/` (part.js, board.css): title, message in the body (D3), content box, footer with that slide's sources left and `n / total` right (D4), optional `slide.section` label; mock `v2-part2b/index.html#view-board`, `#core`
- [x] T009 [US1] Implement the shared gap form (dashed ring, `--gap-ink`, no pill, no border, D5) in `src/templates/exports/parts/gap/` and replace every other gap style in `src/templates/exports/parts/*/board.css` and `tech.css`; mock `v2-part2a/index.html#gap`
- [x] T010 [US1] Implement the estimate mark (hatched underline or swatch, footer key) in `src/templates/exports/parts/core/` and its users; mock `v4-part1/parts/chart-bar.html` key
- [x] T011 [US1] Remove anti-slop decoration across `src/templates/exports/parts/*/`: icon chips, decorative numerals, numbering on non-sequences, middle-dot meta strings; body weight 400 (FR-004); run `hallmark` `sloplint` on the built pages (local files only, no `--render`, no `--url`)
- [x] T012 [US1] Remove the fixed slide word limit from `core/export-guidelines.md` §6 and the package check `scripts/checks/package_check.py`; fit is measured by T006 (FR-014)

---

## Phase 4: User Story 2 — Nine layouts, cover, closing, all approved parts (P1) [stage 2]

**Goal**: slides in the nine layouts, every approved part matching its mock. **Independent test**: render the gallery sets; compare each part with its mock side by side.

- [ ] T013 [US2] Implement the nine `slide.composition` layouts in `src/templates/exports/parts/view-board/`: `hero-side` 8/4, `bento` 8/4 cells, `hero-full` and `top-kpi-strip` full width with message band, `focus-banner` one large figure, `split-50` 6/6 (mock `v2-part2b/index.html#<layout>`), `annotated`, `title-rail`, `statement` (mock `v3-samples/index.html`); unknown value → default layout and a package-check finding
- [ ] T014 [US2] Add the cover (always, from data present) and the closing page (only with `board.closing`: decision, actions with what, owner, when) in `src/templates/exports/parts/view-board/` and `board-deck.tpl.html`; page numbers count board slides (D1); mock `v2-part2b/index.html#board-deck`
- [ ] T015 [US2] Dedupe the key-figure strip by metric identity (figure id), never by equal value, in `src/templates/exports/parts/figures/` (FR-012)
- [ ] T016 [P] [US2] 2a canvas parts `canvas-buckets`, `canvas-fit`, `canvas-scorecard` in `src/templates/exports/parts/canvas-*/`; mock `v2-part2a/index.html#canvas-*`
- [ ] T017 [P] [US2] 2a structure parts `hub`, `tree`, `pillars`, `journey`, `timeline` in `src/templates/exports/parts/<id>/`; mock `v2-part2a/index.html#<id>`
- [ ] T018 [P] [US2] 2a text parts `callout`, `compare`, `controls`, `deadline`, `list`, `options`, `questions`, `stories`, `text`, `defs` in `src/templates/exports/parts/<id>/`; mock `v2-part2a/index.html#<id>`
- [ ] T019 [P] [US2] 2a figure parts `figures`, `ratio`, `table` in `src/templates/exports/parts/<id>/` (table grammar shared with US3); mock `v2-part2a/index.html#<id>`
- [ ] T020 [P] [US2] Part 1 charts `chart-bar`, `chart-hbar`, `chart-line`, `chart-stacked`, `chart-waterfall`, `chart-bullet`, `chart-range`, `chart-slope` in `src/templates/exports/parts/chart-*/`; run the `dataviz` palette validator on the whole palette first; mock `v4-part1/parts/<id>.html`
- [ ] T021 [P] [US2] Part 1 matrices, radar, meter `matrix-scatter`, `matrix-heatmap`, `matrix-quadrant`, `radar`, `meter` in `src/templates/exports/parts/<id>/`; mock `v4-part1/parts/<id>.html` (meter without lights; quadrant 45% unlabelled; heatmap gap needs a field id — raise the field name with Fio if the data has none)
- [ ] T022 [P] [US2] Part 1 flows and causes `flow-chevron`, `flow-funnel`, `flow-sipoc`, `flow-stage-gate`, `flow-value-chain`, `cause-fishbone`, `cause-forces`, `cause-whys` in `src/templates/exports/parts/<id>/`; mock `v4-part1/parts/<id>.html` (funnel rate labelled "so với bước trước")
- [ ] T023 [US2] Update `src/templates/exports/sample-data.json` and `scripts/readme_gallery_data/w1|w2|w3.json` to exercise every layout, the cover, the closing page and every part with realistic example data

---

## Phase 5: User Story 8 — Users' agents package the new decks (P1) [stage 2]

**Goal**: the shipped guidance makes every approved element reachable. **Independent test**: T007 green; package the example and two gallery sets with the built plugin.

- [ ] T024 [US8] Create `src/templates/exports/parts/framework-map.json`: one entry per card id in `packs/frameworks/` (41), each `{"block": "<registered key>", "composition": "<one of nine>", "slides": [...], "tech": "<section id>"}`, from the table in `core/export-guidelines.md` §"Complete 41-framework → visual mapping", updated to the approved parts and nine layouts (FR-027)
- [ ] T025 [US8] Copy the map into the build in `scripts/build_templates.py` (`templates/exports/parts/framework-map.json`) and validate it against registered keys and card ids in `scripts/checks/test_framework_map.py`
- [ ] T026 [US8] Write in `core/package.md` §6 when to write each optional field and from which recorded answer: `slide.section` "string, ≤ 24 characters"; `board.closing` `{decision, actions:[{what, owner, when}]}` only when the record holds the board's decision; `numbers[].name` "string, ≤ 40 characters"; `numbers[].publication`, `numbers[].locator` (locator without publication is reported); leave out what the interview lacks, never invent (FR-028)
- [ ] T027 [US8] Add the five fields to the package check `scripts/checks/package_check.py` with the data-model validation rules, and cases in `scripts/checks/test_package_check.py`
- [ ] T028 [US8] Check where `src/skills/continue/SKILL.md` and `core/outcomes.md` record the board's decision; make sure the decision and its actions (what, owner, when) are recorded so `core/package.md` §6 can write `board.closing`; edit only if a piece is missing

---

## Phase 6: User Story 9 — Tokens only on judgement (P1) [stage 2]

**Goal**: mechanical packaging costs no model tokens with a shell; without one, only used guides load. **Independent test**: quickstart rows for SC-009, SC-010, SC-012.

- [ ] T029 [US9] Write `src/templates/exports/pack.py` (Python 3.10 stdlib): reads the idea folder, fills block type/form and `composition` from `framework-map.json` where the model left them out, assembles the views as `core/package.md` §7 does today (same safety checks on links), measures fit, runs the package check, prints the pack summary (`<code>: <slide|section> <detail>`, then `ok <view> <bytes>`); never fills content
- [ ] T030 [US9] Ship `pack.py` through `scripts/build_templates.py` and `scripts/build_plugin.py` into `package`'s `references/templates/exports/`; tests in `scripts/checks/test_build.py`
- [ ] T031 [P] [US9] Write `src/templates/exports/parts/<id>/guide.md` for every block part (Shape, Variants, Use when, Fallback, Example), moving that detail out of `core/export-guidelines.md` and `specs/001-idea-to-prd/contracts/exports.md` so each shape has one source (FR-029)
- [ ] T032 [US9] Cut `core/export-guidelines.md` to shared rules plus a short framework map table and pointers to part guides; replace the §7 heredoc in `core/package.md` with the one-line `pack.py` run and keep the file-tool path for sessions without a shell, which reads only the guides of used parts (FR-030, FR-031)
- [ ] T033 [US9] Check FR-032 by hand: trace every rule removed from `core/export-guidelines.md` and `core/package.md` to its new place in a table in `specs/009-template-redesign/research.md` "Rule trace"; no judgement step (framework choice and order, answer-first order, titles, messages, challenge, open questions with owners) moved to code
- [ ] T034 [US9] Edit `src/skills/package/SKILL.md` and the changed `core/` modules with the `writing-for-agents` skill; keep `SKILL.md` under 3,000 words

---

## Phase 7: User Story 7 — Optional data, shape (P3) [stage 2]

- [ ] T035 [US7] Render footers grouped by `numbers[].publication` with locators after it, and tech tables showing `numbers[].name` in place of the bare code, in `src/templates/exports/parts/core/` and `view-tech/`
- [ ] T036 [US7] Render a workspace written before this feature (fixture in `scripts/checks/fixtures/`) with zero errors and zero empty slots; test in `scripts/checks/test_templates.py` (SC-004)

---

## Phase 8: User Story 3 — Tech doc A4 (P2) [stage 3]

- [ ] T037 [US3] Vietnamese section labels only in `src/templates/exports/parts/view-tech/` (D9); mock `v2-part2b/index.html#view-tech`, `#tech-prd`
- [ ] T038 [US3] Table grammar in `src/templates/exports/parts/table/` and `view-tech/tech.css`: group rows naming metric and unit once, period, value, code; one source line; horizontal scroll on screen; repeated headers in print; mock `v2-part2b/index.html#tech-css`
- [ ] T039 [US3] Last page in `view-tech/`: open questions (code, question, who answers, blocks or not), considered decisions, where the Spec Kit-compatible file is (FR-017)

---

## Phase 9: User Story 4 — Working page (P2) [stage 3]

- [ ] T040 [US4] In `src/templates/exports/parts/view-working/` and `working-page.tpl.html`: section list from six sections counting open points and figures; next-step link in the metadata line plus the block at the end (D6); "Chưa rõ trạng thái" for an unknown status; one sentence when there is no topic; mock `v2-part2b/index.html#view-working`, `#working-page`
- [ ] T041 [US4] Update `core/working-page.md` where it describes the changed page; cases in `scripts/checks/test_templates.py`

---

## Phase 10: User Story 5 — Embedded fonts (P2) [stage 3]

- [ ] T042 [US5] Add a maintainer-only subset step to `scripts/build_templates.py` (skipped with a clear message when `pyftsubset` is absent; the built CSS is tracked): Latin + Vietnamese subsets of Be Vietnam Pro 600/700 and IBM Plex Sans 400/600 as WOFF2 `data:` URLs in the built `shared.css`; rename the Plex subset family to `VB Sans` in its name table and CSS (Reserved Font Name "Plex", research R5); quote face stays a system font
- [ ] T043 [US5] Set CSP `font-src data:` in the three templates; no network font request (SC-005); check view sizes against the T001 baseline and record the budget in `plan.md` (SC-006)
- [ ] T044 [US5] Credit both fonts with the OFL in `THIRD_PARTY_LICENSES.md` (FR-022)

---

## Phase 11: User Story 6 + Polish — README, docs, contract, one PR [stage 4]

- [ ] T045 [US6] Regenerate the gallery with `scripts/readme_gallery.py` and `scripts/readme_gallery_shoot.sh` (shared Chromium at 127.0.0.1:9223): one image per approved part and layout, from the shipped templates and example data, into `README.md` and `README.vi.md` with the same images (FR-025, SC-007)
- [ ] T046 [P] [US7] Describe the five fields in `specs/001-idea-to-prd/contracts/exports.md` and `specs/001-idea-to-prd/data-model.md`; PATCH release note in `CHANGELOG.md` "Unreleased" (FR-024)
- [ ] T047 [P] Update `docs/`, `examples/` and `help`'s situation map where they show or describe the changed views (FR-026, Release review)
- [ ] T048 Run the whole quickstart once: build `--check`, the touched test modules in pairs through the heavy-job lock, renders of the example and gallery sets compared with mocks, coverage, grid, contrast, offline fonts, packaging with and without a shell (SC-008 to SC-010), packaging evals for SC-012
- [ ] T049 Open **one** pull request from `009-template-redesign` with the `fnl-router` marker line; route code, security and UI reviews once (`review_route.py --kind code,security,ui`); fix findings on the same branch; merge only on Fio's yes, then propose the PATCH release

---

## Dependencies

- Phase 1 → Phase 2 → US1 (stage 1) → US2, US8, US9, US7 (stage 2) → US3, US4, US5 (stage 3) → US6 and Polish (stage 4).
- Inside stage 2: T013–T015 before T016–T023; T024–T025 before T029; T031 before T032; T007 turns green after T024, T026 and T031.
- US3, US4 and US5 are independent of each other.

## Parallel opportunities

- T002, T003, T004 together.
- T016–T022 (part groups, different folders) together once T013 lands.
- T031 per part folder; T037–T044 across stage 3; T046–T047.

## Implementation strategy

Build the stages in order on the one branch, committing per task group, with no per-stage pull request or full test pass. The user-facing goal (users' agents packaging the new decks) is complete after stage 2. Stages 3 and 4 finish the tech view, working page, fonts and docs before the single pull request.
