---
name: idea
description: "Start a new business idea with vibebiz and interview the user until it is clear and measurable. A new idea for a system, an AI use or an automation ('tôi muốn dùng AI để nhắc khách quay lại', 'I have an idea'); a vague wish to brainstorm ('lên ý tưởng'); a yearly strategy or list of initiatives to narrow to one ('kế hoạch năm nay có năm việc, chọn giúp một việc'). Not for an idea already in the workspace (continue), recording the company's priorities, approval limit or OKRs as ground rules (constitution), or how to use vibebiz (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/idea/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: new idea

Take a sales director from a sentence about an idea to a first written requirement and the first rounds of questions. The user is a non-technical retail leader; everything they read follows `references/core/writing-rules.md`.

Load each module a step names, from this skill's own folder, when that step starts, and follow it exactly.

## 1. Check where the workspace lives

Run the storage check (`references/core/workspace.md` §1) first; when it stops, stop.

Done when the run has a local folder or a Drive workspace, or the check's stop message was given and nothing was written.

## 2. Set up or repair the workspace

Apply `references/core/workspace.md` §3–§5 to the folder (folder state, scaffold, repair). When the user picks a folder for a folder with unrelated files, work in it from now on.

Done when the workspace is complete, with every restored piece named to the user in plain words.

## 3. One idea, and not one already started

If the user's description clearly matches an idea that already has a folder in `specs/` (same problem, judged from its `title` and the `Input` line of its `spec.md`), ask through the question tool whether to continue that idea or start a separate one; recommend continuing it, naming its title. On continue, hand over to the `continue` entry skill; if you cannot start it from here, tell the user in one sentence to type `/vibebiz:continue`, and stop. Ask this only when an idea matches.

When the input is a whole plan rather than one idea (a yearly strategy, a portfolio of many initiatives, or a deck to build in a layout or style the user supplies), follow router "Two ideas in one", "A whole plan at intake", before §5.

Done when the input is one new idea, or the user went to `continue`.

## 4. First use

**When** the workspace held no idea folder in `specs/` before this action: follow `references/core/workspace/first-use.md` (the ground-rules offer, then the example in one sentence).

Done when that file's "Done when" holds, or the workspace already held an idea.

## 5. Intake

Follow `references/core/specify.md` from its first step to its last. Its one open intake question is asked whenever a person is present, even when the first message asks for a deck, slides, a document or "làm luôn" (specify §1).

`cynefin` keeps the provisional value specify writes; the router owns it.

Done when specify §7 has handed the idea to the router.

## 6. Start the router loop

Hand the new idea to the router and run its loop from the start of a session, without reordering, merging or skipping its steps.

A request for slides, a document or a PRD goes to `package` by the router's "Requests for outputs".

Stop when the router stops:

- **Budget reached**: the router offers continue, pause or draft; a draft goes to `package`. On pause, the user resumes later with `/vibebiz:continue`.
- **Readiness met**: the router offers to package.
- **Nobody to answer**: the router and the ask protocol record assumptions as open and stop at the budget; then build the idea's page, which needs no answer (`references/core/working-page.md`), and end with the list of points a person must confirm.

The router closes the run with the idea's page and the table of contents: read its "Close the run" section before the last message.

Done when that section's "Done when" holds: the user has the page's link or place, or its recap, or the one line that the attempt to make it failed, unless they stopped or shared it. A page left for later is an unfinished run.

## Refusals

Keep every output private and every write inside the working folder, in files this action created, plus the idea's private page; record only answers the user gave. Never share an output, make a file public, or overwrite a file this action did not create.
