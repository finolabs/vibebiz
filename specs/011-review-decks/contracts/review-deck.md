# Contract: the review deck

## Roles and default order

| n | Slide | Categories |
|---|---|---|
| 1 | What was delivered in the period | E |
| 2 | Business result against the comparison | C |
| 3 | Total investment, and the same work under another arrangement | M, D |
| 4 | Return, with how it is worked out | M, C |
| 5 | What worked, what did not, and why | A, K |
| 6 | Plan for the next period | E, L |
| 7 | Cost of the next period against this one | M |
| 8 | Signals for looking at it again | O, K |
| 9 | Proposal: what to approve, how much, by when, against the alternatives | D, M |
| appendix | Assumptions, open questions, frameworks used, what vibebiz weighed | all |

The cover shows the title, the period and the version. The sources page follows the appendix. A build deck keeps its cover with the decision; its order follows its argument (spec 014 `data-model.md`).

## Checks on the pack

| Code | Stops when |
|---|---|
| `bad-kind` | the kind is neither `build` nor `review` |
| `bad-order` | a role is repeated or unknown, is neither shown nor left out with a reason, a part every deck shows is left out, or a build deck's order does not start with the decision |
| `unanswered-question` | a recorded approver question has no slide and no open question |
| `record-id-on-slide` | text on slides 1 to 9 shows `D-`, `A-`, `Q-`, `AQ-`, `N-`, `FR-` or `SC-` followed by digits, outside a figure token |
| `false-review` | the state is `tech-reviewed` with no `tech-review` decision on file |
| `bad-projection` | a projected figure has no basis, or another label has one |
| `page-edited` | a page differs from what its data produces (`--verify`) |

Remarks about the reader cannot be found by code. They belong to the writing rules and to packaging's last look.
