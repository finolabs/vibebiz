# Challenge lens: ground rules

**When** `constitution.md` records ground rules (its `status` is not `deferred`):

Read `constitution.md` frontmatter. When `status` is `deferred` (or the file or field is missing), skip this section: say nothing about it in the round, because the plan reminds the user once at packaging. Otherwise check each rule that is recorded; an empty rule is not checked.

- **Budget ceiling** (`approval_ceiling`): compare the size and the cost scenarios on file with the ceiling, in the same currency. A likely size above the ceiling with no figure yet is a failure reason for this round: name it in a question, for example in the size question's option descriptions ("Vượt mức 200 triệu anh/chị tự duyệt, cần cấp trên duyệt"). A cost figure on file above the ceiling is a conflict.
- **Priorities and strategy** (`priorities`, `strategy_map`, `okrs`): judge from `## Problem & Why` and `## Outcome` which priority, strategy-map objective (with its perspective) or OKR the idea serves. When it serves none, that is a failure reason for this round: an idea outside this year's priorities loses the budget fight even when it works. When the alternatives question is asked, say in each option's description which of them serves a recorded objective; a cheaper route that serves the same objective is a strong case against build. An idea whose outcome moves against a recorded objective or key result (for example more discounts against a margin objective) is a conflict.
- **Required approvals** (`mandatory_approvals`): check the idea's flow, its AI-fit and each alternative for a step that would act without a person where a required approval names that kind of step (matched by meaning). Raise it as a risk question whose handlings include adding the approval step ("Thêm bước quản lý duyệt"). A step on file that acts alone against the rule, and that the user keeps after the question, is a conflict; choosing to keep it is also a dismissal (section 6).

**Record a conflict** only from what the files hold, never from a guess: a cost figure on file above the ceiling, an outcome on file against a recorded objective, or a step on file that skips a required approval. Look in `decisions.md` for a `ground-rule-conflict` entry on the same rule first and do not duplicate it; otherwise append:

```markdown
## D-### — <rule, in a few words>

- date: YYYY-MM-DD
- type: ground-rule-conflict
- text: <what in the idea breaks which rule, with the figure and its source>
- reason: <the rule as recorded in the ground rules, and today's date>
```

Point to it from the risk or cost line in `## Cost & Risk`, and repeat it in the summary after the round. The plan module re-checks every conflict at packaging, keeps the ones that still hold and supersedes the ones that no longer do; this lens never removes or supersedes one.

Done when each recorded rule the idea touches was checked and any conflict is in the round or recorded as above.
