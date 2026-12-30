# Module: analyze

Read every file of one idea and find where they disagree with each other or leave a gap, before anything is packaged. Return the findings, each with a severity, to the package module, which sends the ones only the owner can settle to the router. This module changes no file and asks the user nothing.

- **Writes**: nothing. The findings are returned in the conversation (section 6).
- **Fills**: the consistency result.

The approach comes from Spec Kit's `analyze` command (GitHub, MIT license): a read-only cross-file pass that builds an inventory of what the files claim, runs a fixed set of detection passes, ranks what it finds by severity and hands the list back instead of editing anything. vibebiz keeps that shape and changes what is compared: the business sections, the plan, the decisions and assumptions records and the figures of one idea, instead of a spec, a technical plan and a task list.

## 1. Rules

1. **Read-only.** Do not edit, fix, reword or reorder any file, even when the fix looks obvious. A fix chosen by vibebiz is a fact the user did not give; the router asks for it instead. Do not update `coverage.md` either: statuses change only when the router acts on a finding.
2. **Work from the files as they are now.** Re-read each file at the start of the run; the user's hand edits are authoritative. Never fill a gap from memory of the conversation.
3. **Report only what the files show.** Every finding names the files and section headings it comes from and quotes the conflicting words or figures briefly. Never report a section as missing without having looked for it, and never invent a conflict to look thorough. A clean idea gets an empty findings list.
4. **Same files, same result.** Run the passes in the order of section 3 and number findings in that order, so a second run on unchanged files gives the same ids and counts.
5. **Talk to the router, not the user.** The findings are written in English for the router. Only the `ask` line of each finding (section 5) is written in the idea's language, in plain words, because the router may reuse it when it writes the question.
6. **At most 50 findings.** Keep the highest severities; summarize the rest by pass and count in one line.
7. **Whose gap it is** comes from the table in `references/core/self-check.md` §3. Only the owner's gap, not asked before, can hold a deck back.
8. **`advice.md` is not compared.** It is vibebiz's working file, and a view there that differs from the owner's decision is on record on purpose. Check one thing against it: when it says the owner decided otherwise, the main risk it names for their choice stands in `## Cost & Risk`.

## 2. Build the inventory first

Before the passes, note for yourself (do not output it) what each file claims:

- **Figures**: every number in any file, with its value, unit, source, period, label (measured, confirmed, assumed, or projected with its basis), the estimate label when present, and where it appears. Treat two numbers as the same figure when they describe the same quantity for the same scope (for example "số tin nhắn chờ quá 15 phút mỗi ngày" in Outcome and in a success criterion).
- **Decisions**: every `D-###` with its date, type and whether a later `supersede` entry replaces it; the current decision on each topic is the latest one not superseded.
- **Requirements**: each user story with its priority and acceptance scenarios, each `FR-###`, each `SC-###`, the outcome's baseline, target, time frame, guardrails and kill criteria.
- **Assumptions and open questions**: each `A-###` with `tested` and `riskiest`; each `Q-###` with `blocking`, `category` and `status`.
- **Coverage**: each category's status and reason, `estimate_status`, `language`.
- **Terms**: each glossary term and the other words the files use for the same thing.
- **Gaps**: every "not yet clarified" marker in the idea's language (in Vietnamese `chưa làm rõ`), every `[NEEDS CLARIFICATION]` marker, every bracketed template placeholder left in place, every empty section.

## 3. The passes

Run every pass. Each pass has a letter used in finding ids.

A finding about what only the builders need (a story's scenarios, a requirement's coverage, data, connected systems, operating needs, exceptions, terms) is `low` with `resolve: builders`, whatever the pass: the document's rounds use it when the document is chosen.

**D: duplicates.** Two stories, requirements, success criteria, risks or glossary entries that say the same thing in different words, or one figure stated twice under different names. Note which wording is clearer; the router asks which one stays only when they differ in substance, otherwise the finding is low.

**X: contradictions.** Two statements that cannot both hold:
- a section of `spec.md` or `plan.md` still applies a decision that a later `supersede` entry replaced, or says something different from the current decision on the same topic;
- the plan's scope, pilot or rollout differs from the spec's (stores, channels, dates, the chosen alternative);
- the chosen alternative in Alternatives differs from what the stories and the plan build (for example "fix the process" chosen, but the stories describe a new system);
- a category marked `clear` in `coverage.md` whose section still holds a gap, or a category marked `deferred` with no reason;
- `estimate_status` in `plan.md` differs from `coverage.md`;
- the plan exceeds the approval ceiling or skips a mandatory human approval in `constitution.md` with no `ground-rule-conflict` decision on file;
- a diagram brief whose message or figures differ from the sections it names as its source.

**M: unmeasurable outcomes.** The outcome, a success criterion, a guardrail, a kill criterion or a requirement that cannot be checked:
- the outcome lacks a baseline or a measurement plan, a target, a time frame, at least one guardrail or a kill criterion;
- it states an activity instead of a result ("có chatbot" instead of the change the chatbot should bring);
- it uses a vague quality word with no number (the writing rules' list: "nhanh", "tốt hơn", "thông minh"…), outside a quote marked as the user's words;
- a success criterion names no metric the business can read, or names how the system is built instead of what changes for people.

**F: figures that differ.** Use the figure inventory:
- the same figure with different values, units or periods in two places (spec and plan, spec and a diagram brief, a scenario table and Cost & Risk);
- a figure with no source, no period or no label, or projected with no basis;
- a derived figure (a total, a payback, a percentage change) that does not follow from the figures it names;
- an estimate not labelled "estimate" ("ước tính");
- a baseline presented as measured whose source is the user's guess, or an assumed figure presented as a fact.

**A: requirements without acceptance.**
- a user story without at least one Given, When, Then scenario, or with a scenario that cannot be checked by watching what happens;
- a functional requirement that no story or scenario covers;
- an outcome or success criterion that no story contributes to, or a priority-one story that no success criterion measures;
- an AI decision with no human approval point or no stated cost of a wrong answer, when the idea involves AI.

**G: gaps.** Every gap from the inventory, sorted by self-check §3:
- the owner's gap is a finding: `critical` in a category that is always relevant (self-check §2), `high` elsewhere, an open question they own and marked `blocking` included. Asked already, it is listed under "Gaps for the outputs" and is no finding;
- someone else's gap (for D, also a figure behind the chosen direction that a trial will give) is expected, blocking or not: report it as low only when its section does not name the open question;
- the builders' gap is low with `resolve: builders`;
- a topic marked not relevant to this decision is no gap; one the user deferred is low only when its section does not say it is deferred;
- the riskiest assumption untested with no test in the plan's pilot; in a review, with no signal for looking again that would show it wrong.

**T: terminology drift.** Two words used for one thing across files ("khách quay lại" in Outcome, "khách trung thành" in the plan), or a glossary term used with another meaning.

**P: principle checks.** The rules vibebiz keeps for every idea: doing nothing and fixing the process were weighed before build; a risk the user dismissed appears in `decisions.md` with their reason (a risk listed in an earlier export or in Clarifications that is now in neither Cost & Risk nor `decisions.md`); no number lacks a source; the risk of rule 8 is on file.

## 4. Severity

| Severity | Meaning | Examples |
|---|---|---|
| critical | The board or the tech team would decide on something false, or a readiness condition is not met | a figure with two values; the plan contradicting the current decision; a readiness category with a gap the user can answer; a ground-rule conflict with no decision on file; build chosen without weighing doing nothing and fixing the process |
| high | A claim the board or the tech team cannot check | an unmeasurable outcome; an AI decision with no person approving; a figure missing source, period or label; a missing or stale estimate label; an open blocking question the user owns; a dismissed risk missing from the record |
| medium | The reader could be misled, but no decision changes | terminology drift; a duplicate that differs in substance; a diagram brief out of step with its source on wording only |
| low | Wording and tidiness | a duplicate with the same meaning; a deferred gap whose section does not say it is deferred; a gap waiting on someone else whose section does not name its open question; what only the builders need |

A critical or high finding goes back to the owner once, before packaging. A contradiction is always one, unless it touches only what the builders need. A finding the owner was asked about and left open is not reported again: it is listed under "Gaps for the outputs". Medium and low findings hold nothing back; the router may ask one in the same round when a slot is free.

## 5. Each finding

Give each finding these fields:

- `id`: the pass letter and a running number within the pass (`X1`, `X2`, `F1`).
- `pass`: duplicates, contradiction, unmeasurable, figures, acceptance, gap, terminology or principle.
- `severity`: critical, high, medium or low.
- `categories`: the coverage codes A–O the finding touches, so the router can hand it to the module that fills them.
- `where`: file names and section headings (and the record ids such as `D-004`, `FR-003`, `A-002`).
- `what`: one sentence naming the conflict or gap, quoting the words or figures briefly.
- `resolve`: one of
  - `ask`: only the user can decide (which of two values stands, a missing target, a missing kill criterion);
  - `look-up`: the answer may already be in the workspace or the user's documents; the router looks it up before asking;
  - `owner`: the answer belongs to someone else (the tech team for an estimate, the warehouse for a volume); the router records or updates an open question;
  - `builders`: only the builders need it; the package module asks it when the document is chosen (its §4), otherwise the output shows it;
  - `restate`: the files already hold the answer and only another file is out of step (for example the plan still uses a superseded store count); the router confirms with the user before the owning module rewrites it, because analyze never edits. The one exception is a waiting gap whose section does not name its open question: the owning module adds the "chưa làm rõ, chờ Q-###" line without asking (`references/core/self-check.md` §2), so give it no `ask` line.
- `ask`: for `ask` and `restate`, the decision in one plain sentence in the idea's language, with no file name, code or jargon. A model sentence: `references/core/examples/analyze.md`.

## 6. Return to the router

Return one block in this order:

1. **Verdict**: `clear` when there is no critical or high finding, `return-to-interview` otherwise. Someone else's gap and the builders' never hold the verdict back (pass G).
2. **Findings**: a table with the fields of section 5, critical first, then high, medium, low; within a severity, in pass order.
3. **Counts**: findings by severity and by pass, and the overflow line when more than 50.
4. **Gaps for the outputs**: the sections and fields that will show "not yet clarified", each with its row in self-check §3, so the package module lists them in `gaps` and knows which make the set a draft.

What happens next is decided outside this module:

- On `return-to-interview`, the package module hands the owner's gaps to the router, which asks them in one round (its section "Findings from analyze"). Then packaging starts over and a new analyze run follows; what the owner left open no longer counts as a finding, so the same gap never returns twice, and the set goes out only as a labelled draft.
- On a labelled draft, the findings do not block: the package module shows every gap as "not yet clarified" and marks the outputs as a draft. Its floor round (`references/core/package.md` §2) has already run before this module.
- With nobody to answer (`references/core/ask-protocol.md` §10), the router records each `ask` finding as an open question and changes no decision.
