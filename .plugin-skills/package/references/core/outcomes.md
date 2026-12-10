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

**When** the intent is a board outcome (the board approved, rejected or asked for changes on a presented version): follow `references/core/outcomes/board.md`.

## 4. Presented, no decision yet

On a `packaged` idea, set `status` to `presented`, record the presentation and its date in Clarifications (ask the date as in §3 step 2 when the message gives none), and write a `next_step` such as "Báo lại quyết định của ban lãnh đạo". Append no decision: nothing was decided yet. Stop.

## 5. Reopen an approved or rejected idea

Ask one confirmation through the question tool before changing anything, showing the board's latest decision with its date so the question stands on its own: reopen to work on it again (recommended, since the user asked to work on it; the history stays) or leave it as it is. On reopen:

- set `status` to `clarifying`;
- append an `answer` decision titled "Mở lại ý tưởng" with the date, the user's reason in `reason` ("Người dùng muốn làm tiếp" when none was given) and the board decision it follows, by its id, in `notes`;
- keep every earlier decision, board outcome, export set and history folder exactly as it is; `latest_export` stays.

Then return to `continue` §4. When the board's latest outcome had notes, hand them to the router as the changes to work on first. If the user chooses to leave it, or skips, change nothing and stop.

## 6. Tech review

**When** the intent is a tech review (the tech team checked the estimates): follow `references/core/outcomes/tech-review.md`.
