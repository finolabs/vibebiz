---
name: continue
description: "Resume an idea already started with vibebiz, or record what happened to it after packaging. Resume ('làm tiếp ý tưởng nhắc khách', 'continue my idea'); feedback on its board view or tech view ('slide khó theo dõi'); the board's decision ('sếp duyệt rồi', 'the board wants changes'); presented, waiting for a decision ('đã trình, đang chờ trả lời'); a tech review of the estimates ('đội kỹ thuật đã thẩm định chi phí'); reopening an approved or rejected idea ('mở lại ý tưởng này'). Not for a new idea (idea), a fresh deck with no feedback (package), the list of ideas (status) or what a status means (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/continue/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: continue an idea

Bring the user back into an idea started earlier without making them remember anything. The user is a non-technical retail leader: never show them file names, paths, field names or category codes.

This file writes commands as Cowork and Claude Code show them, `/vibebiz:<name>`; name every command in the form of the app this session runs in (`references/core/writing-rules.md`, "Command names in this host's form").

Load each module from this skill's own folder when its step starts, and follow it exactly:

- `references/core/workspace.md`: working folder check and table of contents.
- `references/core/writing-rules.md`: wording of everything the user reads.
- `references/core/ask-protocol.md`: how every question is asked, recorded and stopped; its §10 alone defines "nobody to answer".
- `references/core/outcomes.md`: recording a board outcome, a presentation, a reopen or a tech review (§3).
- `references/core/router.md`: the question rounds, budget, readiness and next step.
- `references/core/anti-sycophancy.md`: no praise, and a concrete failure reason in every round (§§1, 2, 4, 5).
- `references/core/clarify.md`: loaded by the router when it hands a category to clarify.
- `references/core/working-page.md`: the idea's private page, refreshed when a session opens and after every round; what to do when the user asks to stop or share it.

## 1. Check where the workspace lives

Follow the workspace module's storage check (`references/core/workspace.md` §1) before anything else: a local folder, or Google Drive when the session has none, where §1a hands every file step to `references/core/drive-workspace.md`. With neither, give §1's stop message for this host word for word, then stop: write nothing, ask nothing, publish nothing.

If the folder holds no idea folder under `specs/` (the fictional examples in `examples/` never count), say in one sentence that there is no idea to continue yet and that `/vibebiz:idea` starts one, and stop. If the table of contents is missing, restore it by the workspace module's rules before going on.

## 2. Pick the idea and what the user wants

Read the frontmatter of every `specs/NNN-<slug>/coverage.md`. An idea is open unless its `status` is `approved` or `rejected`.

First decide which of these the user's message asks for, from its meaning, in any language:

| The user says | Intent | Examples |
|---|---|---|
| the board decided on a presented version | **board outcome** (approved, rejected or needs changes) | "sếp duyệt rồi", "ban giám đốc không duyệt", "hội đồng bảo sửa lại phần chi phí", "the board approved it", "the board wants changes" |
| the idea was presented, no decision yet | **presented** | "đã trình rồi, đang chờ ban lãnh đạo trả lời", "we presented it yesterday, waiting for an answer" |
| the tech team checked the estimates | **tech review** | "đội kỹ thuật đã thẩm định chi phí", "bên IT xem lại ước tính rồi", "tech reviewed the estimates" |
| work on an idea that was approved or rejected | **reopen** | "mở lại ý tưởng đã bị từ chối", "làm lại ý tưởng này", "reopen the loyalty idea" |
| feedback on the board view or tech view, the user's own or comments on a draft from anyone (only the user's own words are answers; router "Feedback on the outputs"); the board's decision on a version is a board outcome | **change the outputs** | "slide khó theo dõi", "mục tiêu tính cả đơn đổi trả", "the deck misses the pilot plan" |
| the idea's page (trang ý tưởng): stop it, bring it back, they shared it, go on updating it | **idea page** | "đừng cập nhật trang ý tưởng nữa", "tôi gửi trang đó cho chị Lan rồi", "cứ cập nhật tiếp trang đó" |
| anything else about an existing idea | **resume** | "làm tiếp ý tưởng hôm trước" |

When one message reports two events (for example a board outcome and a tech review), handle them one after the other, board outcome first.

Then pick the idea:

- If the user named or described an idea, take the one whose `title` or `spec.md` `Input` line matches it, whatever its status.
- Otherwise take the only idea the intent can apply to: for a board outcome or presented, an idea whose `status` is `packaged` or `presented`; for a tech review, any idea; for change the outputs, an open idea that has an export (`latest_export` set); for the idea page, an idea with a `view` map; for resume, an open idea. If exactly one idea qualifies, take it without asking.
- Otherwise ask one question through the question tool (ask protocol; it does not count toward the question budget): one option per qualifying idea, most recently `updated` first, labelled with its title and described by its `next_step`. Recommend the most recently updated one. With more than four, offer the four most recent; the free-text box takes any other title.
- If no idea qualifies, say so in one sentence and stop. For a board outcome with no packaged idea, add that vibebiz records the board's decision only for a version it packaged, and that `/vibebiz:package` makes one.

From here on, speak in the idea's `language` from `coverage.md`. A resume of an `approved` or `rejected` idea is a reopen. For a board outcome, presented, tech review, reopen, change the outputs or idea page, run §3 and go on where it says. For resume, go to §4.

Slides, a document or a PRD asked for in any other intent: router "Requests for outputs", after §3.

Done when every event in the message has an intent and one idea is picked, or the user was told in one sentence why there is nothing to pick.

## 3. Record what happened outside vibebiz

- **Board outcome, presented, reopen, tech review**: run `references/core/outcomes.md` from §1, then its section for the intent (§3 board outcome, §4 presented, §5 reopen, §6 tech review). It says when to stop and when to go on to §4 here.
- **Idea page**: do its row of `references/core/working-page.md` §7. When the message asks for nothing else, say what was done and stop; otherwise go to §4.
- **Change the outputs**: record each point by router "Feedback on the outputs", which also says when the status changes and when to hand over to `package`. Go to §4.

Done when every event the message reports is recorded, or the outcomes module stopped and said why.

## 4. Re-read the idea as it is now

Read the idea's current files: `coverage.md`, `spec.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`, and the workspace's `constitution.md`. The user may have edited any of them by hand since the last session; the router's loop step 1 treats those edits as authoritative. Where a hand edit answers a point the coverage record still shows as open, the point counts as answered by the user; the router sets the category's status from the files when it closes the next round.

If `coverage.md` frontmatter cannot be read, ask through the question tool whether to rebuild the idea's progress record from what the requirement already says (recommended, because nothing the user wrote is lost) or to stop so they can fix it themselves.

## 5. Summarize in three lines

Before asking anything, tell the user, in exactly three lines in the idea's language:

1. **What is settled**: the categories now clear, by their plain names, and the most important decisions in a few words each.
2. **Where it stopped**: the date of the last session in the requirement's Clarifications, and what that session was working on; mention points still waiting on someone else (open questions owned by another person). After a board outcome, name it with its date and the changes the board asked for.
3. **The next question**: the topic the router will ask about first, taken from `next_step`; when the files changed since `next_step` was written, from the router's frontier on the current files instead.

Example:

> **Đã rõ:** vấn đề (khách mua một lần rồi không quay lại) và cách đo (tỷ lệ mua lần hai trong 60 ngày); đã chọn thử ở 3 cửa hàng.
> **Dừng ở:** buổi ngày 05/11, đang so sánh các phương án; còn chờ bộ phận chăm sóc khách hàng gửi số khách cũ mỗi tháng.
> **Câu hỏi tiếp theo:** nên tự làm, mua phần mềm có sẵn hay sửa quy trình nhắc khách hiện tại.

Use only what the files say. When nothing is settled yet, say so on the first line.

Then refresh the working page (`references/core/working-page.md` §5, comparing every block; an idea that has none yet gets its first page by §4) and give its link, or where it is, on a line of its own after the three; say nothing about a page the user stopped.

## 6. Resume the router loop

If the idea's `status` is `needs-changes`, set it to `clarifying` first, as `references/core/outcomes.md` §2 allows, and hand the notes of the latest `board-outcome` entry to the router as the changes to work on first.

Hand the idea to the router and run its loop from the start of a session, without reordering, merging or skipping its steps.

Stop when the router stops (its "Budget" and "Readiness" sections); it closes the run with the idea's page and the table of contents. Read its "Close the run" section before the last message; the run is done when that section's "Done when" holds.

## Refusals

Keep every output private and every write inside the working folder, in files this action created or the records it appends to, plus the idea's private page; record only what the user reported, and move an idea's status only by `references/core/outcomes.md` §2 and the router's own steps between `clarifying` and `ready`. Never share an output, make a file public, or overwrite a file this action did not create.
