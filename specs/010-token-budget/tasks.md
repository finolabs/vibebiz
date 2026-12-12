---
description: "Tasks for spec 010, token budget"
---

# Tasks: Token budget

**Input**: [spec.md](spec.md) (approved 2026-12-11), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md), [findings.md](findings.md)

**Tests**: required. Constitution Principle VI: each cut starts red. The red for a cut is the budget check (T004) failing on the skill it targets, or a new check failing for new behaviour (T005, T020, T031). The eval suites that cover the files a task touches (research R-07) are named on the task as **Suites**; code checks run per task through the heavy-job lock, paid suite runs are batched per story checkpoint with Fio's yes.

**Every task that edits a source file**: regenerate `.plugin-skills/` (`python3 scripts/build_plugin.py --skills`), add a row to `specs/010-token-budget/rule-trace.md` for every rule-bearing line removed, moved, merged or replaced, with its kind (`judgement` or `mechanical`, FR-015a), and leave every judgement step whole (Settled Decision 4, FR-015).

**Gate `[after 009]`**: the task starts only after spec 009 (`009-template-redesign`) merges, rebased on it (Settled Decision 9). Every other task can start now.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an unfinished task)
- **[Story]**: US1–US6 of spec.md

---

## Phase 1: Setup

- [x] T001 Create `specs/010-token-budget/rule-trace.md` with the columns of data-model.md "Rule trace entry" (`old`, `rule`, `disposition`, `new`, `kind`, `covered_by`) and the rule "a `judgement` entry is never `removed` or `replaced`"
- [x] T002 [P] Create `scripts/checks/load_paths.json` per contracts/load-paths.md: budgets (`idea` 14000, `continue` 13500, `status` 4000, `package` 18000, `constitution` 6500, `help` 4500, `descriptions` 420, `skill_files` 6300, `idea_round` 4000) and today's paths per skill and branch, as listed in baseline.md §2–§3
- [x] T003 [P] Record the baseline pass rate of every suite from the latest runs in `evals/RESULTS.md` into `specs/010-token-budget/baseline.md` §7 "Eval baseline"; for any suite with no run on `9b6c009`, list it as needing a baseline run (paid, Fio's yes)

---

## Phase 2: Foundational (guards, red before any cut)

- [x] T004 Write `scripts/checks/test_budgets.py` per contracts/load-paths.md (word count as baseline.md, the three failure kinds, `package` counting only the sections spec 010 owns); run it on today's tree and confirm it is red on every skill budget, the descriptions and `skill_files`
- [x] T005 [P] Write `scripts/checks/test_rule_trace.py` per research R-06: diff the guidance tree (`src/skills/`, `core/`, `packs/framework-index.md`, `docs/`) against `9b6c009`; fail on a removed non-blank line neither found again nor listed in `rule-trace.md`, and on a `judgement` row marked `removed` or `replaced`; confirm green on the unchanged tree
- [ ] T006 [P] Run suite 8 (simulated sessions) on `9b6c009` and record input tokens per session in `specs/010-token-budget/baseline.md` §8 as the SC-009 baseline (paid: Fio's yes before the run)
- [x] T007 Decide the disposition of the "Clarifications / Session 2026-11-12" block at the end of `core/ask-protocol.md` (part of the §11 worked example, or a stray spec fragment); record it in `rule-trace.md`

**Checkpoint**: guards in place and red; cuts can start.

---

## Phase 3: User Story 1 - An interview round carries only what the round needs (P1) 🎯 MVP

**Goal**: `idea` ≤ 14,000, `continue` ≤ 13,500 always-loaded words; a two-category round ≤ 4,000 new words with one card per category; `package` without the export path ≤ 18,000.

**Independent Test**: the fictional example through intake and three rounds; `test_budgets.py` for `idea`, `continue`, `idea_round`; suites 2, 8, 10 at baseline.

### Cards (F1)

- [x] T008 [US1] Write `scripts/build_indexes.py` generating the "Selection" table of contracts/card-index.md into `packs/framework-index.md` between its markers, from each card's frontmatter and its "When to use" / "When not to use" first sentences; extend `scripts/checks/test_framework_map.py` to fail when the table differs from the generator's output (red first, then generate). **Suites**: 10
- [x] T009 [US1] Rewrite router "The loop" step 8 and "Frameworks" rules 1–3 and 8 in `core/router.md` to select from the "Selection" rows of the round's categories and open only the card handed over; a card asked for by name is opened directly; the choice among eligible cards stays the model's (judgement). Depends on T008. **Suites**: 2, 8, 10

### Branch references (F3, contracts/branch-references.md)

- [x] T010 [US1] Move the router branches to `core/router/`: `contradictions.md`, `findings-from-analyze.md`, `changes-from-the-board.md`, `feedback-on-outputs.md`, `two-ideas-in-one.md`, `requests-for-outputs.md`, `readiness.md`, `close-the-run.md`, `card-revisit.md`; one trigger pointer each in `core/router.md`; all judgement, moved whole. Depends on T009 (same file). **Suites**: 2, 8, 10
- [x] T011 [P] [US1] Move `core/ask-protocol.md` §0 → `core/ask-protocol/question-tool-by-host.md`, §5a → `plain-text-round.md`, §9 → `all-skipped.md`, §10 → `nobody-to-answer.md` (keep the one-line definition pointer "§10 alone defines nobody to answer" as the pointer), §11 and the block decided in T007 → `core/examples/ask-protocol.md`. Depends on T007. **Suites**: 2, 4, 8
- [x] T012 [P] [US1] In `core/workspace.md`: move the Drive and no-folder parts of §1 and §1a → `core/workspace/storage-drive-or-none.md`; add `core/workspace/pick-an-idea.md` taking an intent's filter (from `continue` §2 and `package` §2, S6); add `core/workspace/first-use.md` (the ground-rules offer and the example mention from `idea` §4–§5, S17). **Suites**: 7, fake-drive cases
- [x] T013 [P] [US1] Move `core/working-page.md` §4 → `core/working-page/first-page.md` and §7 → `core/working-page/page-questions.md`. **Suites**: working-page cases, 2, 7
- [x] T014 [P] [US1] In `core/anti-sycophancy.md`: move §4 → `core/anti-sycophancy/dismissed-risk.md`; remove §5 "Check before sending" as a restatement of §1 (no-op, F8); keep one row of the §3 table and one language of §2, moving the rest to `core/examples/anti-sycophancy.md`; own the "numbers carry source, period and label" rule (F6). **Suites**: 3
- [x] T015 [P] [US1] In `core/lenses/problem-framing.md` §3, `core/lenses/challenge.md` §4.1–§4.4 and `core/lenses/outcome.md` §3: replace the restated techniques with a pointer to the card that owns each (F5); move challenge §4.6 → `core/lenses/challenge/ground-rules.md` and outcome §6 → `core/lenses/outcome/okr-link.md`. **Suites**: 3, 8, 10
- [x] T016 [P] [US1] Move `core/outcomes.md` §3 → `core/outcomes/board.md` and §6 → `core/outcomes/tech-review.md`. **Suites**: 7, outcomes cases
- [x] T017 [P] [US1] In `core/writing-rules.md`: make §1–§2 the single owner of language, address, "no file names, paths, field names or codes", "no terminal" and command names in the host's form (F6, S2, S3); move §5 → `core/writing-rules/other-languages.md`; remove §6 (restates §1–§4) and the generic sentences of §2 bullet 1 and §4 tone (F8). **Suites**: 4, 9
- [x] T018 [P] [US1] In `core/clarify.md` and `core/specify.md`: remove the "follow writing-rules" header lines, restated "nobody to answer" definitions and the provenance line (`UPSTREAM.md` owns it) (F6, F8). **Suites**: 2, 4
- [x] T019 [P] [US1] In `core/plan.md`, `core/checklist.md`, `core/analyze.md`: remove duplicates of the "no new facts", "not yet clarified", "not tech-reviewed" and number-label rules in favour of their owners (F6); move `analyze.md` §5 examples to `core/examples/analyze.md`. **Suites**: 5, 6

### Skill files (S)

- [x] T020 [US1] Edit `src/skills/idea/SKILL.md` body: S2 (keep the persona clause), S3, S4 (one load line), S5, S17 (pointer to `core/workspace/first-use.md`), S18, S7 ("Done when" on §1, §4, §5). Depends on T012, T017. **Suites**: 1, 2, 8
- [x] T021 [US1] Edit `src/skills/continue/SKILL.md` body: S2, S3, S4, S5, S6 (pointer to `core/workspace/pick-an-idea.md` with the intent filters), S9 (the §5 example to `core/examples/continue.md`), S11, S7 ("Done when" on §4, §5). Depends on T012, T017. **Suites**: 1, 2, 7, outcomes cases

### After spec 009 merges

- [x] T022 [US1] `[after 009]` Edit `core/package.md` §1–§5, §10, §12: remove duplicates (F6) and the nobody-to-answer restatements; move §13 → `core/package/drive-mode.md`. **Suites**: 5, 6, fake-drive cases
- [x] T023 [US1] `[after 009]` Edit `src/skills/package/SKILL.md` body: S19 (section map → "run `package.md` in order"), S20 (stop states), S2–S5, S6 (pick-an-idea with the `ready`-first filter), S11, S7 ("Done when" on §2). Depends on T012, T022. **Suites**: 1, 5, 6
- [x] T024 [US1] `[after 009]` FR-010: change `core/working-page.md` "Loads" to 009's per-part guides of the blocks the page uses and the reference command summary; never `export-guidelines.md` or `package.md` whole. Depends on T013. **Suites**: working-page cases, 2, 7

**Checkpoint US1**: `test_budgets.py` green for `idea`, `continue`, `idea_round` (and `package` after T022–T023); suites 2, 3, 4, 7, 8, 10 at baseline (paid batch, Fio's yes); SC-002 recorded without 009's guides (≤ 46,000), and with them after T024 (≤ 30,000).

---

## Phase 4: User Story 2 - Mechanical work costs no model tokens (P1)

**Goal**: with a shell, zero model-written words for the table of contents, the `status` rows and the coverage table; without one, identical files (SC-004, SC-005).

**Independent Test**: `status` on three ideas and one `continue` round, with and without a shell; `test_workspace_command.py` green.

- [x] T025 [US2] Write `scripts/checks/test_workspace_command.py` per contracts/workspace-command.md: `toc`, `status`, `coverage`, `frontier` against `evals/fixtures/` and `evals/index/` expected files; a broken workspace exits non-zero with no partial write; red first
- [x] T026 [US2] Extend `scripts/build_indexes.py` to generate `templates/workspace/prerequisites.json` from router "Frontier"'s prerequisite table, with a sync check in `scripts/checks/test_workspace_command.py`. Depends on T008, T025
- [x] T027 [US2] Write `templates/workspace/vibebiz_ws.py` (Python 3.10 standard library, invoked `python3 -I`) with the four subcommands, JSON summary output, temporary-file-then-replace writes; make T025 green. Depends on T025, T026
- [x] T028 [US2] In `core/workspace.md` §7: command first ("with a shell, run `vibebiz_ws.py toc`; read its summary"), the rule moved to `core/workspace/table-of-contents.md` for sessions without a shell or a failed command. Depends on T012, T027. **Suites**: 7, fake-drive cases
- [x] T029 [US2] Coverage count and table: command first in `core/clarify.md` §6, router "The loop" step 10 and `core/ask-protocol.md` §7, one short rule without a shell. Depends on T010, T011, T018, T027. **Suites**: 2, 7, 8
- [x] T030 [US2] Router "Frontier": the prerequisite lookup from the command or `prerequisites.json`; the waiting and direction rules and the ranking stay the model's (judgement). Depends on T026, T029 (same file). **Suites**: 2, 8, 10
- [x] T031 [US2] Edit `src/skills/status/SKILL.md`: rows from `vibebiz_ws.py status` with the prose of §2 and §4 kept as the path without a shell (S16); S2–S5; S7 ("Done when" on §1–§3). Depends on T027, T028. **Suites**: 1, 7, fake-drive cases
- [x] T032 [US2] In `core/drive-workspace.md` §5: state that no command writes in Drive mode and point to `core/workspace/table-of-contents.md` for the shared rules instead of restating them. Depends on T028. **Suites**: fake-drive cases, 7

**Checkpoint US2**: `test_workspace_command.py` green; a `status` transcript shows only the command summary; suite 7 and the fake-drive cases at baseline.

---

## Phase 5: User Story 3 - Small skills stay small (P2)

**Goal**: `help` ≤ 4,500 per question, `constitution` ≤ 6,500, `status` ≤ 4,000.

**Independent Test**: five help-suite questions and `constitution` with and without its optional steps; `test_budgets.py` for the three skills.

- [x] T033 [US3] Extend `scripts/build_indexes.py` to generate `docs/questions.md` (one line per docs question or section: question, page, heading) and `scripts/checks/test_docs_map.py` to check it against the docs' headings; red first. Depends on T008
- [x] T034 [US3] Edit `src/skills/help/SKILL.md`: answer from `references/docs/questions.md` (S14); move §4's app and setup paragraphs → `src/skills/help/app-and-setup.md` and §5 → `src/skills/help/example.md` (S12, S13); name the tie trigger on the ask-protocol pointer (S15); S2, S3, S11 (§2 positive: "Name the command and stop; the interview judges the idea"), S7. Depends on T033. **Suites**: 1, 9
- [x] T035 [US3] Edit `src/skills/constitution/SKILL.md`: §5 OKR recording → `src/skills/constitution/okrs.md`, §5a reading the answer → `src/skills/constitution/colour-answer.md`, keeping the offer sentence and the question inline (S8, judgement, moved whole); §4 example and §8 sample → `core/examples/constitution.md` (S9); rewrite line 51 positively (S10); S2–S5, S11; "Done when" on §1–§8 (S7). Depends on T017. **Suites**: 1, ground-rules cases

**Checkpoint US3**: `test_budgets.py` green for `help`, `constitution`, `status`; suite 9 and the ground-rules cases at baseline.

---

## Phase 6: User Story 4 - Every session pays less for being installed (P2)

**Goal**: six descriptions ≤ 420 words (SC-006); routing 100 %.

- [x] T036 [US4] Rewrite the descriptions of `src/skills/idea/SKILL.md`, `continue`, `status`, `constitution`, `help` (S1): leading word first, one example per branch, "Not for" as bare sibling names. Depends on T020, T021, T031, T034, T035 (same files). **Suites**: 1
- [x] T037 [US4] `[after 009]` Rewrite the description of `src/skills/package/SKILL.md` (S1), keeping "Open this skill before any Google, PowerPoint, Word or PDF skill". Depends on T023. **Suites**: 1

**Checkpoint US4**: suite 1 at 100 %; `descriptions` budget green.

---

## Phase 7: User Story 5 - Nothing is lost (P1)

**Goal**: SC-005, SC-007, SC-008, SC-008a.

- [x] T038 [US5] Run `scripts/checks/test_rule_trace.py` over the whole tree; resolve every untraced line; list any rule no suite covers as `uncovered` in `rule-trace.md`. Depends on all edit tasks of US1–US4 that are not `[after 009]`; rerun after T022–T024, T037
- [ ] T039 [US5] Add an eval case `evals/index/no-shell-session/` that runs the fictional example from intake to a draft with Bash denied and compares the written files with a session with a shell (SC-005); run it (paid, Fio's yes). Depends on T028–T031. *Case added in 4982f1d; the run waits on Fio's yes.*
- [ ] T040 [US5] Check SC-008a on suites 2, 3, 8, 10: framework trace, outcome and measure in round 1, a failure reason every round, open questions with owners; record the rates next to the T003 baseline in `baseline.md` §7. *Waits on the paid baseline and final runs (T003, T045): no transcripts exist on either tree.*

---

## Phase 8: User Story 6 - Budgets hold after this spec (P3)

- [x] T041 [US6] Make `scripts/checks/test_budgets.py` part of the release checks listed in `scripts/checks/test_build.py` (or the repository's release check list), so a skill over budget fails the build; prove it by adding 500 words to a module in a scratch copy and seeing it fail
- [x] T042 [US6] Add a "Token budget" paragraph to `CONTRIBUTING.md`: the budgets live in `scripts/checks/load_paths.json`, a new branch goes in a reference behind a trigger pointer, and a raised budget needs Fio's yes

---

## Phase 9: Polish and cross-cutting

- [x] T043 Remove the **Reads** and **Used by** header lines of the `core/` modules (F8) after confirming no check parses them (`grep` in `scripts/checks/`); keep **Writes** and **Fills**. Runs after every module task above (it touches every module). **Suites**: 2, 7
- [x] T044 Regenerate `.plugin-skills/` and `dist/vibebiz.plugin`; run `scripts/checks/test_build.py`, `test_budgets.py`, `test_rule_trace.py` through the heavy-job lock. *12/12/2026: build and rule trace green; `test_budgets` red on the open budgets (`baseline.md` §9). Second cut pass, same day: status, constitution and skill files within budget; idea, continue and package still over (`baseline.md` §9, last paragraph).*
- [ ] T045 Run every suite of spec 001 Appendix I once on the final tree (paid, Fio's yes); a suite below its threshold or its T003 baseline reverts the cut that broke it (SC-008)
- [ ] T046 Run suite 8 on the final tree and compare input tokens per session with T006 (SC-009, ≥ 40 % less; paid, Fio's yes)
- [ ] T047 Release review per `CLAUDE.md` "Release review": README pair, `docs/` and its diagrams, `help`'s situation map, the fictional example against what ships; update `specs/001-idea-to-prd/contracts/modules.md` for the new branch references

---

## Dependencies and execution order

- **Setup (T001–T003)** → **Foundational (T004–T007)** → stories.
- **US1** first (MVP). Inside US1: T008 → T009 → T010 (router file); T011, T012, T013, T014, T015, T016, T017, T018, T019 in parallel (one file or folder each); T020, T021 after T012 and T017; T022 → T023, and T024, after 009 merges.
- **US2** after T008 (generator) and the module splits it edits: T025 → T026 → T027 → T028, T029 → T030; T031 after T027, T028; T032 after T028.
- **US3**: T033 after T008; T034 after T033; T035 after T017. Can run beside US2.
- **US4**: T036 after the five skill edits; T037 after T023.
- **US5**: T038 after the edits; T039 after US2; T040 at the US1–US2 checkpoints.
- **US6**: T041 after T004; T042 any time.
- **Polish**: T043 after every module task; T044–T047 last.

**Waiting on spec 009**: T022, T023, T024, T037 (and the reruns of T038 after them). Everything else can start now.

## Parallel examples

```text
US1, after T007: T011 ask-protocol · T012 workspace · T013 working-page · T014 anti-sycophancy
                 · T015 lenses · T016 outcomes · T017 writing-rules · T018 clarify+specify · T019 plan+checklist+analyze
US2 beside US3:  T025–T027 (command) · T033–T034 (help) · T035 (constitution)
```

## Implementation strategy

1. **MVP = US1 without the `[after 009]` tasks**: cards from the index and branch references take the largest share of the interview's load. Stop, run the US1 checkpoint, report the words saved.
2. **Then US2** (the command) and **US3** (small skills) in parallel, by file.
3. **US4, US5, US6**, then the `[after 009]` tasks once 009 merges, then the polish.

Total: 47 tasks. By story: setup 3, foundational 4, US1 17, US2 8, US3 3, US4 2, US5 3, US6 2, polish 5. Waiting on 009: 4.
