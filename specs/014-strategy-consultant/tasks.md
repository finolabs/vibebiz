# Tasks: A senior strategy consultant at the owner's side

**Input**: [spec.md](spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/conversation.md](contracts/conversation.md), [amendments.md](amendments.md) (wording approved by Fio on 30/12/2026: "Duyệt, làm tiếp")

**Who**: "coordinator" is the session that runs this spec. "worker" is one delegated run. Workers on the same files run one at a time. Stages are those of the plan.

**Done for every task**: the free checks it names pass, `.plugin-skills/` is rebuilt when a source changed, and each removed baseline line has its row in `specs/010-token-budget/rule-trace.md`.

## Phase 1: Rules (stage 1)

- [x] T001 worker: write the approved wording of amendments.md into `.specify/memory/constitution.md` (version 2.0.0, Last Amended 2026-12-30, Sync Impact Report) and `CLAUDE.md`, word for word
- [x] T002 worker: add the outcome `superseded` to `scripts/checks/test_rule_trace.py` and the header of `specs/010-token-budget/rule-trace.md`: allowed for a judgement row only when `new` names `spec 014 FR-###` and that requirement exists; failing test first (research R9)

## Phase 2: Foundation (stages 1 and 2)

- [x] T003 worker: write `scripts/checks/test_advice.py`, failing first: shipped `core/`, `src/skills/`, `packs/` and `templates/` hold no signpost rule, no "Through a card" rule, no category prerequisites or ranking, and no pointer to a removed file; `core/advise.md` and `core/self-check.md` exist and are loaded by `idea` and `continue`; no shipped text compares vibebiz with a consulting firm (FR-014 to FR-016, FR-025, FR-026)
- [x] T004 worker: extend `scripts/checks/test_advice.py` with a reader for `advice.md` by data-model.md: the five sections, `state`, `how sure`, every `rests on` line ending in a record or "general knowledge", `History` append-only between two versions of a fixture; and accept `advice.md` as an optional file in `scripts/checks/test_workspace.py`
- [x] T005 coordinator: draft `core/advise.md` (framing, current view, choosing questions, recommendation, pushback, disagreement, crisis and small test, the seven points as the test for a message)
- [x] T006 coordinator: draft `core/self-check.md` (the 15 categories for a new initiative and for something already running, the three results, which gaps go back to the owner, which details wait for the requirements document)

## Phase 3: US1 The right question first, US2 A conversation led by a hypothesis (stage 2)

**Test on its own**: `test_advice.py` passes for the core, and an idea folder made by hand from the shoe-chain example validates.

- [x] T007 [US2] worker: cut `core/router.md` to the session's mechanics; remove Depth, Frontier, Ranking, Who fills what and Frameworks; remove `core/router/card-revisit.md` and `core/router/missing-lens.md`; adapt the other `core/router/*.md`; keep budget, contradictions, requests for outputs, facts before questions and close
- [x] T008 [US1] worker: adapt `core/specify.md`, `core/router/two-ideas-in-one.md` and `core/review.md`: competing initiatives, or whether to go on with something running, are the question itself (FR-003); two unrelated problems still split
- [x] T009 [US2] worker: turn `core/lenses/*.md` and `core/clarify.md` into know-how opened when a question needs it: keep the techniques, remove category ownership, status rules and card hand-offs
- [x] T010 [US2] worker: add `templates/idea/advice.md`, update the comments of `templates/idea/coverage.md` and `templates/idea/spec.md`, and add the file to `core/workspace/*.md` and `core/drive-workspace.md`; the Drive layout contract gets the same optional file
- [x] T011 [US2] worker: load the new modules in `src/skills/idea/SKILL.md` and `src/skills/continue/SKILL.md`; `core/ask-protocol.md` opens a round with the view and drops the card tag; remove the `frontier` command, `templates/workspace/prerequisites.json` and their builder and tests; keep every load under today's ceiling in `scripts/checks/load_paths.json`

## Phase 4: US3 A recommendation it can defend, US4 The method fits the situation (stage 2)

**Test on its own**: no instruction makes a method compulsory, and `status: ready` needs the owner's decision on a recommendation.

- [x] T012 [US3] worker: readiness and the budget offer in `core/router/*.md` and `core/anti-sycophancy.md` follow the recommendation: ready when the owner decided and the self-check left no gap for them; insistence alone never moves the advice; a decision against it is an `answer` entry (research R3)
- [x] T013 [US4] worker: `packs/framework-index.md`, its generator and `packs/frameworks/*.md` lose the rules on compulsory use; the knowledge, the links between cards and the origins stay

## Phase 5: US5 A self-check before the board sees it (stage 3)

**Test on its own**: both examples package; a deck with another order passes; one that leaves out the decision, the options or the risks fails.

- [x] T014 [US5] worker: `core/package.md`, `core/plan.md`, `core/checklist.md` and `core/analyze.md` read `core/self-check.md`; the builders' details are asked after the format round only when the document is chosen (FR-018 to FR-020)
- [x] T015 [US5] worker: failing test first, then `scripts/checks/package_check.py` accepts a `framework_reasons` line naming existing records or the old `[card: ]` tag; `board.order` and `board.left_out` for every kind with the always-shown parts of data-model.md; rebuild `src/templates/exports/pack.py`
- [x] T016 [US5] worker: `core/export-guidelines.md`, `core/deck-design.md` and `core/document-design.md` build the argument from the owner's decision, and show no disagreement (FR-013, FR-021)
- [x] T017 [US2] worker: `core/working-page.md` and `src/skills/status/SKILL.md` start with the current view and the next step; no count of categories as progress

## Phase 6: US6 Ideas already started keep working (stage 3)

- [x] T018 [US6] worker: fixtures of an idea from v0.2.2, half way and packaged, in `scripts/checks/fixtures/`; tests that both validate, that the packaged one still passes the package check, and that the loads for `continue` say how `advice.md` is written from the files

## Phase 7: Proof and docs (stage 4)

- [x] T019 worker: retire the 70 cases of `evals/frameworks/` and the 5 on category order in `evals/routing/`, keeping the two by-name cases and the name grader; reduce the four depth cases in `evals/lenses/`; write the 8 cases of quickstart.md in `evals/advice/`; replace the card rules in `evals/persona/score.py`. Written, not run
- [x] T020 worker: the two examples in `examples/` show `advice.md` and the new way; rebuild their pages only where the data changed
- [x] T021 worker: README pair, `docs/`, `src/skills/help/`, `CHANGELOG.md`; the workflow diagram redrawn, the unused card and route diagrams removed (FR-026)
- [ ] T022 coordinator: read the whole core once as an owner would meet it, against contracts/conversation.md
- [x] T023 worker: draft pull request; one code review and one security review by another agent family; one re-review at most (pull request 109, reviewed)
- [x] T024 coordinator: **stop for Fio**: run one paid case after his yes, report its price, then the other seven after his yes (done after Fio's yes: one case, then the other eight)
- [x] T025 coordinator: **stop for Fio**: the merge. A release is his separate decision (pull request 109 merged 30/12/2026; v0.2.3 released on that separate decision)

## Order

Phase 1 → Phase 2 → 3 → 4 → 5 → 6 → 7. T005 and T006 are written while T001 to T004 run. The core works as a whole only after Phase 4, so nothing is pushed as ready before it.
