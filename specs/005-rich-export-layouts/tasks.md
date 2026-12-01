---

description: "Actionable, dependency-ordered task list for 005-rich-export-layouts (Waves 1–3)"
---

# Tasks: Rich visual layouts and infographic blocks for board decks and tech documents

**Input**: Design documents from `specs/005-rich-export-layouts/`
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `data-model.md`, `contracts/export-blocks.md`, `quickstart.md`

**Tests**: Included per Constitution Principle V (red fixtures/tests written before implementation in each story/wave, structural checks in code, plus browser visual smoke checks).

**Organization**: Tasks are grouped by phase and user story (`US1`–`US5`) so Wave 1 (`US1` + `US2` + `US3`) forms an independently testable MVP, followed incrementally by Wave 2 (`US4`) and Wave 3 (`US5`).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (`[US1]`, `[US2]`, `[US3]`, `[US4]`, `[US5]`)
- Every task includes exact repository-relative file paths.

---

## Phase 1: Setup (Shared Template Build Infrastructure)

**Purpose**: Establish the dev-only modular template source tree and deterministic single-file HTML assembler (`research.md` R1) with zero behavior change to baseline templates.

- [x] T001 Create modular template directory structure `src/templates/exports/` with placeholder files (`shared.css`, `shared-core.js`, `blocks-existing.js`, `blocks-wave1.js`, `blocks-wave2.js`, `blocks-wave3.js`, `board-deck.css`, `board-deck.js`, `board-deck.tpl.html`, `tech-prd.css`, `tech-prd.js`, `tech-prd.tpl.html`, `sample-data.json`)
- [x] T002 [P] Extract shared CSS tokens, status colors (`--gap-ink`, `--est-ink`, `--risk-ink`, `--bad-ink`), and print rules from `templates/exports/board-deck.html` into `src/templates/exports/shared.css`
- [x] T003 [P] Extract shared JS sanitizer (`sanitizeSvg`, `safeHref`), figure resolver, and existing 19 block renderers from `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` into `src/templates/exports/shared-core.js` and `src/templates/exports/blocks-existing.js`
- [x] T004 [P] Extract board-specific CSS, JS, HTML shell, and baseline `vibebiz-data` payload into `src/templates/exports/board-deck.css`, `src/templates/exports/board-deck.js`, `src/templates/exports/board-deck.tpl.html`, and `src/templates/exports/sample-data.json`
- [x] T005 [P] Extract tech-document CSS, JS, and HTML shell into `src/templates/exports/tech-prd.css`, `src/templates/exports/tech-prd.js`, and `src/templates/exports/tech-prd.tpl.html`
- [x] T006 Implement Python 3.10+ stdlib template compiler in `scripts/build_templates.py` to assemble `src/templates/exports/` into `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` preserving strict CSP (`default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'`) and `\u003c` JSON escaping

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Lock in template build verification, strict XSS/CSP guards, shared SVG text-wrapping helpers, and extensible `package_check.py` hooks before any wave begins.

**⚠️ CRITICAL**: No user story work (`US1`–`US5`) can begin until this phase passes its checkpoint.

- [x] T007 Implement build-drift, strict CSP, zero `innerHTML`/`outerHTML`, and `\u003c`-escaping test suite in `scripts/checks/test_templates.py`
- [x] T008 [P] Add shared pure-DOM SVG `createElementNS` helpers and 2-line Vietnamese label-wrapping utility (max 2 lines per axis/node label with ellipsis fallback) plus `overflow-wrap: anywhere` rules in `src/templates/exports/shared-core.js` and `src/templates/exports/shared.css`
- [x] T009 [P] Extend `scripts/checks/package_check.py` to include `"band_refs"` in `_REF_LIST_KEYS` (alongside `"refs"` and `"figure_ids"`), validate `slide.composition` against `{"hero-side", "hero-full", "split-50", "top-kpi-strip", "bento", "focus-banner"}` emitting `bad-composition`, and refactor `_block_problems()` for modular per-wave block validators
- [x] T010 Run `python3 scripts/build_templates.py`, `python3 -m unittest discover -s scripts/checks -p 'test_templates.py' -v`, and `python3 -m unittest discover -s scripts/checks -p 'test_package_check.py' -v` to confirm zero regressions on baseline templates and fixtures

**Checkpoint**: Foundation ready — baseline templates assemble deterministically from `src/templates/exports/` and all template/package checks pass.

---

## Phase 3: User Story 1 - Wave 1: Matrices, Financial/Ranking Charts & Core Flows (Priority: P1) 🎯 MVP

**Goal**: Deliver native Wave 1 blocks (`matrix`: `quadrant`, `scatter`, `heatmap`; `chart`: `waterfall`, `hbar`, `stacked`, `range`; `flow`: `chevron`, `stage-gate`, `funnel`) so ~70% of currently unrepresented framework visuals render natively in the board deck without `diagram-design`.

**Independent Test**: Run `package_check.py` and render a Wave 1 fixture in `templates/exports/board-deck.html` containing a 2×2 quadrant/scatter/heatmap, waterfall/hbar/stacked/range charts, and chevron/stage-gate/funnel flows without `diagram-design`; confirm accurate values, estimate badges, and zero console/CSP errors.

### Tests for User Story 1 (Red First) ⚠️

- [x] T011 [P] [US1] Create Wave 1 valid and negative fixtures (`valid_wave1_blocks.json`, `invalid_wave1_matrix.json`, `invalid_wave1_chart_flow.json`, `invalid_wave1_nested_estimate.json`) in `scripts/checks/fixtures/package/`
- [x] T012 [P] [US1] Add unit tests in `scripts/checks/test_package_check.py` asserting Wave 1 `bad-block` rules and nested `*_ref` (`x_ref`, `y_ref`, `size_ref`, `low_ref`, `base_ref`, `high_ref`, `rate_ref`, `threshold_ref`) figure & `missing-estimate-label` detection

### Implementation for User Story 1

- [x] T013 [US1] Implement Wave 1 structural validation in `scripts/checks/package_check.py`: `matrix` (`form` in `{"quadrant", "scatter", "heatmap"}`; `quadrant` requires `quadrants` length 4 with non-blank `label`; `scatter` requires `x_axis.label`, `y_axis.label`, non-empty `items` with `label`, `x_ref`, `y_ref`; `heatmap` requires non-empty `columns`, non-empty `rows` with `label` and `len(row.cells) == len(columns)`), `chart` Wave 1 (`waterfall` ≥ 2 items with `label` & `ref` plus non-empty `source` & `period`; `hbar` non-empty `items` with `ref`; `stacked` non-empty `series` & `categories` with `len(refs) == len(series)`; `range` non-empty `items` with `label`, `low_ref`, `high_ref`), `flow` Wave 1 (`chevron` ≥ 2 labelled `stages`; `stage-gate` ≥ 2 `stages` with ≥ 1 `gate` containing non-blank `condition`; `funnel` ≥ 2 `stages` with `label` & `ref`)
- [x] T014 [P] [US1] Implement `matrix` (`quadrant` CSS 2×2 grid, `scatter` pure-SVG coordinate/bubble plot with divider lines, `heatmap` color-coded R/A/C/I & risk cell grid) in `src/templates/exports/blocks-wave1.js` and `src/templates/exports/shared.css`
- [x] T015 [P] [US1] Implement `chart` Wave 1 kinds (`waterfall` positive/negative bridge, `hbar` sorted horizontal Pareto bars, `stacked` absolute/percent bars, `range` Low–Base–High interval span) via `createElementNS` SVG in `src/templates/exports/blocks-wave1.js`
- [x] T016 [P] [US1] Implement `flow` Wave 1 forms (`chevron` progression phases, `stage-gate` Go/Kill gate dividers with conditions, `funnel` tapering capacity/drop-off SVG with `bottleneck: true` emphasis) in `src/templates/exports/blocks-wave1.js` and `src/templates/exports/shared.css`
- [x] T017 [US1] Register `matrix`, `waterfall`, `hbar`, `stacked`, `range`, and `flow` in `slide.layout` hero selection and renderer dispatch in `src/templates/exports/board-deck.js`
- [x] T018 [US1] Implement Wave 1 document-mode renderers (tables, ordered stage/gate lists, summary tables with sources/periods) in `src/templates/exports/tech-prd.js`
- [x] T019 [US1] Rebuild `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` via `python3 scripts/build_templates.py` and run `test_templates.py` + `test_package_check.py`

**Checkpoint**: User Story 1 (Wave 1) is complete and independently testable across both templates and `package_check.py`.

---

## Phase 4: User Story 2 - Dual-View Parity, Fallback Resilience & Google Workspace Mapping (Priority: P1)

**Goal**: Guarantee 100% numeric/estimate/gap parity between board view, tech document, and Google Slides/Docs, plus zero-regression compatibility with legacy packages and graceful fallback on unknown variants.

**Independent Test**: Run `package_check.py` on `examples/000-giu-chan-khach-cu` and negative/unknown-variant fixtures; open both views to confirm unknown `composition`/`form`/`kind` degrade cleanly, missing slots show `"chưa làm rõ"`, and `core/package.md` defines structured Google Slides/Docs mappings for every primitive.

### Tests for User Story 2 (Red First) ⚠️

- [x] T020 [P] [US2] Add regression & fallback fixtures (`valid_legacy_compat.json`, `valid_unknown_fallbacks.json`, `invalid_bad_composition.json`) in `scripts/checks/fixtures/package/` and assertions in `scripts/checks/test_package_check.py`
- [x] T021 [P] [US2] Add template parity and graceful fallback assertions (unknown `slide.composition` → `hero-side`, unknown `form`/`kind` → plain readable block, no uncaught errors) in `scripts/checks/test_templates.py`

### Implementation for User Story 2

- [x] T022 [US2] Implement universal graceful fallback dispatcher (unknown `slide.composition` defaults to `hero-side`; unknown `form`/`kind` falls back to structured table/list; `gap: true` renders `"chưa làm rõ"` amber badge) in `src/templates/exports/shared-core.js`, `src/templates/exports/board-deck.js`, and `src/templates/exports/tech-prd.js`
- [x] T023 [US2] Verify and harden recursive nested estimate/gap rendering across all Wave 1 blocks in `src/templates/exports/blocks-wave1.js` and `src/templates/exports/tech-prd.js` so `"chưa qua kỹ thuật thẩm định"` and `"chưa làm rõ"` match `numbers[]` and `gaps[]` identically
- [x] T024 [US2] Update `core/package.md` §9 (Google Slides and Google Docs) with deterministic native table/list/heading mappings for all 8 visual primitives (`matrix`, expanded `chart`, `radar`, `pillars`, `hub`, `flow`, `cause`, `canvas`, multi-level `tree`) keeping outputs private without public image URLs
- [x] T025 [US2] Rebuild templates via `python3 scripts/build_templates.py` and verify `examples/000-giu-chan-khach-cu` plus all `test_package_check.py` and `test_templates.py` tests pass

**Checkpoint**: Dual-view parity, legacy backward compatibility, fallback safety, and Google Workspace export contracts are verified.

---

## Phase 5: User Story 3 - Automatic 41-Framework Selection Without User Prompts (Priority: P1)

**Goal**: Ensure `vibebiz` automatically maps any applied framework card from `coverage.md` to the right visual primitive, form/kind, and default `slide.composition` without ever asking the non-technical user to pick a chart or layout.

**Independent Test**: Inspect `core/export-guidelines.md`, `core/package.md`, and template header docs to confirm all 41 framework IDs map deterministically to native blocks and compositions, `diagram-design` precedence (R8) is explicit, and zero user questions mention visual layouts.

### Implementation for User Story 3

- [x] T026 [US3] Update `core/export-guidelines.md` §2 and §5 with the complete 41-framework → visual block/variant & default `slide.composition` mapping table from `specs/005-rich-export-layouts/contracts/export-blocks.md`, plus `diagram-design` precedence rules (R8)
- [x] T027 [US3] Update `core/package.md` §6 and §11 to instruct automatic selection of visual blocks and `slide.composition` from `coverage.md` applied cards (never adding layout questions to §4) and check nested `*_ref` estimates during §11 step 5
- [x] T028 [P] [US3] Update top-of-file schema documentation comments in `src/templates/exports/board-deck.tpl.html` and `src/templates/exports/tech-prd.tpl.html` to document all Wave 1–3 block schemas, `slide.layout` values, and `slide.composition` options, then rebuild templates via `python3 scripts/build_templates.py`

**Checkpoint**: MVP (Foundational + Wave 1 + Parity + Auto-selection) is complete and end-to-end usable.

---

## Phase 6: User Story 4 - Wave 2: Multi-Dimensional Assessments, Causal/Force Diagrams & Slide Compositions (Priority: P2)

**Goal**: Deliver Wave 2 primitives (`radar`, `pillars`, `hub`; `cause`: `whys`, `fishbone`, `forces`) and all 6 slide macro-compositions (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`) with automatic composition inference.

**Independent Test**: Package/render a multi-framework strategy & root-cause fixture with `radar`, `pillars`, `hub`, `whys`/`fishbone`/`forces`, and varied `slide.composition` values; verify `package_check.py` passes, consecutive slides show distinct layouts in 16:9 and print, and `tech-prd.html` renders scannable equivalents.

### Tests for User Story 4 (Red First) ⚠️

- [x] T029 [P] [US4] Create Wave 2 valid and negative fixtures (`valid_wave2_blocks.json`, `invalid_wave2_radar_hub.json`, `invalid_wave2_cause.json`) in `scripts/checks/fixtures/package/`
- [x] T030 [P] [US4] Add unit tests in `scripts/checks/test_package_check.py` validating `radar` (`4 <= len(axes) <= 7`, `len(refs) == len(axes)`, non-empty `source`), `pillars` (`3 <= len(items) <= 6`), `hub` (`core.label` non-blank, `4 <= len(nodes) <= 8`), and `cause` (`whys` `2 <= len(steps) <= 5`, `fishbone` `3 <= len(branches) <= 6`, `forces` driving+restraining non-empty unless `gap`)

### Implementation for User Story 4

- [x] T031 [US4] Implement Wave 2 structural validation rules in `scripts/checks/package_check.py` for `radar`, `pillars`, `hub`, and `cause` (`whys`, `fishbone`, `forces`)
- [x] T032 [P] [US4] Implement `radar` (pure-SVG 4–7 axis polygon with multi-series overlay), `pillars` (3–6 symmetric CSS cards), and `hub` (pure-SVG central node + radial links with `hard`/`soft`/`primary`/`secondary` grouping) in `src/templates/exports/blocks-wave2.js` and `src/templates/exports/shared.css`
- [x] T033 [P] [US4] Implement `cause` forms (`whys` stepped causal chain highlighting `root: true`, `fishbone` pure-SVG horizontal Ishikawa ribs converging on `problem`, `forces` opposing push/pull vs anxiety/habit columns) in `src/templates/exports/blocks-wave2.js` and `src/templates/exports/shared.css`
- [x] T034 [US4] Implement all 6 `slide.composition` CSS Grid layouts (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`) and automatic `composition` inference when omitted (`hero-full` for `journey`/`gantt`/`sipoc`/`value-chain`/`fishbone`; `split-50` for `forces`/`fit`) plus `radar`/`pillars`/`hub`/`cause` hero routing in `src/templates/exports/board-deck.css` and `src/templates/exports/board-deck.js`
- [x] T035 [US4] Implement Wave 2 document-mode renderers (`radar` score table, `pillars` structured rows, `hub` grouped list, `whys`/`fishbone`/`forces` hierarchical lists/tables) in `src/templates/exports/tech-prd.js`
- [x] T036 [US4] Rebuild templates via `python3 scripts/build_templates.py` and run `test_templates.py` + `test_package_check.py`

**Checkpoint**: Wave 2 blocks and varied slide macro-compositions work independently across board and tech views.

---

## Phase 7: User Story 5 - Wave 3: Fit/Bucket/Scorecard Canvases, SIPOC/Value-Chain, Multi-Level Trees & Slope/Bullet Charts (Priority: P3)

**Goal**: Complete 100% visual coverage across all 41 frameworks by adding `canvas` (`fit`, `buckets`, `scorecard`), `flow` (`sipoc`, `value-chain`), recursive 1–3 level `tree` with operators (`×`, `+`, `=`) & `excluded` branches, and `chart` (`slope`, `bullet`).

**Independent Test**: Render a Wave 3 fixture covering Value Proposition `fit` (original vibebiz geometry with origin credit), MoSCoW/Kano `buckets`, OKR `scorecard`, 5-column `sipoc`, Porter `value-chain`, 3-level `tree`, and `slope`/`bullet` charts; verify `package_check.py` validates depth ≤ 3 and `band_refs` and rejects depth > 3.

### Tests for User Story 5 (Red First) ⚠️

- [x] T037 [P] [US5] Create Wave 3 valid and negative fixtures (`valid_wave3_blocks.json`, `invalid_wave3_tree_depth.json`, `invalid_wave3_canvas_flow.json`) in `scripts/checks/fixtures/package/`
- [x] T038 [P] [US5] Add unit tests in `scripts/checks/test_package_check.py` validating `canvas` (`fit`, `buckets` 3–4 columns, `scorecard` 2–6 objectives), `flow` (`sipoc` ≥ 1 row, `value-chain` ≥ 1 `support` & ≥ 2 `primary`), `tree` recursion depth ≤ 3 (depth > 3 triggers `bad-block`), and `chart` (`slope` ≥ 2 items with `from_ref`/`to_ref`, `bullet` with `actual_ref`/`target_ref`/`band_refs`)

### Implementation for User Story 5

- [x] T039 [US5] Implement Wave 3 structural validation rules in `scripts/checks/package_check.py` for `canvas`, `flow` (`sipoc`, `value-chain`), recursive 3-level `tree`, and `chart` (`slope`, `bullet`)
- [x] T040 [P] [US5] Implement `canvas` forms (`fit` original vibebiz two-sided alignment cards with match indicators, `buckets` 3–4 prioritized columns with counts, `scorecard` 2–6 Objective/KR progress cards) in `src/templates/exports/blocks-wave3.js` and `src/templates/exports/shared.css`
- [x] T041 [P] [US5] Implement `flow` Wave 3 forms (`sipoc` 5-column + optional `requirements` grid, `value-chain` Porter horizontal support band over primary activity chevrons and margin arrow) in `src/templates/exports/blocks-wave3.js` and `src/templates/exports/shared.css`
- [x] T042 [P] [US5] Upgrade `tree` in `src/templates/exports/blocks-existing.js` to render up to 3 recursive levels with `×`/`+`/`=` operator pills and dimmed `excluded: true` branches while remaining 100% compatible with 1-level trees
- [x] T043 [P] [US5] Implement `chart` Wave 3 kinds (`slope` connected baseline-to-target lines, `bullet` actual bar + target line + 3 `band_refs` qualitative zones) via `createElementNS` SVG in `src/templates/exports/blocks-wave3.js`
- [x] T044 [US5] Register `canvas`, `slope`, `bullet`, and multi-level `tree`/`sipoc`/`value-chain` composition hints in `src/templates/exports/board-deck.js` and implement Wave 3 document-mode renderers in `src/templates/exports/tech-prd.js`
- [x] T045 [US5] Rebuild templates via `python3 scripts/build_templates.py` and run `test_templates.py` + `test_package_check.py`

**Checkpoint**: All 8 visual primitives and all 41 frameworks are covered natively across Waves 1–3.

---

## Phase 8: Polish, Docs Sync, Plugin Rebuild & Quality Gates

**Purpose**: Synchronize user docs and shipped examples (Constitution Principle VII), rebuild `.plugin-skills/`, and execute automated + browser UI + review/security gates.

- [x] T046 [P] Update `docs/reading-outputs.md` in plain Vietnamese to explain the new board visual blocks, slide compositions, and how they correspond to tables/lists in the tech view
- [x] T047 [P] Update `README.md` and `README.vi.md` feature descriptions (same sections in both languages) to reflect native 41-framework visual layouts and multi-composition board decks
- [x] T048 Update `examples/000-giu-chan-khach-cu/exports/board-deck.html` and `examples/000-giu-chan-khach-cu/exports/tech-prd.html` (re-rendered from its `data.json` with the updated templates, verifying `package_check.py` exits `0`)
- [x] T049 Rebuild tracked plugin skills via `python3 scripts/build_plugin.py --skills` and run `python3 -m unittest discover -s scripts/checks -p 'test_build.py' -v` and `python3 -m unittest discover -s scripts/checks -p 'test_docs_map.py' -v`
- [x] T050 Run `specs/005-rich-export-layouts/quickstart.md` §4 browser visual smoke test (via shared headless Chromium / browser) across light mode, dark mode, custom `--brand-*` theme override, and 16:9 landscape print on representative Vietnamese Wave 1–3 fixtures, fixing any text overlap or contrast issue (`ui-review-gate`)
- [x] T052 Fix review round 1 renderer findings (30/11/2026): one signed waterfall delta in both views with an unknown balance after a missing step; signed stacked charts; flagged reversed ranges; `band_refs`-only bullet bands that keep their slots; unplotted missing radar vertices and the effective radar scale; scale and divider figures in the tech view; figure tokens in tree roots and fishbone labels; percentage-point changes; in-place gap badges for scorecard, SIPOC and stage-gate; separated scatter labels; readable fallbacks for unknown types, forms and kinds; legacy slides laid out as before; `top-kpi-strip` moving only figures; 200-entry list cap; namespaced diagram SVG ids and filtered inline style
- [x] T053 Tighten `scripts/checks/package_check.py` (30/11/2026): ids in every stacked and radar slot, three ascending `band_refs`, numeric plotted figures, ordered range bounds, positive radar maximum, no undrawable targets, no negative percent share, `unlisted-gap`, no appendix composition, scorecard and SIPOC gaps in required slots, 5 MB / 64-level / 200-entry budgets, no symlinked `data.json`; single-pass placeholder build without following symlinks
- [x] T054 Add `valid_legacy_compat.json` and `valid_unknown_fallbacks.json`, the node render harness `scripts/checks/render_harness.js` with behavioural tests in `test_templates.py`, record the 30/11/2026 decisions in `data-model.md` §7 and `contracts/export-blocks.md`, complete the board template header schema, align the 41-framework slide column with category placement, and regenerate templates, example exports and `.plugin-skills/`
- [x] T055 Contain diagram SVGs (review round 2, 30/11/2026): `.diagram-svg` clips and contains paint, `sanitizeSvg` drops `class` everywhere and the root's `overflow`, `clip-path`, `transform` and `style`, and any attribute `url()` other than a local `url(#id)` (case-insensitive)
- [x] T056 Harden the renderer and checker inputs (review round 2): `capLists` skips `__proto__`, `constructor` and `prototype` and the check rejects them with `bad-block`; radar lines break at a missing vertex; a SIPOC gap row keeps one filled cell; `check_path` keeps `exports/`, `data.json`, `spec.md`, `links.md` and `coverage.md` as regular files inside the idea folder, read through the bounded reader; the build refuses a symlinked output folder
- [x] T057 Mark the provenance of each `data-model.md` §7 decision (settled by Fio, or chosen in fix round 1 pending review), add round-2 regression tests, and regenerate templates, example exports and `.plugin-skills/`
- [x] T058 Fix review round 3 findings (30/11/2026): decode CSS escapes in diagram SVG attributes before the `url()` rule; draw open radar runs without fill; report a `spec.md`, `links.md` or `coverage.md` that is not UTF-8 or cannot be read as an `unreadable:` problem line
- [x] T059 Mark the round-2 and round-3 rules in `data-model.md` §7 as pending Fio's review, add round-3 regression tests, and regenerate templates, example exports and `.plugin-skills/`
- [x] T060 Fix review round 4 security findings (30/11/2026): drop diagram SVG attributes whose decoded value uses `image-set(` or `src(`; prefix every `aria-*` id reference (`aria-owns`, `aria-controls`, `aria-activedescendant`, `aria-details`, `aria-errormessage`, `aria-flowto`, `aria-labelledby`, `aria-describedby`)
- [x] T061 Fix UI review round 1 parity findings (30/11/2026): the Wave 1–3 fixtures' tech sections carry whole copies of their board blocks, `core/export-guidelines.md` §3 says so, the scatter tech table names its quadrants, the stage-gate tech rows say when no gate follows and badge a missing condition or stop rule, and the gap summary lists a repeated field once with its places; add `BoardTechParity` tests that render every block of the Wave 1–3 fixtures and the example in both views
- [x] T062 Fix UI review round 1 layout findings: proportional trace bar with outside labels for narrow segments; labelled stacked records for tech tables, board SIPOC, the source matrix and phone lists of dense board figures (radar, hub, fishbone, fit, Wave 1 and 3 charts, funnel, scatter); quadrant coordinates on phones; values above bars on phones; label halos, masked target and milestone guides and line labels off the stroke; stronger secondary marks and bullet bands; excluded tree branches outside the equation without strike-through; dense SVGs capped to the 16:9 frame on wide slides; RACI and bubble-size keys, "Đi tiếp" gate conditions, "Không có số đo" for options without a figure; fixture text that matches its content (5 Whys, OKR, bullet, appendix, MoSCoW groups, driver tree, roadmap gap); add `UiReviewRound1` tests and regenerate templates, example exports and `.plugin-skills/`
- [x] T063 Enforce board/tech block parity in `package_check.py`: a tech block with a board block's `type`, `kind`, `form` and non-blank `title` is a whole copy of it, field for field except `place`, with the board's estimate label kept (`tech-mirror-mismatch`, naming the first difference); state the rule in `core/export-guidelines.md` §3 and `contracts/export-blocks.md`; add `invalid_tech_mirror_dropped_items.json` and `TechMirror` tests; make the `valid_unknown_fallbacks.json` tech sparkline a whole copy
- [x] T064 Fix review round 5 findings (30/11/2026): an excluded depth-1 tree branch keeps its children in the board's "Ngoài phép tính" row (N1); `BoardTechParity` matches a tech block to its board block by title, then type and kind/form, and compares item labels, values and label/value pairs on element boundaries (N4); the gap summary names each place once (N6); diagram SVG attributes whose decoded value uses `element(` or `-moz-element(` are dropped and `aria-actions` is prefixed (R5-1); the `contracts/export-blocks.md` tree row and `core/export-guidelines.md` §3 say excluded branches sit in their own board row and keep data order in the tech view (N5)
- [x] T065 Record the legacy-visible CSS changes of UI fix rounds 1 and 2 as `data-model.md` §7 item 8, pending Fio's review, with an open-decision note under `spec.md` User Story 3 scenario 3 (N3). Round 1 legacy changes: desktop `.bar-value` backing and padding, `.g-bar .g-text` backing, `.kind-note` margin −0.4em → 0.6em, `th` `break-word`, no wrap for `.item-id` and the figures table's period column, SVG label halos, two line labels below a local low, "Không có số đo" for options without a figure; phone stacked tech tables, source-matrix cards, full-width gauge and donut, values above bars and stacked bars
- [x] T066 Fix UI review round 2 findings (captures `ui-review-005/r2b`): tech sections cap their children to the section width and table cells break only between words; table-shaped tech charts use the full section width; the figures register keeps ID and value on one line on phones and its kind column unwrapped on desktop; a two-figure comparison stays side by side on phones; OKR and value-chain tech rows name their objective or group, and a missing OKR baseline shows "Chưa làm rõ" with "Chờ số hiện tại"; bullet bands name their bounds in both views; the excluded tree card has no connector; an option without a figure shows its summary; the appendix lists each open field once with its places; wide-slide SVGs cap at 26cqw; radar ticks sit left of the axis; scatter markers get an outline; fixture text matches its blocks (w1 funnel denominator, w2 radar scores, w2 roadmap gate figures traced to "Kế hoạch triển khai Q1", w3 driver-tree uplifts, bullet headline, value-chain measure, MoSCoW names, w2 and w3 glossary definitions) and the example's two options without a figure get a summary; add `UiReviewRound2` tests and regenerate templates, example exports and `.plugin-skills/`
- [x] T067 Fix review round 6 findings (30/11/2026): a tech block of a board block's `type`, `kind` and `form` is a copy when its title matches or its figure refs equal, contain or sit inside the board block's, so a renamed copy is reported with its title difference (N7); the example's tech line chart takes the board title and target; the parity tests cover the line, bar, meter, compare and timeline kinds; `core/package.md` §11 and `core/export-guidelines.md` §3 and §7 name the rule; exact copies are found by a canonical hash (R6-1) and identical NaN compares equal; a slide-wide estimate label counts only for a board block that shows an estimate (N10)
- [x] T068 Fix review round 6 renderer findings: an excluded tree branch shows its operator (N8); a key result without `actual_ref` shows "Chưa làm rõ" as plain text and "Chờ số hiện tại" in place of the track on board and tech (N9)
- [x] T069 Fix board UI review round 3 findings (captures `ui-review-005/r3`): split slides stack on phones with larger line and gauge labels; bullet bounds without shared endpoints and with the scale maximum, actual marks in the legend colour; the range limit on its own labelled value; compact phone chart records with shared provenance once; radar ticks over the series with a halo and larger axis labels; fixture and example takeaways match their blocks (RACI, value chain, roadmap, appendix, KPI tree)
- [x] T070 Record the round-6 and UI round 3 legacy-visible changes in `data-model.md` §7 item 8, pending Fio's review, and regenerate templates, example exports and `.plugin-skills/`
- [x] T071 Replace heuristic tech-mirror identification with an explicit link (round 7 F1, F3, R7-1; coordinator's choice 30/11/2026, pending Fio's review): a board block's unique `id` and a tech block's `mirror_of` in `scripts/checks/package_check.py`, `bad-mirror` for broken links, linked pairs only, a lazy walk that stops at the first difference, and a bounded `_brief` preview (R7-2); links added to the example, `sample-data.json` and the copying fixtures; `BoardTechParity` matches by `mirror_of`
- [x] T072 Document the copy link in `contracts/export-blocks.md`, `data-model.md` (§1 field table, §7 item 9, item 8 round-7 note), the board template header, `core/export-guidelines.md` §3 and §7 and `core/package.md` §11 rule 11; Drive step 8 runs checks 1–6, 10, 11 and 12 (F2)
- [x] T073 Fix round 7 renderer findings: bullet bounds that need a third line end line two with "…" (F4); `markSharedProvenance` maps cells to columns by colspan (F5); regenerate templates, example exports and `.plugin-skills/`
- [x] T074 Fix UI review round 4 findings, checked on the `ui-review-005/r5b` captures: gauge zone labels above the arc; KPI thresholds table with provenance below each comparison and the stretch above "Tốt" named; line target label inset; seven slides held to the 16:9 budget (tree leaves side by side, hub across the slide width, radar scores beside the plot, bullet and trace rows denser, scatter key on the title row); range end label clear of the limit guide; KPI tree driver line; appendix open items as one list with signing badges; phone records highlight the card; tech driver tree keeps B2B outside the equation; tech scorecard and value-chain rows continue their group on a phone; cost-bridge role and period kept whole; dark-theme bullet bands; larger pillar and stage-gate figures; fixture and example text names its measures (5 Whys, roadmap, pillars, success criteria)
- [x] T075 Fix code review round 8 N2 (`BoardTechParity` compares only tech blocks with `mirror_of`) and N3 (Drive step 8 names rule 12's `links.md` item as check 7); record the round-4 legacy-visible changes in `data-model.md` §7 item 8, pending Fio's review; regenerate templates, example exports and `.plugin-skills/`
- [ ] T051 Run final targeted checks (`test_templates.py`, `test_package_check.py`, `test_build.py`, `test_docs_map.py`, `package_check.py examples/000-giu-chan-khach-cu`) and complete `review-gate` + `security-review-gate` before opening PR
- [x] T076 Fix code review round 9: gauge zone labels clear the threshold label (offset by half its 22 px width plus 8, or a lane below it) (F1); the KPI table names a shared figure source that differs from the block's in its note (F2); the contract's tree tech cell matches the renderer (F3); a range high label on a narrow bar crossing the guide takes a line below the bar (F4)
- [x] T077 Fix UI review round 5 findings, checked on the `ui-review-005/r6` captures: slope marks assumed "after" values as projected ("Dự kiến sau 12 tuần", dashed line, "dự kiến" tag on board and tech); estimate badge guard test (not reproduced: the kicker badge shows at both widths); KPI strip tiles with the icon beside the value and shorter pillar copy for the w2 16:9 budget; takeaways for pillars, fit and budget; shared provenance column hidden with its header (board radar, tech radar and slope); hub nodes with value and description; w3 roadmap leads with the missing checkpoints; appendix full-width rows; KPI tree driver as a nested card; tech phone paired figures, one-fill highlighted rows and register period+kind on one line; radar tick offset; lighter dark-theme muted connectors; neutral radar/Ishikawa titles; "30 phút" said once; record the legacy-visible changes in `data-model.md` §7 item 8, pending Fio's review; regenerate templates, example exports and `.plugin-skills/`
- [x] T078 Fix code review round 10 and security round 10: gauge zone names as a fixed legend row below the dial, each name in its half (two lines of 14 characters, then "…"), recorded in `data-model.md` §7 item 8, pending Fio's review (N1, N2); radar and slope doc tables hide a shared source or period column only when it equals what the block's note shows (N3, S10-1); regenerate templates, example exports and `.plugin-skills/`
- [x] T079 Fix UI review round 6 findings, checked on the `ui-review-005/r8` captures: waterfall endpoints labelled "Thực tế"/"Dự kiến" when a start or total is an estimate, and the w1 title says the saving is projected; tech figures register grouped by shared provenance with a fixed value inset and a wrapping badge; OKR and bullet pairs labelled "Thực tế"/"Mục tiêu", phone radar/OKR/slope values in two aligned columns, slope "Dự kiến" once per projected series; one trace marker per provenance status; scatter dividers labelled on the plot, phone funnel and SIPOC fills on the whole card; w3 roadmap leads with the missing checkpoints and groups both completion criteria with one badge; decision headlines for w1 options and RACI, w2 fishbone, w3 SIPOC, and a w3 AI-fit lead; appendix page cues for single-place gaps; bar and hbar value lanes clear of guides, Gantt copy clear of decision lines; radar tick lane; brighter dark-theme unresolved hub route; one hub metric label; "Bảng SIPOC"; record the legacy-visible changes in `data-model.md` §7 item 8, pending Fio's review; regenerate templates, example exports and `.plugin-skills/`. Desktop hierarchy and whitespace (round 6 medium) left for a captured fix round
- [x] T080 Fix code review round 11 and security round 11: `svgWrapText` truncates an overflowing first word (R11-1, S11-1); a board phone list that hides a shared figure source names it in its note (R11-2, S11-2)
- [x] T081 Fix code review round 12 and security round 12, and the round 6 desktop hierarchy and whitespace item: the hub centre keeps its figure unless the wrapped summary states it as a whole token (N12-1, S12-1); a hidden figure source is compared with the note's exact "; " entries (N12-2, S12-2); on a wide rich-layout slide a lone stages, stage-gate, RACI, pillars, milestones or SIPOC visual fills the body row (flex, `min-height: 0`) with its decision values set larger, legacy slides unchanged; regenerate templates, example exports and `.plugin-skills/`
- [x] T082 Fix code review round 13 and security round 13, and the filled SIPOC capture: the hub centre treats a following "." or "," that no digit follows as sentence punctuation, and does not count a token the wrap cut into "…" or one with a different sign as stating the figure (N13-1, S13-1); a filled SIPOC centres its stretched rows and its last row draws no bottom rule above the footer's rule; regenerate templates, example exports and `.plugin-skills/`
- [x] T083 Replace the hub centre's text heuristic with the token rule (Fio, 01/12/2026): the value line is hidden only when `core.summary` contains `{{<core.ref>}}`, on desktop and the phone list (N14-1, S14-1)
- [x] T084 Fix UI review round 7 (board), Medium rows: all-of conditions as one gate joined by "và" (`figures` `form: "all"`, w3 roadmap); a two-line timeline decision callout that keeps each threshold whole (w2); content-sized filled stage, gate and pillar cards with the gate leading (w1, w2); shared column headings and unbroken units in phone radar and slope records; a `measure` name beside each value-chain figure (w3, board and tech); regenerate templates, example exports and `.plugin-skills/`
- [x] T085 Fix UI review round 8 (board) and round 7 (tech), checked on the `ui-review-005/r12` captures: tech phone radar and slope records with shared column headings, units kept whole and badges under their values; filled stage, gate and pillar groups centred in the desktop body; tech figures register grouped by shared source with differing period or kind kept on each row; tech KPI and slope series name their period in place; board phone plots leave values to the card list below them and the scatter drops its repeated quadrant key; radar ticks in a lane outside the outer ring with guides to their rings; unbroken appendix "Trang N" cues; brighter dark-theme tree branches and timeline rail; tech phone Four Forces grouped by direction; record the legacy-visible changes in `data-model.md` §7 item 8, pending Fio's review; regenerate templates, example exports and `.plugin-skills/`. Estimate-badge row rejected by the coordinator (badge present on every flagged desktop capture); pillar metric names stay deferred
- [x] T086 Fix UI review round 9 (board) and round 8 (tech), checked on the `ui-review-005/r13` captures: a board phone plot followed by its cards hides all its SVG text (no label under 12 css px), the cards carry the names and values in the plot's order (slope by start value), the scatter's bounds and quadrants and the radar's scale once; rows that repeat the block note's source or period leave it to the note, exceptions kept; series values and headings name their period (board slope columns, bullet cards, radar and slope headings), a heading's period on its own unbroken line and a full-line slope badge on the tech phone; tech figures register groups state their provenance above their figures; two charts side by side top-align as one centred group; result-first titles in the w1–w3 fixtures; a lone hero waterfall or scatter draws across the body; the phone gate keeps its filled card and large threshold; numbers keep their units in wrapped SVG labels and gap badges; the dark driver-tree rail uses the quiet ink; one container per tech phone Four Forces direction; record the legacy-visible change in `data-model.md` §7 item 8, pending Fio's review; regenerate templates, example exports and `.plugin-skills/`
- [x] T087 Fix UI review board round 10, Medium rows, checked on the `ui-review-005/r14` captures: the phone radar numbers its vertices at 12 css px or more, each card leads with the same number and the dotted scale guides hide with their ticks; each desktop bullet actual and target names its own period beside it from the figure; the phone scatter key drops the axis bounds, says the two dividers on one line, shows the quadrant names as a 2x2 key and says each card's unit once; the example has none of these blocks, so no legacy-visible change; regenerate templates, example exports and `.plugin-skills/`. Low rows deferred until after 0.1.11 (01/12/2026)
- [x] T088 Fix the final code, security and UI board round 11 reviews, Medium rows: the radar card test allows cell attributes (N16-6); the phone scatter drops an axis parenthetical in one bounded pass and only when it names the values' unit (S-FINAL-1, N16-4); the phone list compares localised source prefixes literally (S-FINAL-4); the hub centre's value counts as said only as a whole token (N16-1, S-FINAL-3); phone slope provenance headings hide by class (N16-2); a radar without `max_ref` names its effective maximum on the phone cards (N16-3); a desktop slope column that mixes periods names each beside its value (N16-5); the w3 bullet headline names the 2027-Q1 target; scatter bubble area is proportional to its size; the example has none of these blocks, so no legacy-visible change; regenerate templates, example exports and `.plugin-skills/`. Low rows deferred until after 0.1.11 (01/12/2026)
- [x] T089 Fix the round-19 code and security re-reviews, Medium rows: the phone radar hides its scale note only when the legend chip gives the maximum (N19-2, S19-1); a long desktop slope name never cuts the start value or its period (N19-3, S19-2); the hub centre hides its value line only when its own marked token survives the wrap (N19-1, S-FINAL-3); every positive scatter bubble keeps a proportional area, with a size list under the plot when the smallest cannot reach the floor (N19-4); the example has none of these blocks, so no legacy-visible change; regenerate templates, example exports and `.plugin-skills/`. Low rows deferred until after 0.1.11 (01/12/2026)
- [x] T090 Apply the owner's stop rule (02/12/2026) to the round-20 re-reviews: revert the round-19/20 mechanisms they found unsound to the simpler earlier form (scatter proportional-size floor and size list; hub private-marker token tracking; desktop slope per-value periods and long-label fallback) and move their edge cases (N16-5, N19-1, N19-4) to the spec 007 follow-ups; keep the phone radar scale-note fix.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies — start immediately.
- **Phase 2 (Foundational)**: Depends on Phase 1 (`T001`–`T006`) — **BLOCKS all user stories (`US1`–`US5`)**.
- **Phase 3 (`US1` — Wave 1)**: Depends on Phase 2 completion.
- **Phase 4 (`US2` — Dual-View Parity & Google Mapping)**: Depends on Phase 2 (and verifies `US1` blocks alongside legacy compatibility).
- **Phase 5 (`US3` — Auto 41-Framework Selection)**: Depends on `US1` (`T013`–`T019`) and `US2` (`T024`) contracts being settled; independent of coding Wave 2/3 JS.
- **Phase 6 (`US4` — Wave 2)**: Depends on Phase 2; parallelizable with `US3` docs work once Wave 1 CSS/JS patterns are stable.
- **Phase 7 (`US5` — Wave 3)**: Depends on Phase 2 (and shares `flow` dispatch from `US1` and `tree` from `blocks-existing.js`).
- **Phase 8 (Polish & Gates)**: Depends on all desired stories (`US1`–`US5`) completing.

### Within Each User Story

1. Write red fixtures & unit tests FIRST and confirm they fail (`Principle V`).
2. Update `scripts/checks/package_check.py` validation rules.
3. Implement board visual blocks + CSS and tech-document renderers (parallel across separate files where marked `[P]`).
4. Rebuild `templates/exports/*.html` via `scripts/build_templates.py` and verify `test_templates.py` + `test_package_check.py` pass.

### Parallel Opportunities

- **Phase 1**: `T002`, `T003`, `T004`, `T005` extract independent files into `src/templates/exports/` in parallel after `T001`.
- **Phase 2**: `T008` (JS/CSS helpers) and `T009` (`package_check.py`) run in parallel after `T007` is started.
- **Phase 3 (`US1`)**: `T011` + `T012` (tests/fixtures) in parallel; `T014` (`matrix`), `T015` (`chart` W1), `T016` (`flow` W1) can be authored cleanly in parallel or cleanly segmented functions before `T017`/`T018` integration.
- **Phase 6 (`US4`)**: `T029` + `T030` (tests) in parallel; `T032` (`radar`/`pillars`/`hub`) and `T033` (`cause`) in parallel.
- **Phase 7 (`US5`)**: `T037` + `T038` (tests) in parallel; `T040` (`canvas`), `T041` (`flow` W3), `T042` (`tree`), `T043` (`slope`/`bullet`) in parallel.
- **Phase 8**: `T046` (`docs/reading-outputs.md`) and `T047` (`README.md`/`README.vi.md`) in parallel.

---

## Parallel Example: User Story 1 (Wave 1)

```bash
# Red tests first (parallel):
Task: "T011 [P] [US1] Create Wave 1 valid and negative fixtures in scripts/checks/fixtures/package/"
Task: "T012 [P] [US1] Add unit tests in scripts/checks/test_package_check.py"

# Wave 1 renderers (parallel across separate primitive groups):
Task: "T014 [P] [US1] Implement matrix (quadrant, scatter, heatmap) in src/templates/exports/blocks-wave1.js"
Task: "T015 [P] [US1] Implement chart Wave 1 kinds (waterfall, hbar, stacked, range) in src/templates/exports/blocks-wave1.js"
Task: "T016 [P] [US1] Implement flow Wave 1 forms (chevron, stage-gate, funnel) in src/templates/exports/blocks-wave1.js"
```

---

## Implementation Strategy

### MVP First (Phases 1–5: Foundation + Wave 1 + Parity + Auto-Selection)

1. Complete **Phase 1 & Phase 2** → modular `src/templates/exports/` build + `test_templates.py` baseline green.
2. Complete **Phase 3 (`US1`)** → Wave 1 (`matrix`, `waterfall`/`hbar`/`stacked`/`range`, `chevron`/`stage-gate`/`funnel`) live.
3. Complete **Phase 4 (`US2`)** & **Phase 5 (`US3`)** → full parity, fallback safety, Google Slides/Docs instructions, and automatic 41-framework mapping rules.
4. **STOP and VALIDATE**: Run `quickstart.md` checks + Wave 1 browser visual check — this already delivers ~70% of missing framework visuals as a shippable increment.

### Incremental Delivery (Waves 2 & 3)

5. Complete **Phase 6 (`US4` — Wave 2)**: `radar`/`pillars`/`hub`, `cause`, and 6 `slide.composition` layouts → validate checkpoint.
6. Complete **Phase 7 (`US5` — Wave 3)**: `canvas`, `sipoc`/`value-chain`, 3-level `tree`, `slope`/`bullet` → validate checkpoint.
7. Complete **Phase 8 (Polish & Gates)**: sync docs, examples, rebuild `.plugin-skills/`, pass `ui-review-gate`, `review-gate`, and `security-review-gate`.
