# Research: Token budget

Decisions behind [plan.md](plan.md). Each: decision, rationale, alternatives.

## R-01. How a module loads only part of itself

**Decision**: split by branch into files. The main file `core/<module>.md` keeps what every path needs; each branch goes to `core/<module>/<branch>.md`, reached by one pointer line in the main file that names the branch's trigger in the words the session sees ("When the user asks for slides, a document or a PRD before the idea is ready: `references/core/router/requests-for-outputs.md`").

**Rationale**: every host reads a file whole when told to load it (baseline, Method), so a file is the only unit of partial loading. `core/lenses/` already works this way and the build copies subfolders unchanged. writing-for-agents: inline what every branch needs, disclose what only some reach, and word the pointer by its trigger.

**Alternatives**: section-level reads by line offset (hosts differ, and an offset goes stale on every edit); one file per section regardless of branch (sprawl of pointers, and every-path rules would scatter).

## R-02. Which material is a branch

**Decision**: the branch list of FR-001, sized in findings F3. A section is a branch when some sessions never reach it. Readiness and "Close the run" are reached by most interview sessions but only at the end, so they still move: they load at the moment they are reached, which saves their words on every call before it.

**Rationale**: the saving is per model call, not per session (baseline, "Why loaded words cost more than once").

**Alternatives**: keep end-of-run sections inline (saves nothing on the calls before the end).

## R-03. Card selection without opening cards

**Decision**: the build generates a "Selection" table in `packs/framework-index.md` from each card's frontmatter and its "When to use" and "When not to use" lines: id, lens, fills, needs, instead_of, feeds, fed by with its passes, one line each on when to use and when not. Router "The loop" step 8 reads the rows of the round's categories, applies "Frameworks" rules 1–3 and 8 to them, chooses (judgement), and opens only the card it hands over. `scripts/checks/framework_map.py` already parses these links; a check fails when the table and the cards differ.

**Rationale**: selection needs 150–200 words of a 451–993-word card; F1 saves 4,000–6,000 words a round. Choosing stays the model's (FR-015).

**Alternatives**: a runtime command that filters cards (needs a shell, and the table covers the no-shell path anyway); hand-kept columns (drift).

## R-04. The reference command

**Decision**: `templates/workspace/vibebiz_ws.py`, Python 3.10 standard library, invoked `python3 -I <skill>/references/templates/workspace/vibebiz_ws.py <subcommand> <workspace>`, with subcommands `toc` (rebuild the table of contents), `status` (rows for `status` §4), `coverage <idea>` (count and body table from the frontmatter), `frontier <idea>` (askable codes from the prerequisite table). It prints a few lines of JSON or text and writes only the files its rule would write. Any failure prints one line and exits non-zero; the agent then follows the rule.

**Rationale**: Settled Decision 6; mirrors spec 009's `templates/exports/pack.py` (same language, same placement under `templates/`, so the build copies it into every skill and FR-014 holds). Python 3.10 is what Cowork's VM ships.

**Alternatives**: one command shared with 009's `pack.py` (couples two specs' release; can merge later); a script under `scripts/` (not shipped: the `package_check.py` defect in findings F4).

## R-05. Measuring and guarding the budgets

**Decision**: a dev-only manifest `scripts/checks/load_paths.json` declares, per skill and branch, the files the agent opens; `test_budgets.py` counts their words the way baseline.md does, compares them with the budgets of SC-001 to SC-006 and FR-021, and fails on any excess. A second check walks each `SKILL.md` and main module for "references/…" pointers and fails when the manifest's typical path omits a file a step loads unconditionally, so the manifest cannot hide a load.

**Rationale**: words are countable without a paid run; the guard keeps sediment out (US6).

**Alternatives**: measure tokens in every CI run (paid); trust the manifest alone (it could drift from the pointers).

## R-06. Proving no rule is lost

**Decision**: `rule-trace.md` lists every rule-bearing line removed, moved, merged or replaced, with its disposition, new place or reason, and covering suite or check. `test_rule_trace.py` diffs the guidance tree against the baseline commit `9b6c009` and fails on a removed non-blank line that is neither found again in the new tree (moved) nor listed in the trace.

**Rationale**: FR-016, SC-007; makes the trace checkable instead of a promise.

**Alternatives**: review by reading (does not scale to ≈ 66,000 words).

## R-07. Quality per cut

**Decision**: every task names the suites that cover the files it touches, from this map, and runs them before it is accepted; all suites run before merge.

| Files touched | Suites |
|---|---|
| any `SKILL.md` description | 1 routing |
| `ask-protocol`, `clarify`, `specify` | 2 question protocol, 4 vague terms, 8 simulated sessions |
| `router`, lenses, framework index, cards | 2, 8, 10 frameworks |
| `anti-sycophancy` | 3 anti-sycophancy |
| `writing-rules` | 4, 9 help |
| `workspace`, `drive-workspace`, `status`, the reference command | 7 table of contents, fake-drive cases |
| `outcomes`, `continue` | 7, outcomes cases |
| `working-page` | working-page cases (with 2 and 7) |
| `constitution` | ground-rules cases |
| `help`, docs index | 9 help |
| `package` §1–§5, §10, §12, §13, `plan`, `checklist`, `analyze` | 5 Spec Kit compatibility, 6 package check |

SC-008a's strategic checks run on suites 2, 3, 8 and 10. Suite runs that cost money are batched per user story and run with Fio's yes; the code checks run per task.

**Rationale**: SC-008 "checked per cut" without running every paid suite on every edit.

**Alternatives**: all suites per edit (cost); suites only at the end (a regression could hide behind later cuts).

## R-08. The docs question index

**Decision**: the build generates `docs/questions.md` from the docs' headings: one line per question or section, in the docs' language, with its page and heading. `help` §4 reads it, opens the one page section it cites, and answers. `test_docs_map.py` extends to check the index against the headings.

**Rationale**: `help` reads up to 5,453 words for one answer today (F3d); the hard-coded FAQ titles in `help`:71 are a stale cache (S12).

**Alternatives**: splitting each docs page into one file per question (changes the shipped docs users browse); keeping the titles inline (stale).
