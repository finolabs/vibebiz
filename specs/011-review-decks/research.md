# Research: Review ideas and reader-first board decks

Read on 2026-12-15 at `77e78508`.

## R1. How a review uses the fifteen categories

- **Decision**: keep categories A to O and the router loop. The kind changes what each category asks and which ones are closed at intake.
- **Rationale**: readiness, coverage, the idea list and the checks all count these categories. A second taxonomy would double them.
- **Alternatives**: a separate category set (two routers to maintain); a free-form interview (loses the challenge and evidence rules).

| Code | In a review |
|---|---|
| A | why the review is wanted now, and the approver's questions |
| B | who decides, who reads it, who is affected |
| C | period, comparisons, results against them, how the return is worked out |
| D | stop, keep, change or replace the arrangement |
| E | what was delivered, and the plan for the next period |
| K | what went wrong, and the risks of going on |
| L | who and what changes in the next period |
| M | total investment, return, cost of the next period |
| N | terms, as today |
| O | signals for looking at the arrangement again |
| F, G, H, I, J | `deferred` at intake with the reason "not part of a review"; opened when the user raises one |

## R2. Where the review guidance lives

- **Decision**: one module, `core/review.md`, loaded only when the kind is `review`. The always-loaded modules get a pointer each.
- **Rationale**: words left under each budget are `idea` 698, `continue` 581, `package` 711, skill files 12, descriptions 43 (measured today).
- **Consequence**: the skill descriptions and `SKILL.md` bodies change by replacement, not addition.

## R3. Slide order

- **Decision**: `n` names a slide's role, 1 to 9, per kind. An optional `board.order` gives the order shown and leaves out the rest. Only a review may carry it.
- **Rationale**: the category-to-slide check, the framework map and the fixed layouts work by role and stay as they are.
- **Alternatives**: renumbering content, which the first real use did by hand and which made labels disagree with slides.

## R4. The tech document as a choice

- **Finding**: the pack command always writes both pages (`pack.py` `VIEWS`), the check always requires `tech` and its ten sections, and the format round asks two questions, one per view. Words about a tech team occur about 114 times in `core/`, 25 in `src/skills/`, 71 in the export templates and 94 in `docs/`.
- **Decision**: record the user's choice as `tech_view` in `coverage.md`. In the export, no choice means no `tech` key at all, and the page, its check, its link and every label about tech review go with it.
- **Rationale**: one recorded choice drives everything. The tech-review record itself is never touched, so choosing the document later restores the true state.
- **Sweep**: each mention is kept where it explains the choice, moved behind the choice, or reworded. A check lists the allowed places (contract `package-forms.md`).

## R5. False review state

- **Finding**: the template prints what the record says. The agent wrote `estimate_status: tech-reviewed` because the only other value was "not reviewed". No check compares the value with a `tech-review` entry in `decisions.md`.
- **Decision**: derive the exported state. Off: `not-applicable`. On: the recorded value, and `tech-reviewed` fails the check without a `tech-review` entry.

## R6. Kinds of figure

- **Decision**: two more labels beside `measured` and `assumed`: `confirmed` (the user vouches for it) and `projected` (with a `basis`).
- **Rationale**: "everything here is verified" is a real answer the product could not record truthfully.
- **Consequence**: the constitution names "a measured or assumed label"; see the amendment in `plan.md`.

## R7. Detecting an edited page

- **Decision**: `pack.py --verify` assembles the pages again from `data.json` and compares them with the files. It runs last, before publishing.
- **Rationale**: assembly is already repeatable and read back in full. No stored signature is needed.
- **Limit**: it holds within one run and one plugin version. Without a shell the rule stays an instruction.

## R8. Frameworks for a review

- **Decision**: use the cards that ship. A: five-whys, fishbone, issue-tree. C: driver-tree, leading-lagging, smart. D: cost-of-inaction, build-buy-partner-roi. K: pre-mortem, assumption-map. L: raci, adkar. M: tco, npv. O: smart, okr.
- **Missing**: an after-action review card (what was meant, what happened, why, what next) would suit slide 5. It is left out: five-whys on the gap against the comparison covers the question. Add it when a real review shows the need.

## R9. Pause recommendation

- **Finding**: `core/router/budget.md` recommends "Tạm dừng" whenever only someone else's answer is missing. That is written guidance, not an agent slip.
- **Decision**: recommend "Xuất bản nháp" there, or packaging when the idea is ready with open questions.

## R10. Withdrawn finding

The 40-character limit on figure names is stated in `core/package.md` §6 rule 9. No change is planned for it.
