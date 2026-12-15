# Tasks: Review ideas and reader-first board decks

**Input**: `specs/011-review-decks/` (spec, plan, research, data-model, contracts, quickstart)
**Delivery**: one branch `011-review-decks`, five stages, one pull request with one review round at the end. Each stage is one worker run, accepted before the next starts.
**Order**: the stages of `plan.md` order the stories by shared data, not by story number.
**Tests**: each task that adds a refusal adds its failing fixture first. Run only the named modules, through the heavy-job lock.
**After every source change**: `python3 scripts/build_templates.py`, then `python3 scripts/build_plugin.py --skills`; `python3 scripts/build_indexes.py` when docs headings change. Never edit `.plugin-skills/` or `templates/exports/` by hand.

## Phase 1: Setup

- [x] T001 Apply the approved amendment to `.specify/memory/constitution.md` (1.9.0) and the matching text in `CLAUDE.md`

## Phase 2: Stage 1, forms of package (US4, US5)

**Goal**: the deck alone is the default package, and its figures say what they are.
**Independent test**: quickstart 1 and 2.

- [x] T002 [US5] Add fixtures under `scripts/checks/fixtures/package/`: a deck alone (no `tech` key, `estimate_status: not-applicable`), and failing ones for `false-review` and `bad-projection`
- [x] T003 [US5] In `scripts/checks/package_check.py`, accept a missing `tech` key and then skip its ten sections, its copied blocks and its link; require `not-applicable` exactly when `tech` is absent; keep every present check when it is there (tests in `test_package_check.py`)
- [x] T004 [US4] In `scripts/checks/package_check.py`, accept the labels `measured`, `confirmed`, `assumed`, `projected`; refuse `bad-projection` (a projected figure without `basis`, or `basis` on another label) and `false-review` (`tech-reviewed` with no `tech-review` decision in `decisions.md`)
- [x] T005 [US5] In `src/templates/exports/pack.py`, write and fit `tech-prd.html` only when `tech` is present; without it, remove no file and say in the summary that an older `tech-prd.html` is left over (tests in `test_pack.py`)
- [x] T006 [US4] In `src/templates/exports/parts/core/part.js`, `view-board/part.js` and `view-working/part.js`, show no text about a tech review or tech document when the state is `not-applicable`; list every `assumed` and `projected` figure, with its basis, on the sources page; add the vi and en words for the two new labels
- [x] T007 [US5] Record the choice: `tech_view` in `templates/idea/coverage.md`, `templates/workspace/vibebiz_ws.py` and its consumers, and `core/workspace/table-of-contents.md`; read a missing value as `data-model.md` says
- [x] T008 [US5] Rewrite the format round and what depends on the choice in `core/package.md`, `core/package-branches.md`, `core/package/` and `core/export-guidelines.md` §1 and §3, following `contracts/package-forms.md`; `exports/spec.md` is always kept
- [x] T009 [US5] Sweep the remaining mentions of a tech team in `core/` and `src/skills/` against "Words" in `contracts/package-forms.md`: keep, move behind the choice, or reword; leave `docs/` to T030
- [x] T010 [US5] Add `scripts/checks/test_tech_mentions.py`: user-facing strings in `core/`, `src/skills/` and the template texts name a tech team only in the listed places
- [x] T011 Run `test_package_check` with `test_pack`, `test_templates` with `test_template_parts`, `test_budgets` with `test_tech_mentions`, and the tests of any workspace file changed in T007

**Checkpoint**: a deck alone packages cleanly, and the worked example with its tech document packages as before.

## Phase 3: Stage 2, every board deck (US3)

**Goal**: a deck reads as if written for its reader.
**Independent test**: both fixtures read by eye on screen.

- [x] T012 [US3] Refuse `record-id-on-slide` on slides 1 to 9 in `scripts/checks/package_check.py`, with a failing fixture
- [x] T013 [US3] Move framework credits off slides 1 to 9 into the appendix: `board.frameworks` in `src/templates/exports/parts/view-board/part.js`, `pack.py` and the check; `slides[].frameworks` stays as the trace
- [x] T014 [US3] Show what vibebiz weighed without record ids on the slides, and keep the ids on the sources page (`parts/view-board`, `parts/core`)
- [x] T015 [US3] Make plan rows valid without an owner in the check, the timeline part and its guide; open questions keep theirs
- [x] T016 [US3] Write the reader rule in `core/writing-rules.md` and point to it from `core/export-guidelines.md` §2 and packaging's last look in `core/package.md`
- [x] T017 [US3] Fit fixtures and the worked example to T012 to T015, then render both decks in the shared Chromium and read every slide

## Phase 4: Stage 3, the review deck (US2)

**Goal**: a review packages into its own deck with no hand repair.
**Independent test**: quickstart 3 and 5.

- [ ] T018 [US2] Add a fictional review fixture with two approver questions, one projected month and one slide left out, plus failing ones for `bad-kind`, `bad-order` and `unanswered-question`
- [ ] T019 [US2] In `scripts/checks/package_check.py`, read `idea.kind`, use the category-to-slide map of `contracts/review-deck.md` for a review, and check `idea.period`, `board.order`, `board.left_out` and `board.questions`
- [ ] T020 [US2] In `src/templates/exports/parts/view-board/part.js`, draw the review's roles in `board.order`, skip what is left out, number the pages as shown, and give the review its cover (title, period, version, no decision)
- [ ] T021 [US2] In `src/templates/exports/parts/framework-map.json` and `pack.py`, place cards by role for a review
- [ ] T022 [US2] Render the review fixture at 1440 px and as PDF, and read every page

## Phase 5: Stage 4, the interview (US1, US6, US7)

**Goal**: a review is recognised and asked the right questions; corrections are recorded.
**Independent test**: guidance read against the acceptance scenarios; budgets hold.

- [ ] T023 [US1] Write `core/review.md` from `research.md` R1 and R8 and `contracts/review-deck.md`, loaded only for a review, with `writing-for-agents`
- [ ] T024 [US1] Settle `kind` at intake in `core/specify.md`, record it in `templates/idea/coverage.md`, close the categories a review does not use, and add the pointer in `core/router.md`
- [ ] T025 [US1] Ask for the approver's earlier questions in round 1 for both kinds (`core/router.md`), within its four questions, and record them as `AQ-n`
- [ ] T026 [US6] Recommend a draft in `core/router/budget.md` when only an outside answer is missing; ask whether the figure is needed first; mark inferred figures as inference in `core/ask-protocol.md`
- [ ] T027 [US7] Record corrections of order, wording and dropped slides in `core/router/feedback-on-outputs.md`, and forbid editing a finished page
- [ ] T028 [US7] Add `--verify` to `src/templates/exports/pack.py` with `page-edited`, and call it before publishing in `core/package.md`
- [ ] T029 [US1] Update the descriptions and bodies of `src/skills/idea` and `src/skills/package` by replacement, and the paths in `scripts/checks/load_paths.json`

## Phase 6: Stage 5, docs and proof

- [ ] T030 Update `docs/`, `help`'s situation map, `README.md` and `README.vi.md`, the contracts of specs 001 and 003, and `UPSTREAM.md` if touched; extend T010's check to `docs/`
- [ ] T031 Add a fictional review example under `examples/` that passes the package and Spec Kit compatibility checks
- [ ] T032 Write the three evals of quickstart 7 under `evals/`; run them only after Fio's yes to the cost
- [ ] T033 Run quickstart 1 to 6 once on the final commit, then one review round (code and security) on the pull request
- [ ] T034 Hand one real deck to Fio to read (SC-009)

## Dependencies

T001 before all. Stage 1 blocks the others, since they read its labels and data shape. Stage 3 needs stage 2. Stage 4 needs stage 3's field names. Within a stage the tasks run in order: most share `package_check.py`, `pack.py` or `part.js`, so none is marked parallel.

## First useful increment

Stage 1 alone already gives users a deck without a tech team in it.
