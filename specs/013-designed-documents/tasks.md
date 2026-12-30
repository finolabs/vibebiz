# Tasks: Designed documents, no fixed layouts

**Input**: [spec.md](spec.md), [plan.md](plan.md), [research.md](research.md), [contracts/design-sources.md](contracts/design-sources.md), [amendments.md](amendments.md)

**Who**: "coordinator" is the session that runs this spec. "worker" is one delegated run. Tasks in one worker run share files and go in order.

## Phase 1: The document can be made (US2)

**Goal**: the pack command makes a document from a designed source (FR-008 to FR-011). The fixed layouts still work until phase 4.

- [x] T001 [US2] worker: write `scripts/checks/test_doc.py`, failing first: figures and text tokens filled; each stop of the contract; estimate label; draft mark; hand edit found by `--verify`
- [x] T002 [US2] worker: split the page script of `src/templates/exports/deck.py` into a shared part and a deck part, with the deck's behaviour unchanged (`scripts/checks/test_deck.py` passes)
- [x] T003 [US2] worker: `src/templates/exports/doc.py`: the reader, text tokens, section and contents checks, A4 print rules, `docCheck()` with `figures` and `wide`
- [x] T004 [US2] worker: call it from `src/templates/exports/pack.py` for `--idea`, `--verify` and `--view` when `exports/doc.src.html` exists, and print the `item:` list; ship it through `scripts/build_templates.py`

**Checkpoint**: quickstart 3 and 4 pass on a small test source.

## Phase 2: The guide and the sample (US1) — stop for Fio

- [x] T005 [US1] coordinator: write `core/document-design.md` with `writing-for-agents`, by FR-001 to FR-007
- [x] T006 [US1] a fresh agent that has seen no earlier document designs `examples/000-giu-chan-khach-cu/exports/doc.src.html` from the guide alone; record its time and tokens in `research.md` R8
- [x] T007 [US1] coordinator: look at the page at 1280 px and 390 px and at every A4 sheet; run `docCheck()`; compare every item with the data (SC-002, SC-003); move what the agent lacked into the guide, then fix the sample
- [x] T008 [US1] **Fio looks at the sample**, web page and PDF (SC-001). Phase 4 waits for his yes

## Phase 3: The deck's page (US5, US6)

Needs T002. It can run while Fio looks at the sample.

- [x] T009 [US6] worker: tests first, then free scrolling and the slide-by-slide view in `src/templates/exports/deck.py` (FR-021 to FR-023)
- [x] T010 [US5] worker: tests first, then the connector check in the shared page script, with a test page that rebuilds the crossed arrow and one with correct arrows (FR-014)
- [x] T011 [US5] coordinator: `core/deck-design.md`: `class="link"`, the diagram question in §5, the scrolling page in the opening lines; the same question in `core/document-design.md` (FR-015)
- [x] T012 [US5] [US6] coordinator: quickstart 7 and 8 in the shared Chromium; correct any sample deck the check finds at fault (SC-008, SC-009)

## Phase 4: The removal (US3, US4) — after Fio's yes on T008

- [x] T013 [US4] worker: a working page that holds every block its module names, kept as a test fixture; its images taken before anything is removed
- [x] T014 [US3] worker: tests first, then `src/templates/exports/pack.py` writes no page without a source, prints `design:`, and loses the layout filling and the fit estimates; `scripts/checks/package_check.py` ignores `layout` and `composition` (FR-012, FR-013)
- [x] T015 [US3] worker: remove the 29 parts' drawing code, the `board.css` files, deck-only code in the kept parts, both `.tpl.html` files and the generated full pages; `scripts/build_templates.py` builds the working page only; guides and `framework-map.json` stay without layout hints (FR-016 to FR-018)
- [x] T016 [US3] worker: remove the tests and fixtures that only served the fixed layouts from `test_templates.py`, `test_template_parts.py`, `test_theme.py` and `test_pack.py`; list each removed class with its reason in the report
- [x] T017 [US4] coordinator: compare the working page's images before and after (SC-005) and count the lines left (SC-006)
- [x] T018 [US3] coordinator: one path in `core/package.md`, `core/package-branches.md`, `core/package/drive-mode.md`, `core/export-guidelines.md`, `core/review.md`, `core/companions.md`, `core/router/feedback-on-outputs.md`, `core/router/requests-for-outputs.md`, `core/router/two-ideas-in-one.md` and `src/skills/package/SKILL.md`, the no-shell path included

## Phase 5: What describes the product

- [x] T019 coordinator: `CLAUDE.md` and the constitution, by [amendments.md](amendments.md)
- [x] T020 [P] a fresh agent designs the `stock-sync` document in both languages; the coordinator looks at it beside the sample (US1 scenario 2, FR-019)
- [x] T021 worker: `scripts/readme_demos.py` prints designed documents; remove `scripts/readme_gallery.py`, `scripts/readme_gallery_shoot.sh`, the images in `assets/demos/layouts/` and the three fixed sample documents
- [x] T022 coordinator: README pair, `docs/`, `help`, the contracts of specs 001, 002, 008 and 009, `CHANGELOG.md`; edit the Vietnamese for natural wording (FR-020)
- [x] T023 worker: update the eval cases that describe fixed pages (`evals/package/`, `evals/routing/strategy-portfolio-narrow/`); run none

## Phase 5b: What the ChatGPT trial showed (added 2026-12-17)

- [x] T028 coordinator: the guidance for FR-024 to FR-028 in `core/deck-design.md`, `core/document-design.md`, `core/export-guidelines.md`, `core/package.md` and `core/package-branches.md`, and `CHANGELOG.md`
- [x] T029 worker: apply it, take the record ids out of the second example's deck, add the pack command's note (FR-026) with its test, rebuild, trace the changed rules
- [x] T030 coordinator: look at the changed slide, read the build's test output

## Phase 6: Proof and handover

- [x] T024 coordinator: build, quickstart 1 to 10, then targeted tests for every changed module
- [x] T025 [US1] change one section of the sample's source and compare the images of the others (SC-007)
- [ ] T026 one code and one security review of the pull request, one re-review at most; a UI review if Fio asks for one
- [ ] T027 Fio's word on the merge; then both main checkouts are brought up to date

## Order

- T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008.
- T009 → T010 → T011 → T012 may run beside T005 to T008: they touch `deck.py` and the shared script, not `doc.py`.
- T013 → T014 → T015 → T016 → T017, after T008 and T012. T018 goes beside T014.
- Phase 5 after phase 4, except T020, which needs only T008. Phase 5b after phase 5, and before T026.

**Smallest useful result**: phases 1 and 2, a designed document in one example, with nothing removed yet.
