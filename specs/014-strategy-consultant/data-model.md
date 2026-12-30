# Data model: spec 014

## New: `advice.md` in the idea folder (optional)

Written after every round by file tools. Prose in the idea's language, headings in English like the other idea files. An idea without it is valid: `continue` writes it from the files on the first run.

```markdown
# Advice: <idea title>

## Question
<the decision the owner faces, one sentence>
- framed by: owner | vibebiz, agreed by the owner <date>
- was: <the owner's first question, only when it changed>

## View
<the answer vibebiz now favours, one or two sentences>
- state: provisional | recommended
- how sure: low | medium | high, because <reason>
- rests on: <one line each, ending with its record: D-###, A-###, a file, or "general knowledge">
- would change it: <one line each>

## Find out next
- <open point> | <what a different answer would change> | <owner or person who knows>

## Recommendation
<only when state is recommended: the choice, why it beats each other option, what is given up, the main risk>
- owner's decision: <D-###> follows | differs, because <vibebiz's reason>

## History
- <date>: <old view> → <new view>, because <the fact, with its record>
```

Rules:

1. A figure stands here only with its source, period and label, or as the id of a record that has them.
2. `general knowledge` may support a view, never a figure.
3. `how sure` is `low` while nothing but beliefs and general knowledge supports the view.
4. `History` gains a line only when the question, the favoured answer or the recommendation changes. Lines are never edited.
5. Nothing in this file is copied into an output as vibebiz's disagreement. The deck argues from the owner's decision in `decisions.md`.
6. The file is vibebiz's own only when the idea's `coverage.md` holds `advice_file: vibebiz`, written in the step that creates the file, and the file still has its own layout: first line `# Advice:` and the five sections above. The layout alone proves nothing: a file without the key is never changed. A key whose file is missing or has another layout is taken out, and a file found there stays unchanged. The view then stays in the chat (home: `core/advise.md` §7).
7. In Drive a complete permission check immediately before every write must show that nobody but the owner can open its folder, any folder above it or, when it is replaced, the file itself; an earlier check in the run never counts. Otherwise the view stays in the chat, with no question and nothing stored (home: `core/drive-workspace.md` §2 step 5).
8. The working page shows the view only while the file is in use and only the owner can open the page (home: `core/working-page.md` §3). When the owner asks to share that page, vibebiz first says that readers will see its view and offers to send the version without it; a page without the view is held as it is (`paused`) before the sharing instructions (home: `core/working-page/page-questions.md`).

## Read from the files: is Round 1 closed, has the owner decided

| Question | Answer |
|---|---|
| Round 1 closed | Clarifications holds an interview question, answered or skipped, that is not the opening intake, the ground rules, a floor question or housekeeping (home: `core/ask-protocol.md` §7 item 1) |
| Owner decided | an `answer` or later decision on the option in `decisions.md`, the option marked chosen in `## Alternatives` of an earlier version, or `owner's decision` in `advice.md` (home: `core/advise.md` §4) |
| Decision still counts | no fact recorded after it materially changed the recommendation |

## Changed use of existing fields (`coverage.md`)

| Field | Before | Now |
|---|---|---|
| category `status` | set by the module that owns the category | set from what is on file; judged at the self-check |
| category `reason` | the user's reason for deferring | also "không ảnh hưởng quyết định này: …" ("does not bear on this decision: …"), written by vibebiz |
| `frameworks` | cards with an answered question | methods that shaped this content |
| `framework_reasons` | why the card was chosen | the records the method's result rests on: each states a fact, an answer or a marked assumption; an empty record, an open question or an approver's question alone is not evidence, and a resolved question counts only through the decision it names, which must be an entry of `decisions.md` that holds an answer |
| `prerequisites`, `filled_by`, `cynefin` | drive the interview | kept for older versions; `cynefin` is still written |
| `deck` | reviews only | every idea: the order and the parts left out that the owner asked for. An order vibebiz chose itself stands in `data.json` only |
| `status: ready` | categories settled | the owner decided on a recommendation that has not materially changed since, and the self-check left no gap for them; the router alone writes it |

One optional field is added, `advice_file: vibebiz` (rule 6 above). v0.2.2 reads a `coverage.md` that holds it and keeps it. No field is renamed or removed, and no status value is new.

## `data.json`

`board.order` and `board.left_out` are allowed for every kind. The parts keep their numbers, which name what a part holds, not its place. An idea with no `order` keeps today's order. A deck that leaves a part out writes both fields; together they hold all nine parts.

| Kind | Comes first when `order` is written | Never left out |
|---|---|---|
| new initiative | 1, the decision asked for | 1, 4 (options), 8 (risks), appendix |
| something already running | as today: the order the owner chose, else 1 to 9; the check asks for no first part, since ideas packaged by v0.2.2 open with another | 9 and the appendix, as today; the proposal names the options weighed and the risks of going on |
