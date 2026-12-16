# Tasks: Designed decks

**Input**: [spec.md](spec.md), [plan.md](plan.md)

## Phase 1: The command (US2)

- [x] T001 [US2] Turn `src/templates/exports/deck.py` into a module: build from text, data block, draft mark, estimate-label stop, fonts from `parts/core.shared.css`
- [x] T002 [US2] Call it from `src/templates/exports/pack.py` for `--idea` and `--verify` when `exports/deck.src.html` exists; ship it through `scripts/build_templates.py`
- [x] T003 [US2] `scripts/checks/test_deck.py`: figures filled, missing figure stops, script or outside address stops, typed digits and left-out figures listed, draft mark, estimate label, hand edit found by `--verify`, fixed layout without a source

## Phase 2: The flow (US1, US3)

- [x] T004 [US1] Finish `core/deck-design.md` with the trials' gaps
- [x] T005 [US1] Wire the step into `core/package.md`, `core/package-branches.md`, `core/package/drive-mode.md`, `core/export-guidelines.md`, `core/review.md`, `core/router/requests-for-outputs.md`
- [x] T006 [US3] The change path: source kept beside the set, only the slides concerned edited

## Phase 3: What describes the product

- [x] T007 `CLAUDE.md` two rules, `THIRD_PARTY_LICENSES.md`, `CHANGELOG.md`
- [x] T008 README pair, `docs/`, and both examples with their designed decks
- [ ] T009 Rebuild, targeted tests, draft pull request, one code and one security review

## Phase 4: Proof

- [x] T010 [US1] Package one example through `package` in a fresh session; Fio looks at the deck (SC-001, SC-002). Run 16/12/2026, deck sent to Fio, his word still open
- [x] T011 [US3] Correct one slide and compare the images of the others (SC-004). Run 16/12/2026: eleven images byte-identical
- [ ] T012 [US1] One deck in Cowork (SC-003), after Fio installs the build
