---
name: idea
description: "Start a new business idea, brainstorm, or review something running. Systems, AI and automation ('tôi muốn dùng AI để nhắc khách'); a review of results, cost or return ('tổng kết dịch vụ thuê ngoài'); a new yearly plan ('chọn một việc trong kế hoạch năm'). To resume a saved idea, use continue."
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

For a resume awaiting selection, do §3 before any workspace write.

Apply `references/core/workspace.md` §3.

Scaffold or repair as needed (workspace §§4–5).

Done when the workspace is complete, with every restored piece named to the user in plain words.

## 3. Check for a matching idea

Skip matching when `continue` hands over for intake or the user already chose a new idea here.

When a deck or document is named, follow “Named deck or document” in `references/core/workspace/pick-an-idea.md`. For a match, hand off to `continue` with the chosen idea and intent. If the host cannot start it, use its fallback guide when available. Otherwise save the request in Input and resume open intake by specify §0, or record packaged feedback by router “Feedback on the outputs”. With no match, go to §4.

When the user wants to resume, pick by “Other requests” in `references/core/workspace/pick-an-idea.md`, filtering for open ideas after named matches. For a match, hand the idea and the whole request to `continue`. If unavailable, follow "Resume here" in that guide. End this path unless the user chooses a new idea. Then do §2 before §4.

For a new request matching a saved title and Input, offer through the question tool to continue it (recommended, name it) or start separately. A choice to continue uses the same handoff.

Done when a saved idea goes on, the picker waits or stops, or intake is authorized. Save a new idea when the user chooses one, a new request has no match, or matching was skipped for intake.

## 4. Save the idea

Follow “Write the draft” in `references/core/specify.md` §0.

Done when its “Done when” holds. Wait if that step is waiting for the user.

## 5. Intake

Follow `references/core/specify.md` §§1–7 with the saved idea.

Done when specify §7 has handed the idea to the router.

## 6. Advise

Work as the owner’s strategist by `references/core/advise.md`. Around it, run the router loop (`references/core/router.md`) from "Session start" without reordering, merging or skipping its steps, including “Requests for outputs”. Check your work by `references/core/self-check.md`. Follow “Close the run” before sending the last message.

Done when “Close the run” holds, including its working-page delivery check.

## Refusals

Keep outputs private and writes inside the working folder, plus the idea's private page. Record only answers the user gave. When resuming, update only the selected idea's own records by the same rules as `continue`, and rebuild the table of contents (workspace §7). Never share an output, make a file public, or overwrite any other file this action did not create.
