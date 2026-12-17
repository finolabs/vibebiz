---
name: idea
description: "New business idea or review: interview the user until a vague idea for a system, an AI use or an automation, or a look back at something already running, is clear and measurable. A new idea ('tôi muốn dùng AI để nhắc khách quay lại'); a review of results, cost or return ('tổng kết dịch vụ thuê ngoài năm nay'); a wish to brainstorm ('lên ý tưởng'); a yearly plan to narrow to one initiative ('chọn một việc trong kế hoạch năm'). Not for: continue, constitution, help."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/idea/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: new idea

Take a sales director from a sentence about an idea to a first written requirement and the first rounds of questions. The user is a non-technical retail leader; everything they read follows `references/core/writing-rules.md`.

Load each module a step names, from this skill's own folder, when that step starts, and follow it exactly.

## 1. Check where the workspace lives

Use the storage and workspace already selected when `continue` hands over. Otherwise run the storage check (`references/core/workspace.md` §1) first; when it stops, stop.

Done when the run has a local folder or a Drive workspace, or the check's stop message was given and nothing was written.

## 2. Set up or repair the workspace

Apply `references/core/workspace.md` §3–§5 to the folder (folder state, scaffold, repair). When the user picks a folder for a folder with unrelated files, work in it from now on.

Done when the workspace is complete, with every restored piece named to the user in plain words.

## 3. Check for a matching idea

Follow “Find the description” in `references/core/specify.md` §0.

If the user's description clearly matches an idea that already has a folder in `specs/` (same problem, judged from its `title` and the `Input` line of its `spec.md`), ask through the question tool whether to continue that idea or start a separate one; recommend continuing it, naming its title. On continue, hand over to the `continue` entry skill; if you cannot start it from here, tell the user in one sentence to type `/vibebiz:continue`, and stop. Ask this only when an idea matches.

Done when the user chose to continue the matching idea, chose a separate one, there is no match, or the skill is waiting for a description.

## 4. Save the idea

Follow “Write the draft” in `references/core/specify.md` §0.

Done when its “Done when” holds. Wait if that step is waiting for the user.

## 5. Intake

Follow `references/core/specify.md` §§1–7 with the saved idea.

Done when specify §7 has handed the idea to the router.

## 6. Start the router loop

Run the router loop from step 1, including “Requests for outputs”. On pause, tell the user they can resume with `/vibebiz:continue`.

Done when the router’s “Close the run” check holds.

## Refusals

Keep every output private and every write inside the working folder, in files this action created, plus the idea's private page; record only answers the user gave. Never share an output, make a file public, or overwrite a file this action did not create.
