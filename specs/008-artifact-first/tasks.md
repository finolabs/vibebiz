# Tasks: Artifact first

**Input**: [spec.md](spec.md) (User Story 1, FR-001 to FR-006), [plan.md](plan.md), [data-model.md](data-model.md), [contracts/template-parts.md](contracts/template-parts.md), [quickstart.md](quickstart.md)

**Tests**: required and written first (constitution VI, FR-035).

**Scope**: T001 to T016 are increment 1. T017 to T033, at the end, are the rest of the backlog Fio asked for on 03/12/2026 ("làm một lèo xong tất cả backlog luôn đi rồi chạy test một lần"). From that message on, tests are written beside the code and run in one pass at the end (T031), so "passes" in a "Done when" is judged there.

**Start**: no task starts before Fio allows implementation. Grades follow `delegate`: easy, medium, hard, very hard. "Writer" is the proposal; the coordinator accepts every task by reading the diff and running the named checks.

## Phase 1: Setup

- [x] T001 Record the approved rule text: apply E1 to E5, the first part of L5 and W6, exactly as in `specs/008-artifact-first/amendments.md`, to `specs/005-rich-export-layouts/plan.md`, `research.md` and `contracts/export-blocks.md`, `CLAUDE.md`, and `specs/001-idea-to-prd/contracts/exports.md`. Done when a search finds every approved sentence once and no other line changed. *Easy · coordinator (rule files).*
- [x] T002 Freeze the baseline in `scripts/checks/fixtures/templates/baseline-a48ee14/`: `board-deck.html.gz` and `tech-prd.html.gz` from `git show a48ee14:templates/exports/<name>`, gzip without a timestamp, and `SOURCE.md` with the commit, the command, both SHA-256 values and the replace and retire rules of the plan. First check whether `origin/main` has changed `src/templates/exports/` or `templates/exports/` since a48ee14; if so, follow the plan's rule and name the folder after the new commit. Done when the unpacked files equal the commit's files byte for byte. *Easy · claudework.*

## Phase 2: Foundational (checks that fail first)

- [x] T003 First make `scripts/checks/render_harness.js --styles` record styles set directly (`style.width = …`) as well as through `setProperty()`, with a test that a bar chart with changed widths is told apart. Then write `scripts/checks/test_template_parts.py` with the checks "Baseline intact", "Parity" for the full page, "Fallback" and "Closure" from the contract's table, reusing the render helper of `test_templates.py` and adding small fixtures for `gap` and `table` in `scripts/checks/fixtures/templates/`. The closure check takes every block instance in the sample, both examples and `fixtures/package/*.json`, every form included, and shows it in the contract's four places. Until parts exist, closure and page-from-parts cases fail for that reason and are marked as expected failures; baseline, full-page parity and fallback pass. Done when, with the marks off, the failing cases name the missing manifest and not an error in the test, and with them on the file passes. *Medium · claudework.*
- [x] T004 Add to the same file the checks "Needs", "Same rules", "Left-out styles", "Only what is used", "Safety" (parts of it already in `test_templates.py` are called, not copied), "Size", "Reference command" and "Drift". Prove each one catches its fault with a small wrong input inside the test: an undeclared helper, a selector that could match, a selector inside `:is()` with one entry on the page, an extra part, an unused need, a loop, a key registered twice; and that a right one passes: a local variable named like another part's function. Mark what needs real parts as expected failures, as in T003. Done when each wrong input fails its check and the file passes. *Hard · claudework. Depends on T003 (same file).*
- [x] T005 [P] Write the M6 comparison in `specs/008-artifact-first/evidence/visual_parity.mjs`, with its usage in the header: connects to the shared Chromium at `127.0.0.1:9223` and stops if it does not answer; modes, comparisons and result file as the plan's M6 says; no new package in the repository. Done when the baseline against itself gives zero differences in all modes and a page with one changed colour and one moved box is reported. *Medium · claudework.*

**Checkpoint**: the checks can tell a right split from a wrong one.

## Phase 3: User Story 1 - Lighter pages that look the same (P1)

**Goal**: pages are made from parts and look exactly as before.

**Independent test**: `quickstart.md` steps 1 to 6.

- [x] T006 [US1] Replace the dispatch with a registry inside today's files, moving no code between files: `src/templates/exports/shared-core.js`, `blocks-wave1.js`, `blocks-wave2.js`, `blocks-wave3.js`. Add `register(key, fn)`; each variant registers itself; `W1_CHARTS`, `_baseChart`, `_prevChartW3`, `_prevFlowW3` and the replaced `BLOCKS.chart`, `BLOCKS.flow` and `BLOCKS.tree` go away. An unknown chart kind, form or type still falls back, and a chart without a kind is still a bar chart. Update the assertions in `scripts/checks/test_templates.py` that look for `BLOCKS.<type>` text so that they look for the registered keys, and look blocks up by the contract's key rule. Rebuild the full pages and regenerate `.plugin-skills/`. Done when full-page parity, fallback, `test_templates.py`, `test_theme.py` and `test_build.py` pass. *Hard · claudework. Depends on T003.*
- [x] T007 [US1] Split the JavaScript into parts under `src/templates/exports/parts/` with `part.json` files, and teach `scripts/build_templates.py` to validate them, compute the manifest, write `templates/exports/parts/` and `templates/exports/shell/`, assemble a page for given data, and assemble the full pages from all parts. Field rules, from `data-model.md`: part `id` is "lowercase letters, digits and hyphens; unique"; "every key belongs to exactly one part"; `needs` has "no loops; a `block` never needs a `view`". Keep today's refusal to write through symbolic links, and remove only files the build itself made. Core holds what every page uses; other shared helpers go to `lib-` parts; copies are merged only when identical. Delete `shared-core.js`, the `blocks-*.js` files, `board-deck.js` and `tech-prd.js` once moved. Styles still come whole with core and the view parts. In `scripts/checks/test_templates.py`, point the read of `blocks-wave1.js` (round 16 phone scatter) at the new part and make the unsafe-sink check walk the part folders, failing when it finds no file. Add `build_templates.py --verify-page <page> --data <data.json> --view <name>`, which applies the contract's read-back. In `scripts/build_plugin.py`, leave `parts/` and `shell/` out of the skills for now; regenerate `.plugin-skills/`. Done when parity, closure, needs, drift and safety pass with their marks removed, `test_templates.py` and `test_build.py` pass, and the example's shared script sizes are recorded in the task's report beside the trial's 155 KB (board) and 172 KB (tech); more than a tenth above them needs a reason. *Hard · claudework. Depends on T004, T006.*
- [x] T008 [US1] Split `wave1.css`, `wave2.css`, `wave3.css`, `board-deck.css` and `tech-prd.css` into the parts' `shared.css`, `board.css` and `tech.css`, and delete the old files; take the block rules out of `shared.css`, which stays at its address with the tokens and core's shared styles. A block's rules for phones, print and dark mode stay after its own base rules; tokens, resets, labels, the print and page frame and anything used by several blocks stay in core or a `lib-` part. Change no declaration; a rule shared by several blocks may be divided by selector among their parts. In `scripts/checks/test_theme.py` (the reads of `wave1.css` and `wave2.css`) and `scripts/checks/test_templates.py` (slices that expect rules of different blocks inside one at-rule, or in one order), look for the rule under its at-rule anywhere in the styles, keeping what each assertion protects. Regenerate `.plugin-skills/`. Done when "Same rules", "Left-out styles", "Only what is used", "Size" and the drift check pass with their marks removed, and `test_templates.py`, `test_theme.py` and `test_build.py` pass. *Hard · claudework. Depends on T007.*
- [x] T009 [US1] Run M6 (`specs/008-artifact-first/evidence/visual_parity.mjs`) after T006, and again after T008; write `evidence/m6-result.json` and `evidence/size.json` (each example and sample page, before and after) and keep one capture pair per view and mode. Every difference goes back to the task that caused it. Done when every page and mode shows zero differing styles, boxes and pixels. *Medium · coordinator (the shared browser and the one-heavy-job rule are in the coordinator's hands).*
- [x] T010 [US1] Rewrite `core/package.md` §7 steps 4 and 5 for assembly from parts, with the reference command, and update its Reads line, the sentence in §6 that names the data shape's place (now `references/templates/exports/shell/board-deck.html`), the sizes in §7, the template sentence in §13 item 3 (Drive mode), and "The plugin is complete" in `src/skills/package/SKILL.md`. Load `writing-for-agents` first. Keep the rules listed in the plan under "Runtime". Commit it together with T011, so the shipped instructions and files never disagree. Done when "Reference command" passes with its mark removed and a search of `core/` and `src/skills/` finds no instruction to copy a full page. *Medium · coordinator (runtime instructions, judged against many existing rules). Depends on T008 and the grader of T013.*
- [x] T011 [US1] Turn the filter of `scripts/build_plugin.py` around: ship `parts/` and `shell/`, and leave `templates/exports/board-deck.html` and `tech-prd.html` out, for `.plugin-skills/` and the archive alike. Change `scripts/checks/test_build.py` first: `test_each_skill_holds_core_and_templates` compares the two trees without the left-out files, and a new case fails while a skill ships a full page or lacks the manifest, a shell or a listed part. Regenerate `.plugin-skills/`. Done when `test_build.py` passes on a fresh build. *Medium · claudework. Same commit as T010.*
- [x] T012 [US1] Make the example's `exports/board-deck.html` and `tech-prd.html` in `examples/000-giu-chan-khach-cu/` again from parts with its unchanged `data.json`, then regenerate `.plugin-skills/` with `python3 scripts/build_plugin.py --skills`. Done when the example passes `package_check.py`, its `data.json` is unchanged, and the skills drift check passes. *Easy · claudework. Depends on T008, T010, T011.*
- [x] T013 [US1] Add the case `evals/package/views-from-parts/` (scaffold, prompt, and a script grader that runs `build_templates.py --verify-page` on both pages), run through `claude -p` with Bash as `evals/README.md` "Permission and shell cases" describes for `shell-title-stays-data`, because the plugin eval tool cannot grant a shell on this machine and then no page is built. Scaffold it with a previous set, so the run also shows that an older packaged idea is packaged again without migration. Write it after T007 and before T010, and confirm the grader fails on the example's present pages, which hold no part comments. After T012, run `python3 scripts/build_plugin.py` so the loaded plugin is the new one, then the case three times and `views-no-artifact` once for its closing message; record all in `evals/RESULTS.md`. Done when the case passes in at least two of three runs and any failure has been read. *Medium · claudework writes the grader; the coordinator runs the paid evals after Fio's yes.*

**Checkpoint**: User Story 1 works alone and can be released alone.

## Phase 4: Polish

- [x] T014 Add the `Changed` entry to `CHANGELOG.md` under Unreleased in user words (smaller pages, same look), and read `docs/`, `src/skills/help/` and `UPSTREAM.md` for any description of one large template; change what no longer holds. Leave the README pair, `assets/demos/layouts/` and `scripts/readme_gallery*` alone, and confirm the gallery script on `docs/readme-layout-gallery` still finds the full pages at their address. *Easy · coordinator.*
- [x] T015 Run `quickstart.md` steps 1 to 6 on the final head, M6 included, and record the results in `specs/008-artifact-first/evidence/README.md`. *Easy · coordinator.*
- [ ] T016 Reviews on the final head: code and security (data turned into keys, escaping, files written by the build), and UI from the M6 evidence. Settle findings, rerun the checks they touch. Push and pull request only with Fio's yes. *Medium · Codex reviews when it has quota; the coordinator settles.* Closed on the pull request, not here: a commit that ticks it would make the reviews stale.

## Dependencies and order

```text
T001 and T002 ─> T003 ─> T004 ─> T006 ─> M6 (T009) ─> T007 ─> T008 ─> M6 (T009)
T005 (any time before the first M6)
T007 ─> T013 grader
T008 and T013 grader ─> T010 with T011 (one commit) ─> T012 ─> T013 runs ─> T014 ─> T015 ─> T016
```

- One writer at a time in `src/templates/exports/` and `scripts/build_templates.py`: T006, T007 and T008 run in that order.
- Can run beside another task: T001 with T002; T005 with T003 or T004; the grader of T013 with T008.
- No test runs while a delegated run or a review is active; M6 and the evals never run together.

## Hand-off proposal

| To claudework (Opus 5.5, medium effort) | Kept by the coordinator |
|---|---|
| T002; T003 and T004 as one brief, tests only; T005; T006; T007; T008; T011 and T012 as one brief; the grader of T013 | T001 (rule text), T009 (browser), T010 (runtime instructions), the runs of T013 (paid), T014, T015, T016 |

T006, T007 and T008 are separate briefs: each ends in a commit that can be judged and undone alone, and the next brief starts only after the coordinator has accepted it. The writer of the checks (T003, T004) is a different run from the writer of the split, so the checks are not shaped to fit it.

## Implementation strategy

The increment is one user story, so it is also the smallest release. Stop points where the work is whole and the product unchanged: after Phase 2 (only checks added), after T006, and after T008 (the repository builds from parts while the plugin still ships full pages). All checks pass at each of them. T010 to T012 switch the plugin over.

## The rest of the backlog (03/12/2026)

Plans: [plan-2-working-page.md](plan-2-working-page.md), [plan-3-formats.md](plan-3-formats.md). "Not yet run" holds for every test and eval until T031.

**Template defects found in pull request 65** (after T012, so that parity with a48ee14 is proved at the last increment 1 commit)

- [x] T017 Tech view, slope table: its background has gaps when only some rows have their own source. Add a failing check, then fix the styles or the cell that is left out. Record in `evidence/README.md` that parity for this block ends here. *Easy · claudework.*
- [x] T018 Tech view, scatter and range tables: squeezed by the estimate label. Same steps. *Easy · claudework, same brief as T017.*
- [x] T019 Retire the affected part of the a48ee14 comparison as the plan's "Retirement" says: the two blocks in the tech view only, named in the test. *Easy · same brief.*

**Increment 2, the working page** (User Stories 2 and 5)

- [x] T020 [US2] `view-working` part, the two shells, `build` in the manifest, assembly of the page by `scripts/build_templates.py`, the fixture and the checks of the plan. *Hard · claudework. Depends on T008.*
- [x] T021 [US2] `core/working-page.md`, and its calls in `specify`, `router`, `ask-protocol`, `outcomes`, `workspace`, `drive-workspace`, `package`, `export-guidelines`, the entry skills and `templates/idea/coverage.md`. *Hard · coordinator (runtime instructions).*
- [x] T022 [US2] Amendments of increment 2, constitution 1.7.0. *Easy · coordinator.*
- [x] T023 [US2] [US5] Eval cases of increment 2 with their graders. *Medium · claudework.*
- [x] T024 [US2] Measure M4 and the publishing time with a private Artifact of the fictional page. *Easy · coordinator.*

**Increment 3, formats** (User Stories 3 and 4)

- [x] T025 [US3] [US4] Format round, PDF, Office files and adding a format later: `core/package.md`, `core/companions.md`, `src/skills/package`, and `package_check.py` for the new file names. *Hard · coordinator; the checker by claudework.*
- [x] T026 [US3] Print both example views, look at every page, and fix what is cut off or split. *Medium · coordinator.*
- [x] T027 [US4] Make and check one PowerPoint and one Word file from the fictional example with the skills this app has; record them in the contract. *Medium · coordinator.*
- [x] T028 [US3] [US4] Amendments of increment 3, constitution 1.8.0. *Easy · coordinator.*
- [x] T029 [US3] [US4] Eval cases of increment 3 with their graders. *Medium · claudework.*

**Close**

- [x] T030 Docs, `help`, `PRIVACY.md`, README pair and `CHANGELOG.md` [Unreleased]: this work, the Finolabs palette and company colour (pull request 66) and the waterfall `better` field (pull request 67). Merge `main` first. *Medium · coordinator.*
- [x] T031 One test pass on the final head: the modules covering the changed code and their consumers, one after another in one heavy-job turn; parity and size at the last increment 1 commit; M6; then the four paid runs of T013. *Coordinator.*
- [ ] T032 Reviews on the final head (T016's, for everything). *Codex when it has quota; the coordinator settles.* Closed on the pull request, not here: a commit that ticks it would make the reviews stale.
- [ ] T033 Report: commits, figures, tests, what is unmeasured, and the number of paid runs increments 2 and 3 need. *Coordinator.* Closed on the pull request, not here: a commit that ticks it would make the reviews stale.
