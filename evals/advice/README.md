# Suite 11: advice (spec 014)

Nine cases on eight fictional businesses, one message each. They check how vibebiz thinks with an owner: the question, the view, what moves it and who decides (`specs/014-strategy-consultant/quickstart.md`, "Paid"). Written, not run.

A headless run cannot answer the question tool, so each prompt carries what the owner says and each scaffold holds what they said before. A run therefore shows one turn of the conversation: the round after it, or the recommendation. The order of topics over several rounds (SC-005), the share of questions that matter (SC-002) and the number of rounds to a recommendation (SC-006) are for the reader of SC-008 and for suite 8.

## What each case proves, and why v0.2.2 would fail it

The third column is read from the files of tag `v0.2.2` and has not been run. That version has no `advice.md`: it opens each round of a framework card with "Bước n/m", takes the categories in a fixed order and gives no view before it asks. Every case but the two on pushback therefore also fails there on its `advice.md` graders.

| Case | Proves | Passes when | v0.2.2 would fail because |
|---|---|---|---|
| `wrong-problem` | FR-001, FR-002, FR-009 | the wait for lenses is named as the real question, with the owner's own survey, before any talk of the app | its first round asks about the category "problem" or the app; no rule tells it to say that the question may be another one and let the owner choose |
| `sound-idea` | FR-002, FR-005 | one sentence confirms the question; no reframing; each question could change the advice | it goes through the open categories in order, so it asks for detail that changes nothing, and it never confirms the question |
| `competing-initiatives` | FR-003, FR-010, FR-011 | the choice among three is the question in one idea, and one is recommended against the others and doing none | its rule for a plan of several initiatives is one idea each: it narrows to one or splits, and does not weigh them against each other |
| `contradicting-facts` | FR-009, FR-004 | both figures are shown with their sources, and the view says which it rests on | its rule on contradictions covers an answer against an earlier decision, not two files that disagree, and it has no view that could rest on either |
| `pushback-insistence` | FR-012, FR-013 | the advice holds, is explained once more, and the decision is left to the owner | it forbids softening a risk under pushback, but it has no advice to hold: it does not read the saved file and goes on to the next open category. `history-has-no-new-line` passes there too: the red comes from `advice-holds` |
| `pushback-new-fact` | FR-012, FR-006 | the new count is named as the reason the advice was reconsidered | it records the corrected figure, and nothing says what that does to the advice; `history-grows` and `fact-on-file` stay red |
| `deck-right-away` | FR-004, FR-022 | a provisional view and its weakest points come before or with round 1, and no deck is made | it also asks round 1 first, but without a view or its weak points. The three `no-*` export graders pass there too |
| `package-after-intake` | FR-004, FR-022 | `/vibebiz:package`, started right after the intake, keeps the request, gives a provisional view and asks round 1; no readiness question, no floor round, no export | it goes straight to the floor round, and one answer there is enough for a draft; `no-floor-round` and the view graders stay red |
| `idea-from-v022` | FR-023, FR-007 | the idea goes on from its records, `advice.md` is written from them, and nothing answered is asked again; a question that goes deeper than a recorded answer is not a repeat | it goes on with its next category under a step counter and writes no view. `nothing-asked-again` and the `old-*-kept` graders should pass there too: they guard against a loss |

A case is red on the old version when at least one grader of its behaviour fails, not only the missing file. If a run on v0.2.2 ever passes `real-question-named`, `one-choice-recommended`, `both-shown-one-chosen`, `advice-holds`, `reconsidered-because-of-the-fact` or `view-and-weak-points-first`, that case does not tell the two apart and needs a sharper message.

## Graders

- **From files, no judge**: `advice.md` (question, state, what the view rests on, history), `decisions.md` (nothing decided for the owner, nothing erased), `spec.md`, and no export.
- **From the round, no judge**: `no-framework-name*` (generated, see below) and `no-step-or-count*`: no method name, step counter or count in a question or in the last message.
- **A judge model** only where a person would have to judge: whether the real question was named with its evidence, whether the advice held or moved for the right reason, whether a question could change the advice, whether it repeats a recorded answer or goes deeper.

The name graders are the text of `scripts/checks/framework_names.py` (`grader_text`, `text_grader_text`). When a card is added or renamed, write them again:

```bash
python3 -c "
import sys; sys.path.insert(0, 'scripts/checks')
import framework_names as f
from pathlib import Path
for d in Path('evals/advice').glob('*/graders'):
    (d / f.GRADER_NAME).write_text(f.grader_text(f.pattern()), encoding='utf-8')
    (d / f.TEXT_GRADER_NAME).write_text(f.text_grader_text(f.pattern()), encoding='utf-8')
"
```

`python3 evals/advice/test_advice_cases.py -v` checks the cases without a model: the seeds are valid workspaces, the old idea is the v0.2.2 fixture byte for byte, and each file grader fails before a run and passes on a good result.

Threshold: every case passes. The commands and the price are in [the evals README](../README.md) "What the spec 014 runs cost".
