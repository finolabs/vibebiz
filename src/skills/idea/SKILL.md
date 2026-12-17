---
name: idea
description: "New business idea or review: interview the user until a vague idea for a system, an AI use or an automation, or a look back at something already running, is clear and measurable. A new idea ('tôi muốn dùng AI để nhắc khách quay lại'); a review of results, cost or return ('tổng kết dịch vụ thuê ngoài năm nay'); a wish to brainstorm ('lên ý tưởng'); a yearly plan to narrow to one initiative ('chọn một việc trong kế hoạch năm'). Not for: continue, constitution, help."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/idea/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: new idea

Follow `references/core/writing-rules.md` for the retail leader. Load each step’s modules from this skill’s folder as needed.

## 1. Get the idea and choose storage

Follow “Find the description” in `references/core/specify.md` §0 before workspace setup. Wait if the idea is missing.

Reuse storage from `continue` or run the storage check (`references/core/workspace.md` §1).

Done when storage is selected or the check stopped without writes.

## 2. Set up or repair the workspace

Apply `references/core/workspace.md` §3.

When the local workspace has a table of contents, follow `references/core/workspace/missing-idea.md` before any rebuild.

Scaffold or repair as needed (workspace §§4–5).

Done when the workspace is complete, with every restored piece named to the user in plain words.

## 3. Check for a matching idea

When the user means an idea listed without its folder, follow `references/core/workspace/missing-idea.md`. If `continue` already selected that path, carry its sources into intake.

If the user's description clearly matches a saved idea (same problem in its `title` and `spec.md` Input), ask through the question tool whether to continue it (recommended, naming its title) or start separately. On continue, hand over to `continue`; otherwise tell them to type `/vibebiz:continue` with the title if the host cannot start it. Skip saved-idea matching when `continue` has ruled it out or selected a missing idea.

Done when the choice is settled, matching was skipped, or there is no match.

## 4. Save the idea

Follow “Write the draft” in `references/core/specify.md` §0.

Done when its “Done when” holds. Wait if that step is waiting for the user.

## 5. Intake

Follow `references/core/specify.md` §§1–7 with the saved idea.

Done when specify §7 has handed the idea to the router.

## 6. Start the router loop

Run the router loop from step 1 without reordering, merging or skipping its steps, including “Requests for outputs”. Follow “Close the run” before sending the last message.

Done when “Close the run” holds, including its working-page delivery check.

## Refusals

Keep every output private and every write inside the working folder, in files this action created, plus the idea's private page; record only answers the user gave. Never share an output, make a file public, or overwrite a file this action did not create.
