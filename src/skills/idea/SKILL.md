---
name: idea
description: "New business idea or review: interview the user until a vague idea for a system, an AI use or an automation, or a look back at something already running, is clear and measurable. A new idea ('tôi muốn dùng AI để nhắc khách quay lại'); a review of results, cost or return ('tổng kết dịch vụ thuê ngoài năm nay'); a wish to brainstorm ('lên ý tưởng'); a yearly plan to narrow to one initiative ('chọn một việc trong kế hoạch năm'). Not for: continue, constitution, help."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/idea/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: new idea

Follow `references/core/writing-rules.md` for the retail leader. Load each step’s modules from this skill’s folder as needed.

## 1. Get the idea and choose storage

When the chat has no description, check any open workspace read-only. If it holds unfinished ideas, mention in one sentence that `/vibebiz:continue` resumes them.

Follow “Find the description” in `references/core/specify.md` §0 before workspace setup.

Reuse storage from `continue` or run the storage check (`references/core/workspace.md` §1).

Done when storage is selected or the check stopped without writes.

## 2. Set up or repair the workspace

Apply `references/core/workspace.md` §3.

Scaffold or repair as needed (workspace §§4–5).

Done when the workspace is complete, with every restored piece named to the user in plain words.

## 3. Check for a matching idea

When there is a local index or a named source, follow `references/core/workspace/missing-idea.md` unless `continue` selected the path. Hand a matching live restart or open intake to `continue`. Without handoff, save the new request there and resume at specify §0 for open intake or at the router.

If the described problem matches a saved idea’s title and Input, use the question tool to offer continuing it (recommended, name it) or starting separately. On continue, hand off to `continue` or name its command and the title if the host cannot start it. Skip this check when `continue` ruled out a match or selected a missing idea.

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
