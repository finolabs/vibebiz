# Module: outcomes

Record what happened to an idea outside vibebiz: the board's decision on a presented version, a presentation still waiting for a decision, a reopened idea, and the tech team's review of the estimates. Used by the `continue` entry skill (§3), which has already picked the idea and the intent.

- **Reads**: the idea's `coverage.md`, `spec.md`, `plan.md`, `decisions.md`, `exports/` and `exports/history/`.
- **Writes**: `decisions.md` (appended), the requirement's Clarifications, `coverage.md` (`status`, `estimate_status`, `next_step`, `updated`), the requirement's cost section and the plan's matching figure and `estimate_status` (tech review only), the table of contents.
- **Asks through**: `references/core/ask-protocol.md`. Every question here is outside the question budget.
- **Loads**: `references/core/package.md` §7 step 1, only to name export sets as packaging names their history folders; `references/core/workspace.md` for the table of contents; `references/core/working-page.md` for the idea's page.

## 1. Rules for every event

The board's decision and the tech team's review happen in meetings vibebiz does not attend; the user reports them. Record exactly what the user reports. Ask through the question tool only for what the message leaves out, in one round of at most three questions, and ask only for what the message does not already say.

With nobody to answer (`references/core/ask-protocol.md` §10), record what the message holds and leave the rest open: without a version or a date, change no `status` or `estimate_status`, record nothing in `decisions.md`, and add an open question owned by the user saying what is needed to record the event.

Every write re-reads the file just before writing and appends rather than rewrites. Record the reported event in the requirement's Clarifications under today's session as one `- Q: … → A: …` line, as the ask protocol's write-back does. After the writes, set `updated` to today in `coverage.md`, write `next_step`, rebuild the table of contents by the workspace module's rules, and update the working page once per event (`references/core/working-page.md` §5).

## 2. Status changes allowed here

The idea's `status` moves only along these steps:

| From | Event the user reports | To |
|---|---|---|
| `packaged` | presented, no decision yet | `presented` |
| `packaged` or `presented` | the board approved / rejected / asked for changes | `approved` / `rejected` / `needs-changes` (a `packaged` idea passes through `presented` in the same step) |
| `needs-changes` | the user starts on the board's changes | `clarifying` |
| `approved` or `rejected` | the user reopens the idea | `clarifying` |

A tech review never changes `status`. If the user reports a board outcome for an idea in any other status, change nothing: say in one or two sentences why (for example the idea was reopened and not packaged since) and name the step that leads there (`/vibebiz:package`, or reopening).

## 3. Board outcome

1. **Which version.** The presented version is an export set that was not a draft. The current set lives in the idea's `exports/`; each earlier set lives in its own folder under `exports/history/`. Name each set by the folder it has or will have in history: an earlier set by its folder name; the current set by the name `references/core/package.md` §7 step 1 will move it to, which is its `idea.version` date in `exports/data.json` (or `latest_export` when that file cannot be read), followed by `-2`, `-3` and so on when a history folder of that name already exists. Draft sets (`draft: true`) are never candidates, nor is a history folder that lacks any of `spec.md`, `data.json` and `links.md` (a copy that stopped halfway). If one set qualifies, or the user's words name a date that matches one, take it. Otherwise ask, one option per set, newest first, labelled by its date as DD/MM/YYYY; recommend the newest, since the board usually sees the latest.
2. **The date.** The date the board decided. Take it from the message ("hôm qua", "thứ Hai vừa rồi", converted against today). Otherwise ask, offering today and yesterday as DD/MM/YYYY; the free-text box takes any other date.
3. **The notes and actions.** What the board said: conditions on an approval, reasons for a rejection, the changes requested, and the actions it set, each with what, who and by when. If the message does not say, ask once, as the round's open question in plain text, for example "Ban lãnh đạo có kèm điều kiện, góp ý hay việc cần làm tiếp (ai làm, khi nào) không?" or, for changes, "Ban lãnh đạo yêu cầu sửa những điểm nào?". A skip leaves the notes and actions empty; both hold only the user's words, and an action missing its owner or date keeps that part empty.
4. **Record.** Append to `decisions.md` one entry `## D-### — <short title>` (for example "Ban lãnh đạo yêu cầu sửa bản 10/11/2026") with `date` (the board's decision date), `type: board-outcome`, `text` (the decision in one plain sentence), `reason` (the board's reason as the user reported it, or "Người dùng báo lại" when none was given), `export_version` (the folder name from step 1), `outcome` (`approved`, `rejected` or `needs-changes`), `notes` (the user's words) and `actions` (one indented line per action, `  - <what> | <owner> | <when as YYYY-MM-DD>`, or `none` when the decision needs no action). Packaging writes these into the closing page (`references/core/package.md` §6). Then set `status` by the table in §2. Earlier board outcomes stay as they are: each version keeps its own history.
5. **Correcting an outcome.** If the user says the outcome just recorded was wrong (for example the board in fact approved), append a new `board-outcome` entry for the same `export_version` with the corrected `outcome` and the earlier id in `supersedes`, and set `status` from the corrected outcome. The earlier entry stays as written.
6. **Tell the user and go on**, in one or two plain sentences, by outcome:
   - `approved`: say what was recorded. Write a `next_step` such as "Gửi tài liệu cho đội kỹ thuật và báo lại khi đội kỹ thuật thẩm định chi phí" while the estimates are not tech-reviewed, otherwise "Gửi tài liệu cho đội kỹ thuật để bắt đầu". Stop.
   - `rejected`: say what was recorded, that the idea and its history stay in the folder, and that `/vibebiz:continue` can reopen it later. Write a `next_step` such as "Ban lãnh đạo chưa duyệt; mở lại nếu muốn làm lại". Stop.
   - `needs-changes`: ask whether to start on the changes now (recommended, while the meeting is fresh) or later. Now: set `status` to `clarifying` and return to `continue` §4, handing the board's notes to the router as the changes to work on first, with the event `board-changes` so it redoes the framework cards that list it (router "Frameworks" rule 9). Later or skipped: keep `needs-changes`, write a `next_step` naming the changes in plain words (for example "Sửa phần chi phí theo góp ý của ban lãnh đạo"), and stop.

Done when the decision entry is appended with its version and date and `status` follows §2, or, with the version or date missing and nobody to answer, the open question is recorded and nothing else changed.

## 4. Presented, no decision yet

On a `packaged` idea, set `status` to `presented`, record the presentation and its date in Clarifications (ask the date as in §3 step 2 when the message gives none), and write a `next_step` such as "Báo lại quyết định của ban lãnh đạo". Append no decision: nothing was decided yet. Stop.

## 5. Reopen an approved or rejected idea

Ask one confirmation through the question tool before changing anything, showing the board's latest decision with its date so the question stands on its own: reopen to work on it again (recommended, since the user asked to work on it; the history stays) or leave it as it is. On reopen:

- set `status` to `clarifying`;
- append an `answer` decision titled "Mở lại ý tưởng" with the date, the user's reason in `reason` ("Người dùng muốn làm tiếp" when none was given) and the board decision it follows, by its id, in `notes`;
- keep every earlier decision, board outcome, export set and history folder exactly as it is; `latest_export` stays.

Then return to `continue` §4. When the board's latest outcome had notes, hand them to the router as the changes to work on first. If the user chooses to leave it, or skips, change nothing and stop.

## 6. Tech review

1. **What was reviewed.** From the message, or one question if it does not say: did the tech team confirm the estimates as they are, or change some figures? Recommend the option the user's words lean to, otherwise "changed some figures", since a missed change is worse than an extra question. When figures changed, ask once, as the round's open question, which figures, their new values and what the tech team based them on.
2. **The date.** As in §3 step 2.
3. **Record.** Append a `tech-review` decision with `date`, `text` (what the tech team reviewed and concluded, in one plain sentence), `reason` (their basis, or "Người dùng báo lại"), and `notes` (who reviewed, as a role such as "trưởng nhóm kỹ thuật" unless the user named a person, and each changed figure as "trước: …, sau: …").
4. **Changed figures.** Write each new value into the requirement's cost section in place of the estimate it replaces, with the tech team's review and its date as the source, and update the business plan's figure the same way when the plan exists. The old value stays only in the decision's notes. When a new figure changes whether the idea fits the ground rules (for example it now exceeds the amount the user approves alone), say so in one sentence; the plan records the conflict at the next packaging. When figures changed, also give the router the event `tech-review` so it redoes the framework cards that list it (router "Frameworks" rule 9).
5. **Flip the flag.** When the tech team reviewed every estimate on file, set `estimate_status` to `tech-reviewed` in `coverage.md`, and in the plan's frontmatter when the plan exists (it mirrors the coverage record). When they reviewed only some, keep `not-tech-reviewed`, list what remains in the decision's notes, and say that the label stays until every estimate is reviewed. `tech-reviewed` needs a recorded review.
6. **Tell the user and go on.** Say what was recorded. When an export exists (`latest_export` is set), say that the documents already made still carry the "chưa qua kỹ thuật thẩm định" label and the next packaging drops it, and offer through the question tool to package again now (recommended) or later. Now: hand over to the `package` entry skill, whose steps call any Google Slides, Docs or Drive skill, or tell the user to type `/vibebiz:package` if you cannot start it from here. Later: write a `next_step` such as "Đóng gói lại để bỏ nhãn chưa qua kỹ thuật thẩm định". Without an export, leave `next_step` as it is. Stop unless the message also asked to resume.

Done when the `tech-review` decision is appended, every changed figure is written in place with its source, and `estimate_status` matches what was reviewed.
