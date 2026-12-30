# Implementation Plan: A senior strategy consultant at the owner's side

**Branch**: `014-strategy-consultant` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)

## Summary

vibebiz stops choosing its next question from a table of 15 categories. It keeps a **current view** of the owner's decision, asks what could change that view, and ends with one recommendation. The view lives in one new optional file per idea, `advice.md`. The 15 categories move to a self-check that runs before packaging. The framework cards stay as knowledge and lose every rule that forced them. The old loop is removed, not kept beside the new one.

## Technical Context

- **What changes**: mostly instructions (`core/`, two entry skills), then the checks that enforce the old rules. Python 3.10 standard library for checks. No new dependency, no new skill, no new command.
- **Size today**: `core/router.md` has 4,827 words, about two thirds of them on depth, the category order, the ranking and the cards. The load ceilings are nearly used up: `idea` 19,374 of 19,500 words, `package` 24,889 of 25,000. The new text has to fit in what the old text frees; no ceiling is raised.
- **What enforces the old rules**: the category table read by `build_indexes.py`, the `frontier` command, the signpost rule, the card trace in the package check, the persona scorer and 79 of the 245 eval cases.
- **Testing**: `unittest` in `scripts/checks/` for structure. Advice quality needs model runs, which cost money.
- **Constraint**: many people already have ideas in progress. Their files open and continue as they are.

## Constitution Check

Checked against 1.11.0, then against the proposed 2.0.0 ([amendments.md](amendments.md)).

| Principle | Result |
|---|---|
| I Guided Interview, Not Theory | **Fails on 1.11.0 by design.** Passes on the proposed 2.0.0. No implementation starts before Fio approves that wording. |
| II Non-Technical User First | Pass. Question tool, plain words, saving each round, budget and floor round stay. |
| III Spec Kit compatibility | Pass. `exports/spec.md` keeps its headings; a gap shows as not yet clarified. |
| IV Evidence over agreement | Pass with the approved wording for doing nothing and fixing the process. Stronger: the view may move only on evidence. |
| V Self-contained runtime | Pass. `advice.md` is plain text written with file tools. |
| VI Eval-proven behaviour | Structure: each change starts from a failing free check. Advice quality: the new cases must run once before the merge, which **needs Fio's word because it costs money**. Until then this row is open. |
| VII Clean repository | Pass. Cases and examples are fictional. |
| VIII Docs ship with behaviour | Pass. Same pull request. |

Checked again after the design: the two open points above remain, and both are stops for Fio.

## Design

Reasons and rejected options are in [research.md](research.md), the new file in [data-model.md](data-model.md), and how a conversation must read in [contracts/conversation.md](contracts/conversation.md).

1. **`core/advise.md`, new: how the consultant thinks.** Framing, the current view, choosing what to ask, the recommendation, pushback and disagreement. It holds the seven points of "What good advice is" as the test for each message.
2. **`core/router.md`, cut to the session's mechanics.** Re-read, resolve contradictions, look facts up, ask, save, budget, requests for outputs, close. The sections on depth, category order, ranking, who fills what and frameworks go.
3. **`core/self-check.md`, new: the 15 categories.** What each needs, for a new initiative and for something already running, and the three results: settled, not relevant with a reason, open with an owner. Packaging reads this file instead of two router sections. It also decides which gaps go back to the owner.
4. **The four lenses become know-how.** Finding the root cause, stating the cost, weighing doing nothing, imagining the failure, designing a pilot all stay. Category ownership, status rules and card hand-offs go. The consultant opens the one the current question needs.
5. **Cards**: open one when it helps, combine or adapt, or use none. The index loses the "one card per category" columns that nothing reads any more. When a method shapes the content, one line says which records it rests on; the package check reads that line.
6. **Several initiatives, or something already running**, are kinds of question, not flows. The initiatives become the options being weighed. Two unrelated problems are still split.
7. **Crisis and uncertainty** stay as judgement: a crisis is handled first, and a result nobody can know in advance leads to a small test. The four depth levels no longer decide how many questions are asked.
8. **The deck follows the argument.** Its nine parts hold facts, not a look. A review can already reorder them or leave one out with a reason; every deck now can. The decision asked for comes first, and the options and risks are always shown ([data-model.md](data-model.md)).
9. **Details for the builders** (data, connected systems, operating needs, exceptions, terms) are asked after the owner chooses the requirements document. The deck does not wait.
10. **What the owner sees** on the working page and in `status` starts with the current view and the next step. The count "9/15" no longer appears as progress.

## Project Structure

```text
specs/014-strategy-consultant/
├── spec.md  plan.md  research.md  data-model.md  amendments.md  quickstart.md  tasks.md (next)
├── contracts/conversation.md
└── checklists/requirements.md

core/advise.md, core/self-check.md               # new
core/router.md, core/router/*.md                 # cut; card-revisit and missing-lens go
core/lenses/*.md, clarify.md, specify.md         # know-how, no category ownership
core/plan.md, package.md, checklist.md, analyze.md, review.md, export-guidelines.md,
core/working-page.md, ask-protocol.md, outcomes/*.md
src/skills/idea, src/skills/continue, src/skills/status
packs/framework-index.md, packs/frameworks/*.md  # rules on use; the knowledge stays
templates/idea/                                  # advice.md new; coverage.md comments
templates/workspace/vibebiz_ws.py                # `frontier` command and its table go
scripts/checks/, scripts/build_indexes.py, src/templates/exports/pack.py
evals/advice/ (new), evals/frameworks/, evals/routing/, evals/lenses/, evals/persona/
examples/000-*/, README pair, docs/, assets/diagrams/, CHANGELOG.md
CLAUDE.md, .specify/memory/constitution.md       # only the approved wording
```

## How the work is run

Path: Spec Kit tasks, depth DEEP (it replaces the core behaviour and amends the constitution). One pull request.

| Stage | Work | Done when |
|---|---|---|
| 1. Rules | Approved wording in the constitution and `CLAUDE.md`; failing free checks for the new structure | The new checks fail for the right reason |
| 2. Core | `advise.md`, `self-check.md`, the cut router, lenses, `advice.md` template, `idea` and `continue` | Free checks pass; load stays under today's ceilings; no instruction still requires a card or a category order |
| 3. Packaging | Self-check, late builder questions, deck order, method line in the package check | Both example decks still build; an idea from v0.2.2 still packages |
| 4. Proof and docs | New cases, retired cases, worked example, README pair, docs, help, diagrams | Reviews done; the paid case run done if Fio says so |

- **Who**: this session writes `core/` prose, the approved rules and docs. Code, checks and the example's pages go to another agent. Reviews go to a different agent family: code and security once, one re-review at most.
- **Stops for Fio**: the amendment wording, now; the paid case run, with its price, before the merge; the merge; any release.
- **Release order**: spec 013 is merged and unreleased. Releasing it first keeps the two changes apart for people who upgrade. Fio decides.

## Risks

| Risk | What guards against it |
|---|---|
| Without the form, vibebiz starts work too early again, the fault spec 006 fixed | The result and one way it could fail are still in round 1, the floor round stays, and a case tests "làm luôn" |
| A confident view built on nothing | Every view lists what it rests on. A view with only beliefs says so, and no figure appears without a source |
| Sticking to its first idea | The view names what would change it; two cases test pushback with and without a new fact |
| Weaker models drift without steps | `contracts/conversation.md` fixes the few things every round must have. The case run covers Claude and Codex |
| Something the board needs is missed | The self-check still covers all 15 categories |

## Complexity Tracking

| Exception | Reason |
|---|---|
| Principle I of 1.11.0 is contradicted | It is the subject of this spec. The plan proposes its replacement and waits for approval. |
