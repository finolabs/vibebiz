---
name: idea
description: "Start a new business idea with vibebiz and interview the user until it is clear and measurable. A new idea for a system, an AI use or an automation ('tôi muốn dùng AI để nhắc khách quay lại', 'I have an idea'); a vague wish to brainstorm ('lên ý tưởng'); a yearly strategy or list of initiatives to narrow to one ('kế hoạch năm nay có năm việc, chọn giúp một việc'). Not for an idea already in the workspace (continue), recording the company's priorities, approval limit or OKRs as ground rules (constitution), or how to use vibebiz (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/idea/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: new idea

Take a sales director from a sentence about an idea to a first written requirement and the first rounds of questions. The user is a non-technical retail leader: never show them file names, paths, field names or category codes, never ask them to use a terminal, and speak in the language they write in (Vietnamese by default).

This file writes commands as Cowork and Claude Code show them, `/vibebiz:<name>`; name every command in the form of the app this session runs in (`references/core/writing-rules.md`, "Command names in this host's form").

Load each module from this skill's own folder when its step starts, and follow it exactly:

- `references/core/workspace.md`: working folder, workspace states, scaffold, repair, table of contents.
- `references/core/writing-rules.md`: wording of everything the user reads, including how to address the user.
- `references/core/ask-protocol.md`: how every question is asked, recorded and stopped; its §10 alone defines "nobody to answer".
- `references/core/specify.md`: intake question, idea folder, draft requirement, first coverage.
- `references/core/router.md`: the question rounds, budget, readiness and next step.
- `references/core/anti-sycophancy.md`: no praise, and a concrete failure reason in every round (§§1, 2, 4, 5).
- `references/core/clarify.md`: loaded by the router when it hands a category to clarify.
- `references/core/working-page.md`: the idea's private page, made after intake, updated after every round; what to do when the user asks to stop or share it.

Do every step, in order, even when the user seems in a hurry: each one protects their files or their time.

## 1. Check where the workspace lives

Follow the workspace module's storage check (`references/core/workspace.md` §1) before anything else: a local folder, or Google Drive when the session has none, where §1a hands every file step to `references/core/drive-workspace.md`. With neither, give §1's stop message for this host word for word, then stop: write nothing, ask nothing, publish nothing.

## 2. Set up or repair the workspace

Apply `references/core/workspace.md` §3–§5 to the folder (folder state, scaffold, repair). When the user picks a folder for a folder with unrelated files, work in it from now on.

Until the idea's `language` is recorded, use the language of the user's message; when it is unclear, use Vietnamese.

Done when the workspace is complete, with every restored piece named to the user in plain words.

## 3. One idea, and not one already started

If the user's description clearly matches an idea that already has a folder in `specs/` (same problem, judged from its `title` and the `Input` line of its `spec.md`), ask through the question tool whether to continue that idea or start a separate one; recommend continuing it, naming its title. On continue, hand over to the `continue` entry skill; if you cannot start it from here, tell the user in one sentence to type `/vibebiz:continue`, and stop. Ask this only when an idea matches.

When the input is a whole plan rather than one idea (a yearly strategy, a portfolio of many initiatives, or a deck to build in a layout or style the user supplies), follow router "Two ideas in one", "A whole plan at intake", before §6.

Done when the input is one new idea, or the user went to `continue`.

## 4. First use: ground rules

First use means the workspace held no idea folder in `specs/` before this action. On first use, when `constitution.md` has `status: deferred`, offer the ground rules once; later ideas get no offer (the plan reminds the user while they stay deferred).

Ask one question through the question tool, counted outside the question budget (ask protocol): record the ground rules now (four short questions) or later. Recommend "later", because the user came to work on their idea and every rule can be set at any time. Example:

> Anh/chị có muốn ghi luôn vài luật chung cho mọi ý tưởng (ưu tiên năm nay, mức chi anh/chị tự duyệt, ngành hàng, việc luôn cần người duyệt) không?
> - "Để sau (Đề xuất)": "Đi thẳng vào ý tưởng; luật chung ghi lúc nào cũng được."
> - "Ghi ngay": "Bốn câu ngắn, giúp các câu hỏi sau sát với doanh nghiệp hơn."

On "later" or Skip, or with nobody to answer, leave `constitution.md` unchanged (`status: deferred`) and go on.

On "now", hand over to the `constitution` entry skill, which owns the ground-rules round, writing `constitution.md` and rebuilding the table of contents; when it finishes, come back here and go on with §5. If you cannot start it from here, tell the user in one sentence that they can type `/vibebiz:constitution` at any time to record the rules, leave them deferred, and go on with §5. The `constitution` skill asks the ground-rules questions, so the rules are asked and written the same way every time.

## 5. First use: the example

On first use, mention the fictional example in one sentence ("Muốn xem một ý tưởng mẫu đã làm xong, hãy gõ `/vibebiz:help`."), ask nothing, and go on.

## 6. Intake

Follow `references/core/specify.md` from its first step to its last. Its one open intake question is asked whenever a person is present, even when the first message asks for a deck, slides, a document or "làm luôn" (specify §1).

`cynefin` keeps the provisional value specify writes; the router owns it.

Done when specify §7 has handed the idea to the router.

## 7. Start the router loop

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
