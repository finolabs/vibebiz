# Contract: branch references

## Place and name

`core/<module>/<branch>.md`, lower-case kebab names, one branch per file. The build copies them to every skill's `references/core/<module>/`. Planned files (findings F3, S):

| Module | Branch files |
|---|---|
| `router` | `contradictions`, `findings-from-analyze`, `changes-from-the-board`, `feedback-on-outputs`, `two-ideas-in-one`, `requests-for-outputs`, `readiness`, `close-the-run`, `card-revisit` (rule 9 and a card asked by name) |
| `ask-protocol` | `question-tool-by-host`, `plain-text-round`, `all-skipped`, `nobody-to-answer` |
| `workspace` | `storage-drive-or-none`, `table-of-contents` (the rule without a shell), `pick-an-idea`, `first-use` |
| `working-page` | `first-page`, `page-questions` |
| `anti-sycophancy` | `dismissed-risk` |
| `outcomes` | `board`, `tech-review` |
| `writing-rules` | `other-languages` |
| `package` | `drive-mode` (§13) |
| `constitution` skill | `okrs`, `colour-answer` (in the skill's own folder, since only `constitution` reads them) |
| `help` skill | `app-and-setup`, `example` |

Worked examples go to `core/examples/<module>.md`, opened only when the agent needs a model of the wording.

## Pointer wording

One line in the main file, in the place the branch would start:

> **When** \<trigger in the words the session sees\>: follow `references/core/<module>/<branch>.md`.

The trigger names the event (the user's request, a status, a host capability), never the file's topic alone. The branch file starts with the same trigger, then its rules whole, then its "Done when".

## Rules

1. A rule lives in one file. The main file never restates a branch's rules.
2. A judgement branch moves whole; its content changes only by de-duplication (FR-015).
3. Every move is a `moved` row in `rule-trace.md`.
