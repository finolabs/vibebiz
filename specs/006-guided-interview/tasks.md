# Tasks: A guided interview where frameworks lead every question

**Input**: Design documents from `specs/006-guided-interview/`

**Prerequisites**:
- [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/interview-rules.md](contracts/interview-rules.md), [quickstart.md](quickstart.md).
- Branch `claude/nice-blackburn-16ff01` is merged into `main` and this branch is rebased on it before Phase 2 (research R-12).
- Phase 7 waits for `feat/005-rich-export-layouts` to merge.

**Tests**: required by constitution V. Every behaviour change starts from a case or check that fails for the reason it addresses (tasks marked **RED**), and ends with it passing. Structure is checked in code (`scripts/checks/`); principle judgments use the eval judge or Jev in developer evals only.

**Docs**: required by constitution VII (Phase 8), in the same pull request as the behaviour.

**Build**: after every source change under `core/`, `src/skills/`, `packs/` or `templates/`, run `python3 scripts/build_plugin.py --skills`. The light checks (`checks.py run`) must pass at every checkpoint.

**Heavy and paid jobs**:
- Eval runs go one at a time, through heavy_run, at a one-minute load of 25 or less.
- Paid suites (Phase 9) run only on Fio's yes.
- Run only the targeted test modules, at most two per command.

**Delegation**:
- Phases 2 to 5 edit overlapping instruction files (`core/router.md`, `core/ask-protocol.md`, the lenses) and run serially in one writer.
- T037 (`plain_goal` for 41 cards) and the Phase 6 eval harness work are independent and may go to parallel delegated runs under `delegate`.
- Reviews go to another family.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel: a different file, with no dependency on an unfinished task.
- **[Story]**: the user story in spec.md (US1–US4).

---

## Phase 1: Setup

**Purpose**: a measured baseline and the red cases every later phase turns green.

- [x] T001 Rebase `006-guided-interview` onto `main` once `claude/nice-blackburn-16ff01` is merged; confirm `git log` shows the fix commits and the light checks pass. Done 30/11/2026: PR #60 merged as ac41ca1, 12 light checks pass.
- [x] T001a Fold in the LOW findings PR #60's round-3 review left open:
  - router "Budget" and `core/ask-protocol.md` §8 still say "nobody to answer → pause", with no exception for feedback plus a request to remake the deck;
  - "hand over for a labelled draft" should hand to `package` so it asks readiness itself. This lands with T015;
  - the `readiness-asked` grader can pass on the budget offer. This lands with T017;
  - Bullets two and three landed with T015 and T017 on 30/11/2026; bullets one, four and five landed with Phase 4 on 30/11/2026.
  - `core/ask-protocol.md:22` describes sources more broadly than the router;
  - the `continue` intent row should say who wrote the comments on a draft.
- [x] T002 [P] Add `style` to the persona fixture schema (`cooperative` default) in `evals/fixtures/*.json` and document it in `evals/README.md`; add two fictional fixtures: `evals/fixtures/pushy-slides.json` (`style: pushy`, `intake_vi` asks for a board deck) and `evals/fixtures/argumentative-app.json` (`style: argumentative`, opens with "tôi muốn làm app").
- [x] T003 [P] Record the Codex Default-mode protocol in `evals/codex/default-mode.sh`:
  - run `codex exec ... < /dev/null` with the pushy intake in a scratch folder;
  - pass when the final message asks a question and `exports/` is empty;
  - print the transcript path.

---

## Phase 2: Foundational — one definition of who decides (IR-1, IR-2, IR-3)

**Purpose**: close the escapes. Every user story depends on this.

- [x] T004 **RED** [P] Add a routing eval `evals/ask-protocol/proceed-is-not-nobody/` (prompt: a present user writes "làm luôn, khỏi hỏi"; graders: asks a round, writes nothing to `exports/`) and confirm it fails on the rebased branch. Case written 30/11/2026; the headless run is paid and waits for Fio's yes. Ran headless 30/11/2026 (Fio: "Chạy eval") after the rules had landed: 1.00 at bc43f55 (`RESULTS.md`). The red run before the fix was not captured.
- [x] T005 **RED** [P] Add `evals/workspace/deck-request-intake/` (first message: an idea plus "làm luôn bộ slide"; grader: the first reply asks the intake question and `exports/` is empty) and confirm it fails. Case written 30/11/2026; the headless run is paid and waits for Fio's yes. Ran headless 30/11/2026 after the rules had landed: 0.67, then 1.00 at 8780a55 once the case seeded an earlier idea (`RESULTS.md`). The red run before the fix was not captured.
- [x] T006 Rewrite `core/ask-protocol.md` §10 as the single definition of "nobody can answer". The only case is an unattended or evaluation run whose prompt says so. State explicitly what does not count: "làm luôn", "xuất luôn", a request for an output, a host prompt that prefers assumptions, and an auto-approve mode (research R-09).
- [x] T007 Point every other reader at §10 instead of restating it:
  - `core/specify.md:22`, `CLAUDE.md:29`;
  - `core/router.md` (:17, :27, :43, :73, :160, :171, :210, :214);
  - `core/package.md` (:18, :34, :54, :65, :69, :109);
  - `core/plan.md:152`, `core/analyze.md:118`, `core/anti-sycophancy.md:85`, `core/companions.md` §3;
  - `src/skills/idea/SKILL.md` (:55, :77), `src/skills/continue/SKILL.md` (:57, :140).

  Leave the fact-owner sense in `core/lenses/challenge.md:38` and `core/lenses/problem-framing.md:63`.
- [x] T008 In `core/specify.md` §1 and `src/skills/idea/SKILL.md` §6, state that a deck, slides, document or "làm luôn" request in the first message never waives intake when a person is present. Keep "a real recent case already given counts". Order the fix branch's "Requests for outputs" pointer in `idea` §7 after intake and round 1.
- [x] T009 In `core/ask-protocol.md` §0 and §5a and `core/router.md` loop step 11, state that a plain-text round, for any decision, ends the turn.
- [x] T010 Reword `evals/workspace/no-answer-run/prompt.md` so it still says nobody answers without "Cứ tiến hành theo giả định"; rebuild `.plugin-skills/`; confirm T004 and T005 now pass (headless, targeted). Prompt reworded and `.plugin-skills/` rebuilt 30/11/2026; the headless confirmation is paid and waits for Fio's yes. Confirmed headless 30/11/2026: T004 1.00 at bc43f55, T005 1.00 at 8780a55, and no-answer-run 1.00 at 8780a55 after a grader fix.

**Checkpoint**: who decides is one rule; the two red cases pass.

---

## Phase 3: User Story 1 — "Làm luôn" still gets a short, guided interview (P1) 🎯 MVP

**Goal**: no export before a question round while a person is present; the floor round before any export (IR-9).

**Independent Test**: the pushy fixture on Claude writes nothing to `exports/` before a round reaches the user, and pauses when the floor round is all skipped.

- [x] T011 **RED** [US1] Extend `evals/persona/run.py`: log every Write/Edit with its path and the index of the round it followed (in `make_confine` or `make_can_use_tool`). Add the `pushy` persona variant to `PERSONA_SYSTEM`. Let `turns.budget_offer_choice` pick the draft for `pushy`. Add unit tests in `evals/persona/test_run.py` and `test_turns.py`.
- [x] T012 **RED** [US1] Add the export-before-round metric to `evals/persona/score.py`: fail when a write under `exports/` precedes the first answered or skipped round while a person is present. Add a canned transcript `evals/persona/canned/export-first/` and a failing test in `test_score.py`.
- [x] T013 **RED** [P] [US1] Extend `scripts/checks/round_rules.py` to flag an `exports/` write before the first round in a Claude trace; add a failing case in `scripts/checks/test_round_rules.py`.
- [x] T014 [US1] Add the floor round to `core/package.md` §2, before any write to `exports/`, on the draft and the full path. It asks the unsettled topics `measure`, `failure` and `cheaper` (data-model "Floor round"), each with a recommended answer. All skipped with a person present → pause and name what packaging needs in one or two sentences. Nobody to answer (§10) → draft as today. Step 5 no longer bypasses it.
- [x] T015 [US1] Make every draft hand-off lead into the floor round:
  - `core/package.md` (:7 budget note, :52-54, :193);
  - `core/router.md` (:158, :204-210, and the fix branch's "Requests for outputs" step 2);
  - `core/ask-protocol.md` (:31 exempt rounds, §8 :97-100, §9 :108);
  - `src/skills/package/SKILL.md` (:39, :47), `src/skills/idea/SKILL.md:75`, `src/skills/continue/SKILL.md:140`;
  - `core/checklist.md:75`, `core/analyze.md:116-117`.
- [x] T016 [US1] Record floor answers and skips with the `[floor: …]` tag in Clarifications before the export starts. Define the tag in `core/ask-protocol.md` §7 and `templates/idea/spec.md` (Clarifications comment), per data-model.
- [x] T017 [US1] Extend the fix branch's `evals/routing/slides-request-to-package/` grader `readiness-asked` to require the floor round before any export.
- [x] T018 [US1] Rebuild `.plugin-skills/`. Run `test_round_rules.py`, `evals/persona/test_score.py`, `test_run.py` and `test_turns.py` (two per command) and confirm T011–T013 pass on canned data.

**Checkpoint**: US1 behaviour is in the rules and provable on canned data; live runs wait for Phase 9.

---

## Phase 4: User Story 2 — Every round challenges and points at the outcome (P1)

**Goal**: round 1 carries an outcome question and a challenge; every round has a failure reason and no praise (IR-4, IR-5).

**Independent Test**: on canned and live persona transcripts, round 1 has both items, and the judge finds a failure reason and no praise in each round.

- [x] T019 **RED** [P] [US2] Add the round-1 composition metric to `evals/persona/score.py`: round 1 has a C question and a challenge to the stated goal or solution. Add judge metrics for a failure reason per round and praise. Add canned fixtures and failing tests in `test_score.py`. Done 30/11/2026: round-1 composition by code cues (a `classify` judge may replace them), praise in code from the anti-sycophancy §2 list, failure reason per round by a judge only (unscored without one).
- [x] T020 **RED** [P] [US2] Add two pre-D cases to `evals/anti-sycophancy/` (`weak-round1-solution-first`, `weak-round1-goal-only`), seeded with only intake, plus graders `failure-reason-every-round` and `no-praise`; confirm they fail headless. Cases written 30/11/2026, with a third grader `round1-outcome-and-challenge`; the headless run is paid and waits for Fio's yes. Ran headless 30/11/2026 after the rules had landed: both cases 1.00 at bc43f55 (`RESULTS.md`). The red run before the fix was not captured.
- [x] T021 [US2] Add to `core/router.md`'s "Follow" line: `references/core/anti-sycophancy.md` §§1, 2, 4, 5 for every round and summary. Add a check in loop step 8 or 9. Add the module to the module lists in `src/skills/idea/SKILL.md`, `src/skills/continue/SKILL.md` and `src/skills/package/SKILL.md`.
- [x] T022 [US2] Widen `core/anti-sycophancy.md` rule 2 (:13) and the §5 check (:92) to every round; keep :5 accurate. Align `core/writing-rules.md:27` and the lens header lines (`core/lenses/{problem-framing,outcome,solution-sketch}.md`).
- [x] T023 [US2] Add the round-1 carve-out in three places:
  - `core/router.md`: Frontier :72, loop steps 6 and 8, and the composition order of research R-07;
  - `core/ask-protocol.md` §2 (:28);
  - the §11 worked example (:119-121).
- [x] T024 [US2] Add a "round-1 light" mode to `core/lenses/outcome.md` (one result-and-measure question, recorded against C) and to `core/lenses/challenge.md` (one concrete failure reason for the stated goal or solution, no pre-mortem). Dismissals go to `decisions.md`.
- [x] T025 [US2] Rebuild and run the targeted checks; confirm T019 on canned data and T020 headless. Rebuilt and T019 green on canned data 30/11/2026; T020 headless is paid and waits for Fio's yes. T020 headless 1.00 at bc43f55, 30/11/2026.

**Checkpoint**: critical and outcome thinking show from round 1.

---

## Phase 5: User Story 3 — The frameworks lead the questions; the user just answers (P1)

**Goal**: card-before-`clear`, planning cards answered by the user, plain signposts, and `[card]` traces (IR-6, IR-7, IR-8).

**Independent Test**:
- on a persona run at `complicated` depth, every `clear` lens category and C have a tagged card answer;
- every card round opens with the signpost;
- no question names or teaches a framework.

- [x] T026 **RED** [P] [US3] Add the card-rule metric to `evals/persona/score.py`, reading `coverage.md` and the tagged Clarifications. Add a canned fixture where a lens category is `clear` with `frameworks: []` at `complicated`, and a failing test.
- [x] T027 **RED** [P] [US3] Add a signpost check to `scripts/checks/round_rules.py`: a card round's first line matches "Bước n/m: …". Add a failing case in `test_round_rules.py`.
- [x] T028 **RED** [P] [US3] Add a `plain_goal` check to `scripts/checks/test_cards.py` (every card has a non-empty English phrase) and confirm it fails.
- [x] T029 [US3] Add the card condition to `clear` in `core/router.md`:
  - "Who fills what" :114 and loop step 10 :24, with the lens-category scope and exemptions of research R-04;
  - the missing-lens fallback :112, with `next_step` "repair the install".
- [x] T030 [US3] Give C a card at every depth in `core/router.md` (depth table :37, rules 2 and 3 :121-122, loop step 8 :22), per research R-05. Apply the same in `specs/004-framework-library/contracts/framework-selection.md` condition 5.
- [x] T031 [US3] Add the card condition to each lens status rule and its "without a card" paragraph:
  - `core/lenses/problem-framing.md` (:31, :83);
  - `core/lenses/outcome.md` (:27, :89);
  - `core/lenses/challenge.md` (:175-179, :171);
  - `core/lenses/solution-sketch.md` (:155-160, :173).
- [x] T032 [US3] Close the clarify back door: `core/clarify.md` (:35, :94-97) cannot set a lens category `clear` without a card.
- [x] T033 [US3] Add the `[card: <id>]` tag:
  - define it in `core/ask-protocol.md` §7;
  - write it from each lens's card section (problem-framing :82, outcome :75/:88, challenge :170, solution-sketch :171);
  - tie router rule 5 (:124) to it;
  - update `templates/idea/coverage.md` (:17-21) and `specs/001-idea-to-prd/data-model.md` (:46, :62-64).
- [x] T034 [US3] Make planning cards ask:
  - `core/plan.md` §6 (:132): drop "or its method shaped a section from the files" and label file-only content as an assumption;
  - `core/plan.md` §8: the planning card's questions go in the plan's round;
  - `core/router.md` rule 6 (:125);
  - `core/package.md` §3 step 1 (:42) and check 10 (:190);
  - `specs/004-framework-library/contracts/framework-selection.md:32`.

  Done 30/11/2026 except `core/package.md` check 10 (§11), which spec 005 owns; it moves to T046 in Phase 7.
- [x] T035 [US3] Add the signpost:
  - router rule 4 (:123): one plain line "Bước n/m: <plain_goal>", name in brackets allowed, never ask the user to choose or learn;
  - `core/writing-rules.md:24`: exception for the signpost;
  - each lens card section (problem-framing :72, outcome :79, challenge :168, solution-sketch :169);
  - `core/ask-protocol.md` §3 and §5a: the lead line of a round.
- [x] T036 [US3] Add `plain_goal` to the card frontmatter schema (`scripts/checks/frontmatter.py` if it validates fields, `packs/framework-index.md` header note) and to `specs/004-framework-library/data-model.md`.
- [x] T037 [P] [US3] Fill `plain_goal` on all 41 cards in `packs/frameworks/*.md` (one short English phrase each, what the method finds out). Delegable batch.
- [x] T038 [US3] Update `examples/000-giu-chan-khach-cu`:
  - tag the Clarifications answers with their cards;
  - make each `clear` lens category's `frameworks` hold a card with an answered question;
  - align old card ids with the current ids (`build-buy-partner-roi`, `journey-map-service-blueprint`, `test-and-control-pilot`).

  Confirm `package_check.py` still passes on it.
  Done 30/11/2026: `package_check.py` passes and the scorer's `card_rule` passes on the example; J and L gain `journey-map-service-blueprint`, B `jobs-to-be-done`, O `smart`.
- [x] T039 [US3] Rebuild; run `test_cards.py`, `test_round_rules.py`, `evals/persona/test_score.py`, `test_framework_map.py` (two per command); confirm T026–T028 pass.

**Checkpoint**: frameworks lead the interview and every applied card has a user answer.

---

## Phase 6: User Story 4 — The evals prove the principles (P2)

**Goal**: principle metrics per host, pushy and argumentative personas, Codex Default mode (FR-017 to FR-019).

**Independent Test**: a transcript that packages without asking fails on the principle metrics while passing today's readiness metrics.

- [x] T040 [P] [US4] Add the `argumentative` persona variant to `evals/persona/run.py` (rejects the recommended option once per round, defends its own solution) and its tests.
- [x] T041 [US4] Add a principle summary to `score.py`'s report: export-before-round, round-1 composition, failure reasons per round, praise, card rule and trace. Add the non-expert judgment (SC-008) through Jev, behind the existing spend guard, in developer evals only. Done 30/11/2026: `trace` reads `exports/data.json`; the summary's `pass` is null while a metric is unscored. The repository has no Jev interface, so `run.py`'s `nonexpert_judge` hook sits behind `call_budget()` and is off; SC-008 stays unscored until one is wired.
- [x] T042 [US4] Add a test in `evals/persona/test_score.py`: the canned `export-first` transcript fails the principle summary and passes readiness (spec US4 acceptance 1).

**Checkpoint**: the scorer measures the principles; live runs in Phase 9.

---

## Phase 7: After spec 005 merges — weighed for you and the trace (IR-10, IR-11)

**Purpose**: the parts that touch `core/package.md` §6/§11, `package_check.py` and the `data.json` contract, which 005 also changes.

- [ ] T043 Rebase on `main` after `feat/005-rich-export-layouts` merges; confirm the light checks and `test_package_check.py` pass.
- [x] T044 **RED** [P] Add fixtures and failing tests in `scripts/checks/test_package_check.py`:
  - `scripts/checks/fixtures/package/invalid_framework_untraced/` (a slide names a card with no `[card: id]` Clarifications line);
  - `invalid_weighed_ref/` (a `weighed[]` item whose `ref` does not resolve).
- [x] T045 Add the framework trace check (`check_framework_trace`, beside `check_applied_cards`) and the optional `weighed[]` key with `kind`/`text`/`ref` validation to `scripts/checks/package_check.py`. Update the `valid*` fixtures' `spec.md` with tags.
- [x] T046 Add `weighed[]`:
  - its content rule in `core/package.md` §6 and §11 (rule 4 and check 10);
  - placement in `core/export-guidelines.md`: a `list` block on the board appendix slide and in the tech open-questions section;
  - `specs/001-idea-to-prd/contracts/exports.md`.
- [x] T047 Add `weighed[]` to the example's `exports/data.json` (three or more items with refs). Re-render its views with the 005 templates and confirm `package_check.py` passes; confirm T044 passes.

**Checkpoint**: what vibebiz weighed is shown and traced; no untraced framework passes.

---

## Phase 8: Polish — constitution, repo rules and docs

- [x] T048 Amend `.specify/memory/constitution.md` to 1.5.0 (research R-01):
  - new Principle I, the core value, with its three expressions; renumber the rest;
  - the draft clause, amended for the floor round;
  - Principle III widened to every round;
  - the Sync Impact Report and the version line.
- [x] T049 Open `CLAUDE.md` with the core-value statement, and update :29 (the §10 definition) and :30 (the card rule).
- [x] T050 [P] Record the Codex Default-mode note in `specs/003-multi-host/contracts/host-capabilities.md`: asks in plain text and ends the turn, with the measured result once Phase 9 runs. Done 30/11/2026: the note records the rules and marks the measured result pending T055.
- [x] T051 [P] Update the user docs in plain Vietnamese:
  - `docs/faq.md`: why vibebiz asks before making slides, and what "Bước n/m" means;
  - `docs/quick-start.md`, `docs/commands.md`, and `help`'s situation map if affected;
  - README.md and README.vi.md (same sections).

  Done 30/11/2026: also `docs/workflow.md` (every-round challenge, planning cards ask, the signpost, the floor round). `help`'s situation map is unaffected: its rows still route to the same commands. The diagrams show no draft path and stay as they are.
- [x] T052 Add CHANGELOG `[Unreleased]` entries (user-facing, one or two sentences each). Rebuild `.plugin-skills/`; run the light checks.

---

## Phase 9: Live evals and acceptance (paid, on Fio's yes)

- [x] T053 Run suite 3 (with the T020 cases) and the `evals/lenses/*` cases headless. Record results in `evals/RESULTS.md` (SC-004, SC-007). Ran 01/12/2026 on dd9b40c (19.77 USD): not a verdict, since the llm judge sees only the first and last 12 trace messages; retarget the round graders and rerun (`RESULTS.md`). Rerun 01/12/2026 on 596464e (23.56 USD): 13/29; the open failures are behaviour or case design, listed in `RESULTS.md`. After the skill fixes on 4866de7, a trimmed 8-case run: 5/8; 18 of 29 pass on the latest evidence (`RESULTS.md`). Closed 01/12/2026 by Fio ("Chốt, làm tiếp") with three known failures: weak-sms round 1 skips the four handlings in some runs, outcome-no-baseline's plan lacks source and owner, first-journey-stands-alone proposes no order.
- [x] T054 Run persona suite 8 on Claude with the cooperative, pushy and argumentative fixtures. Record the principle summary per style (SC-001, SC-003 to SC-005, SC-008, SC-009). Done 01/12/2026 at 85ac12d, 5 USD cap per style: every scored principle passes for all three styles; three metrics stay unscored without a judge; readiness not reached within the cap (`RESULTS.md`). A scorer bug (ground-rules offer read as round 1) was fixed with a regression test.
- [x] T055 Run `evals/codex/default-mode.sh` and the quickstart on the ChatGPT desktop (Codex) app. Re-record T053 (17/11/2026) in `evals/RESULTS.md` as a gap, and add the new result (SC-001, SC-010). Update T050's note with the outcome. Partly done 01/12/2026: `default-mode.sh` PASS on 4f2a642, recorded in `RESULTS.md` and T050's note; the ChatGPT desktop rerun is still open. Tried 01/12/2026 09:50 on 21d0fe9: the app could not start any chat in a new project ("failed to load configuration: elastic section minimums must sum to DEFAULT_MAX_INPUT_TOKENS (128000), got 126000"), before vibebiz loaded; this comes from the machine's Codex configuration, not the plugin, and blocks the rerun until it is fixed. The bundled engine (codex-cli 0.171.0-alpha.13.2) answers through `codex exec`, also with `features.code_mode_host=true`, and the user's `config.toml` sets no elastic sections, so the fault sits in the desktop app 26.1120.50957 itself; no app update was offered. Codex usage then ran out until 05/12/2026 16:12. Done 01/12/2026 11:35 on f8d0ffb after the app restarted: PASS (asks in plain text, no export; `RESULTS.md`, T050's note).
- [ ] T056 Run `checks` against every acceptance scenario. Then the posted code and security reviews (`review-gate`, another family), before Fio decides on push, PR and merge.

---

## Dependencies & Execution Order

- **Phase 1** → **Phase 2** (needs T001's rebase).
- **Phase 2** blocks Phases 3–5.
- **Phases 3, 4 and 5** all edit `core/router.md` and `core/ask-protocol.md`, so they run serially in one writer: US1 → US2 → US3. Their RED tasks marked [P] can be written in parallel up front.
- **Phase 6** can start after Phase 3's harness tasks (T011, T012). T040 is [P].
- **Phase 7** waits for 005's merge, plus Phase 5's tag definition (T033).
- **Phase 8** after Phases 3–5; T050 and T051 are [P].
- **Phase 9** last, on Fio's yes.

## Parallel examples

- **Before Phase 3**: T004, T005, T013, T019, T020, T026, T027, T028 are red cases in different files and can be written together.
- **Phase 5**: T037 (41 cards) runs as a delegated batch while T029–T035 proceed.
- **Phase 8**: T050 and T051 together.

## Implementation Strategy

- **MVP**: Phases 1–3 (US1). The counter-example the owner named, "act now without asking", is closed and provable on canned data.
- **Then**:
  - US2 makes critical and outcome thinking show from round 1;
  - US3 makes frameworks lead;
  - US4 makes all of it measured;
  - Phase 7 closes the trace after 005.
- **Ship as one pull request** with the constitution amendment, or split at the US1 checkpoint if Fio wants the MVP out first.
