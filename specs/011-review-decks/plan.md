# Implementation Plan: Review ideas and reader-first board decks

**Branch**: `011-review-decks` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)

**Input**: `specs/011-review-decks/spec.md`, approved 2026-12-15, with settled decision 5 added the same day

## Summary

vibebiz learns a second kind of idea, the review, with its own questions and slides. The board deck becomes the product of packaging, and the document for a tech team becomes one form the user may add. Every board deck is written for its reader, and figures carry a status that is true.

The approach keeps the fifteen categories, the router loop, the block parts and the nine layouts. The kind changes what a category asks and which role a slide plays ([research.md](research.md)).

## Technical Context

**Language/Version**: Markdown guidance; plain JavaScript template parts; Python 3.10 standard library
**Primary Dependencies**: none added
**Storage**: the user's workspace; new fields are optional ([data-model.md](data-model.md))
**Testing**: `scripts/checks/test_*.py` through the heavy-job lock; renders in the shared Chromium; a small eval set
**Target Platform**: Claude Cowork, Claude Code, Codex and Antigravity
**Project Type**: skills-only agent plugin
**Performance Goals**: word budgets of spec 010 unchanged
**Constraints**: no required script (Principle V); words left: `idea` 698, `continue` 581, `package` 711, skill files 12, descriptions 43
**Scale/Scope**: one new core module, two views, one check script, about 230 mentions of a tech team to review in `core/`, the skills and the docs, plus the template texts

## Constitution Check

| Principle | Check | Status |
| --- | --- | --- |
| I. Guided Interview | Cards still lead a review's questions; the approver's questions make the outcome explicit | pass |
| II. Non-Technical User First | One question fewer by default; no tech words unless chosen | pass |
| III. Spec Kit Compatibility | `exports/spec.md` and its headings stay | pass |
| IV. Evidence Over Agreement | A false review state is refused and projections are named. The label rule and the two-label wording change | **needs amendment** |
| V. Self-Contained Runtime | New checks live in the optional script; the no-shell path keeps the rules as instructions | pass |
| VI. Eval-Proven Behavior | Three evals before release | pass |
| VII. Clean Repository | Fictional fixtures; nothing from the session behind the spec | pass |
| VIII. Docs Ship With Behavior | Stage 5 | pass |
| Runtime constraints | They describe the tech view as a standing export | **needs amendment** |

### Amendment proposed (constitution 1.8.1 to 1.9.0, waiting for Fio)

Principle IV, two bullets:

> - Every number in a spec or export MUST carry its source, period and a label: measured, confirmed by the user, assumed or projected. A projection MUST name its basis. A missing baseline MUST become a measurement plan, never an invented figure.
> - When the package includes the tech view, estimates MUST carry "not tech-reviewed" until the tech review is recorded. Without it, no output mentions a tech review, and the sources page MUST name every assumed or projected figure. No record or output may claim a review that did not happen.

Runtime and Distribution Constraints, the sentence on exports:

> The board view is the default export, to an Artifact, the host's preview or Google Slides. The tech view is made only when the user chooses it, to an Artifact, the host's preview or Google Docs. The `spec.md` snapshot is kept with every export.

`CLAUDE.md` follows in the same change: the opening paragraph ("packages it as a PRD for the board and for the internal tech team") and the rule labelling estimates "not tech-reviewed".

## Project Structure

### Documentation (this feature)

```text
specs/011-review-decks/
├── spec.md, plan.md, research.md, data-model.md, quickstart.md
├── contracts/review-deck.md, contracts/package-forms.md
├── checklists/requirements.md
└── tasks.md            (speckit-tasks)
```

### Source Code (repository root)

```text
core/review.md                          new: the review's questions, slides and closed categories
core/specify.md, core/router.md         kind at intake; approver question in round 1; pointers
core/router/budget.md                   recommendation when only an outside answer is missing
core/router/feedback-on-outputs.md      corrections of order, wording and dropped slides
core/package.md, package-branches.md    forms of package; order; verify before publishing
core/export-guidelines.md               figure labels; framework credits; reader rules
core/writing-rules.md                   the reader rule; when a tech team is named
core/plan.md, checklist.md, analyze.md, outcomes/, working-page.md, workspace/
templates/idea/, templates/workspace/   optional fields; idea list
src/skills/*/SKILL.md                   descriptions and wording, within budget
src/templates/exports/pack.py, parts/view-board, parts/core, parts/view-working
scripts/checks/package_check.py and its tests, fixtures/package/
docs/, README.md, README.vi.md, examples/, evals/
```

**Structure Decision**: existing layout; one new module.

## Stages

One branch and one pull request. Each stage leaves the branch working.

| Stage | Content | Stories | Done when |
|---|---|---|---|
| 1 | Forms of package: the choice, the check, both views, labels, word sweep | US4, US5 | quickstart 1, 2 and the refusals for `false-review` and `bad-projection` |
| 2 | Every board deck: reader rule, record ids, framework credits, owners | US3 | refusal for `record-id-on-slide`; both fixtures read by eye |
| 3 | Review deck: roles, order, cover, approver questions | US2 | quickstart 3, 5 and the remaining refusals |
| 4 | Interview: kind, `core/review.md`, round 1, budget offer, inferred figures; corrections and `--verify` | US1, US6, US7 | budgets hold; refusal for `page-edited` |
| 5 | Docs, `help`, README pair, fictional review example, constitution and `CLAUDE.md` text, evals | all | quickstart 6 to 8 |

Stage 1 comes first because every later stage reads its labels and its data shape.

## Risks

- **Word budgets**: 12 words are left across the skill files. Stage 1 removes tech wording first, which frees words for the kind.
- **The word sweep touches many files**: the allowed places are listed once in `contracts/package-forms.md` and checked, so the sweep cannot drift back.
- **Build decks lose the visible "not tech-reviewed" label by default**: intended by settled decisions 3 and 5. The sources page names those figures instead.

## Version

Compatible, additive workspace fields. The default package changes, so the release is proposed as MINOR (0.2.0); Fio decides when it is cut.

## Complexity Tracking

No exception beyond the amendment above.
