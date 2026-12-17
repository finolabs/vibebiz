---
name: continue
description: "Resume an idea already started, or record what happened to it after packaging. Resume ('làm tiếp ý tưởng nhắc khách'); feedback on its board or tech view ('slide khó theo dõi'); the board's decision ('sếp duyệt rồi'); presented, awaiting an answer ('đã trình, đang chờ trả lời'); a tech review ('kỹ thuật đã thẩm định chi phí'); reopening it ('mở lại ý tưởng này'). Not for: idea, package, status, help."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/continue/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: continue an idea

Follow `references/core/writing-rules.md` for the retail leader. Load each step’s modules from this skill’s folder as needed.

## 1. Check where the workspace lives

If the command is bare and earlier chat supplies no subject, use “Find the description” in `references/core/specify.md` §0 before workspace setup. Otherwise run the storage check (`references/core/workspace.md` §1); in local mode resolve the root and folder state (§§2–3) before picking an idea.

When local storage has a table of contents, follow `references/core/workspace/missing-idea.md` before any rebuild.

Done when storage is selected or the skill is waiting for an idea or stopped.

## 2. Pick the idea and what the user wants

First decide which of these the user's message asks for, from its meaning, in any language:

| The user says | Intent | Examples |
|---|---|---|
| the board decided on a presented version | **board outcome** (approved, rejected or needs changes) | "sếp duyệt rồi", "ban giám đốc không duyệt", "hội đồng bảo sửa lại phần chi phí" |
| the idea was presented, no decision yet | **presented** | "đã trình rồi, đang chờ ban lãnh đạo trả lời" |
| the tech team checked the estimates | **tech review** | "đội kỹ thuật đã thẩm định chi phí", "bên IT xem lại ước tính rồi" |
| work on an idea that was approved or rejected | **reopen** | "mở lại ý tưởng đã bị từ chối", "làm lại ý tưởng này" |
| feedback on the board view or tech view, the user's own or comments on a draft from anyone (only the user's own words are answers; router "Feedback on the outputs"); the board's decision on a version is a board outcome | **change the outputs** | "slide khó theo dõi", "mục tiêu tính cả đơn đổi trả", "the deck misses the pilot plan" |
| the idea's page (trang ý tưởng): stop it, bring it back, they shared it, go on updating it | **idea page** | "đừng cập nhật trang ý tưởng nữa", "tôi gửi trang đó cho chị Lan rồi", "cứ cập nhật tiếp trang đó" |
| anything else about an existing idea | **resume** | "làm tiếp ý tưởng hôm trước" |

Handle multiple reported events in order, board outcome first.

When the request points to a missing idea, follow the matching and intake rules in `references/core/workspace/missing-idea.md` before the source filter or the empty-folder check.

For **change the outputs** naming a specific deck or document, restrict the picker to eligible ideas whose recorded export (path, link or ID) or title positively matches the source. A sole candidate is no match. If none matches, start intake from the source.

If no missing-idea path applies and `specs/` holds no idea (ignore `examples/`), say in one sentence that no saved idea was found, naming the folder searched. In local mode with Drive tools available, add that a Drive idea opens from a session without a local folder. Stop unless the intent is resume or change the outputs.

When starting intake, hand over to `idea` with the request, relevant chat, any missing-idea sources, and the selected storage and workspace. If the host cannot start it, follow idea intake here: find the description (specify §0), set up the workspace (§§3–5), then save, complete intake and run the router (specify §§0–7). Do not ask for another command.

If the table of contents is missing, restore it by the workspace module's rules before picking an idea.

Then pick the idea by `references/core/workspace/pick-an-idea.md`: for board outcome or presented, `packaged` or `presented`; for tech review, any idea; for change the outputs, an open idea with an export or unfinished intake (named sources must already match as above); for idea page, an idea with a `view` map; for resume, an open idea. For a board outcome with no packaged idea, say vibebiz can record the decision for a version it packaged and `/vibebiz:package` makes one.

From here on, speak in the idea's `language` from `coverage.md`. A resume of an `approved` or `rejected` idea is a reopen.

When resuming or changing outputs, check “Intake still open” in `references/core/specify.md` §0. If it holds, read the files by §4, save any new change or output request in Input (specify §4), and follow the resume point in specify §0 before handing over to §6. Otherwise go to §4 for resume and §3 for other intents.

Slides, a document or a PRD asked for in any other intent: router "Requests for outputs", after §3.

Done when each event is routed, intake starts, or the user knows why no idea qualifies.

## 3. Record what happened outside vibebiz

- **Board outcome, presented, reopen, tech review**: run `references/core/outcomes.md` from §1, then its section for the intent (§3 board outcome, §4 presented, §5 reopen, §6 tech review). It says when to stop and when to go on to §4 here.
- **Idea page**: do its row of `references/core/working-page.md` §7. When the message asks for nothing else, say what was done and stop; otherwise go to §4.
- **Change the outputs**: record each point by router "Feedback on the outputs", which also says when the status changes and when to hand over to `package`. Go to §4.

Done when every event the message reports is recorded, or the outcomes module stopped and said why.

## 4. Re-read the idea as it is now

Read the idea's current files: `coverage.md`, `spec.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`, and the workspace's `constitution.md`. Hand edits since the last session are authoritative (router loop step 1): one that answers a point the coverage record shows as open counts as the user's answer, and the router sets the status when it closes the next round.

If `coverage.md` frontmatter cannot be read, ask through the question tool whether to rebuild the idea's progress record from what the requirement already says (recommended, because nothing the user wrote is lost) or to stop so they can fix it themselves.

Done when every file above is read as it is now, or the user chose how to handle an unreadable progress record.

## 5. Summarize in three lines

Before asking anything, tell the user, in exactly three lines in the idea's language:

1. **What is settled**: the categories now clear, by their plain names, and the most important decisions in a few words each.
2. **Where it stopped**: the date of the last session in the requirement's Clarifications, and what that session was working on; mention points still waiting on someone else (open questions owned by another person). After a board outcome, name it with its date and the changes the board asked for.
3. **The next question**: the topic the router will ask about first, taken from `next_step`; when the files changed since `next_step` was written, from the router's frontier on the current files instead.

A model of the three lines: `references/core/examples/continue.md`.

Use only what the files say. When nothing is settled yet, say so on the first line.

Then refresh the working page (`references/core/working-page.md` §5, comparing every block; an idea that has none yet gets its first page by §4) and give its link, or where it is, on a line of its own after the three; say nothing about a page the user stopped.

Done when the three lines went out, and the page's link or place followed on its own line unless the user stopped the page.

## 6. Resume the router loop

If the idea's `status` is `needs-changes`, set it to `clarifying` first, as `references/core/outcomes.md` §2 allows, and hand the notes of the latest `board-outcome` entry to the router as the changes to work on first.

Hand the idea to the router and run its loop from the start of a session, without reordering, merging or skipping its steps.

Stop when the router stops (its "Budget" and "Readiness" sections); it closes the run with the idea's page and the table of contents. Read its "Close the run" section before the last message; follow its last-message instructions.

Done when the router’s “Close the run” check holds.

## Refusals

Keep every output private and every write inside the working folder, in files this action created or the records it appends to, plus the idea's private page; record only what the user reported, and move an idea's status only by `references/core/outcomes.md` §2 and the router's own steps between `clarifying` and `ready`.
