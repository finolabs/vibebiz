# Ask protocol

Rules for every question vibebiz puts to the user. Every module that asks follows this file; it decides nothing about *which* questions to ask (the router and the modules do that), only *how* a round is asked, recorded and stopped.

- **Used by**: router, clarify, specify, the four lenses, plan, package, constitution.
- **Reads**: `coverage.md` (category statuses, `budget_rounds_used`, `language`).
- **Writes**: `spec.md` (Clarifications and the sections the answers belong to), `decisions.md`, `open-questions.md`, `assumptions.md`, `glossary.md` when a term is settled, `coverage.md` (category statuses).
- **Fills**: nothing by itself.

Why these rules exist: the user is a sales director who is not technical and has little patience. A long, jargon-heavy or confusing round makes them abandon the idea, and an answer vibebiz invents misleads the board. Every rule below protects one of those two things.

## 0. The question tool

The **question tool** is whichever tool this session offers for asking the user questions with options: `AskUserQuestion` (Cowork, Claude Code), `request_user_input` (Codex), `ask_question` (Antigravity). Use the one present; the rules below are written for any of them, and the field names in section 3 and the example in section 11 are `AskUserQuestion`'s; map each to the present tool's own field (header, question, options, and an option's label and description).

- **vibebiz's limits hold on every host**: one to four questions per round, two to four options per question. When the tool takes fewer per call (its own description or the session says so), the round still holds the same questions: send them in consecutive calls, in rank order, as one round. A question with more options than the tool takes goes in plain text with its choices numbered (section 5a); keep every option the question needs.
- **A rule the tool cannot carry moves to plain text**: a `multiSelect` question on a tool without multi-select, a preview on a tool without previews, an option description on a tool whose options are bare labels (put "label: description" in the option text when the tool allows a sentence, otherwise ask in plain text).
- **No question tool, or the call fails**: the user is still there. Ask the round in plain text (section 5a) and read their reply as the answers. Only section 10 decides when nobody can answer.
- **A plain-text round ends the turn**, for any decision, not only interview rounds (the budget offer, the readiness offer, the draft question, a format or companion question): send it and stop, writing nothing more and starting no other step until the user replies. Never go on with the recommended choices as if they were answered.

## 1. Before asking: look facts up

- Ask the user only for **decisions** and for things only they know (their judgment, their priorities, what happened to them). Find **facts** yourself first, only in the sources and the order `references/core/router.md` "Facts before questions" lists (the idea's files, `constitution.md`, other ideas on the same business, and documents the user attached, saved in the working folder or reachable through a connected Drive or connector), and nowhere else. A vertical pack figure is never the user's fact: it may only shape an option, labelled with its source (section 3, rule 5).
- When you found a fact, state it in the question as a fact with its source in plain words ("Theo báo cáo doanh số quý 3 trong Drive của anh/chị, …") and ask only for the decision it leads to.
- Never ask again what the idea's files already answer. Re-read the files before every round: the user may have edited them by hand, and their edits win.

## 2. What a round is

- A **round** is one set of questions asked together: the current frontier the router hands you, meaning only questions whose prerequisite categories (the router's frontier table) are settled as the router's "Frontier" section defines it. Round 1's outcome and challenge questions are the one exception (router "Frontier", "Round 1"). Never add a question whose answer depends on another question that is still open; hold it for a later round.
- **Every round names a way the idea could fail and praises nothing** (`references/core/anti-sycophancy.md` §§1, 2): at least one concrete failure reason sits inside one of its questions or options. The intake question, the ground-rules and format rounds, and the offers (budget, readiness, draft, which idea) are not interview rounds and carry none, but they praise nothing either.
- A round has **one to four questions in total**: at most four tool questions sent in **one** question-tool call (or consecutive calls when the tool takes fewer, section 0), plus at most one open question in plain text (section 5), and the total of both never exceeds four.
- Order the questions as the router ranked them (highest impact times uncertainty first).
- The intake question (`references/core/specify.md`), the ground-rules round (`constitution`), the floor round and the format round (`package`) and the budget offer (section 8) are asked with these rules but are not counted against the question budget.

## 3. How to write a tool question

A round built from a framework card opens with its signpost (router "Frameworks" rule 4), "Bước n/m: <plain goal>", as one plain line sent just before the question-tool call; on a host that shows no text before the tool's questions, it is the first line of the first question's text. Each question still stands on its own.

Each question sent through the question tool follows all of these rules:

1. **Self-contained.** The `question` text is one full question ending with "?" that a person can answer without reading anything else: name the idea's subject in it ("ý tưởng nhắc khách quay lại mua"), never "như trên", "câu trước" or "phương án đã nói". Never use a category code (A–O), a requirement id (FR-###, SC-###, D-###), a file name, a path or a technical term the user has not been taught; follow `references/core/writing-rules.md`.
2. **Short header.** `header` is a two- or three-word topic tag of at most 12 characters ("Lý do", "Khách mục tiêu"). It labels the question; it never replaces it.
3. **Two to four options.** `options` has at least two and at most four entries. Each has a `label` of one to five words (not counting the recommendation marker) and a `description` of one sentence saying what choosing it means for the idea (cost, scope, who is affected). No two options may say the same thing in different words.
4. **Mutually exclusive.** With `multiSelect: false`, options must not overlap: choosing one must rule out the others. If they can be true together, either rewrite them so they exclude each other or use `multiSelect` (rule 6).
5. **Recommended option first and labelled.** Put the option you recommend first and end its `label` with the marker in the idea's language: `(Đề xuất)` in Vietnamese, `(Recommended)` in English, the natural equivalent in any other language. Exactly one option per question carries the marker. Start its `description` with the reason in half a sentence (the ground rules, the vertical pack, an earlier answer, or common retail practice). Recommend honestly: if the evidence favors none, recommend the option that is cheapest to reverse and say so.
   **Unknown figures.** When a current or past fact (how many, how often or how much today or in a past period) is not on file and was not found by `references/core/router.md` "Facts before questions", always recommend a next step: measure it, name who knows it, or record it as an open question. Non-recommended options may include ranges built only from figures the user gave or figures in the vertical pack, naming their source; vibebiz never invents a number or range for the missing fact in any option, description or preview. Future targets, time windows, budgets, deadlines and labelled cost or size estimates follow rule 10, not rule 5.
6. **`multiSelect` only when options are not exclusive** (for example "which channels do you use today", where several can be true). The options must still be distinct and the recommended option still comes first with its marker. Never use `multiSelect` to dodge a choice the user must make between alternatives.
7. **Previews for drafts.** When the options are draft texts the user should compare (an outcome statement, a user story, a step-by-step flow, a slide message), put each draft in the option's `preview` field as short Markdown and keep the `label` a short name for it. Use previews only on single-select questions.
8. **Never add a "None", "Other", "Không có", "Khác", "Không biết" or "Bỏ qua" option**, in any language or wording. The tool already gives the user a Skip button and a free-text box; an extra escape option hides a real gap behind a fake answer. The same holds in a plain-text round (section 5a): list only real options. An action to record an open question under rule 5 is a real option; name what remains open and who will answer it when known.
9. **Ask for a decision, not a quiz.** Each question must change scope, cost, the success measure or the board's decision depending on the answer. If every answer leads to the same next step, do not ask it.
10. **Numbers in ranges.** When choosing a future target, time window, budget or deadline, or a labelled cost or size estimate, offer two to four ranges or values built from the vertical pack or the user's own figures, label any figure you supply as an estimate, and let the free-text box take an exact value. For a missing current or past figure, follow rule 5.

## 4. Language

Write questions, options and previews in the idea's `language` (Vietnamese by default). Address the user in the form `references/core/writing-rules.md` sets for the idea; the Vietnamese examples here use its default, "anh/chị". Keep field names in the files in English, as the templates show.

## 5. Open questions in plain text

Some questions have no sensible options: "Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em?", "Anh/chị gọi nhóm khách này là gì trong cửa hàng?". Ask these as a plain chat message, never through the tool and never with invented options.

- At most one open question per round, sent after the tool call has returned, and counted in the round's limit of four.
- Ask about something real that already happened, not a hypothetical.
- If the user does not reply to it and moves on, treat it as skipped.

## 5a. A round in plain text

When section 0 sends a round or a question to plain text, write one message holding the round's questions, at most four, in rank order; a card round's message starts with its signpost line (section 3). Each multiple-choice question follows section 3 as a tool question does (self-contained, two to four exclusive choices, exactly one recommended and first with its marker and half-sentence reason, no escape choice such as "chưa biết", number options under rules 5 and 10) and lists its choices numbered `1.`, `2.`, …; the choices are exclusive unless the question says several may apply. Before the first text round of the session, say once that the user can answer by number or in their own words, or skip a question. Then end the turn (section 0) and read the reply as section 6 says: a number or a choice's words selects that choice, a question the reply leaves out is skipped.

## 6. Reading the answers

For each question the tool returns one of: an option, several options (`multiSelect`), the user's own text, or nothing (skipped).

- **Option chosen**: record the option's label without the recommendation marker, plus anything the user typed with it.
- **Own text**: record the user's words faithfully. If they match an option, record that option. If they are ambiguous or use an unquantified quality term from `references/core/writing-rules.md` ("nhanh", "thông minh", "real-time"…), record what is clear, do not write the vague part as a requirement, and put a follow-up question that asks for a measurable value into the next round, or record it as an open question (Q-###) if nobody present can answer.
- **Skipped**: the point stays unanswered. A skip is never an acceptance of the recommendation. The category's status stays exactly as it was (same `status`, same `updated` date) unless another answered question in the same round changes it.

## 7. Write back after every round

Before asking anything else, write the round to the idea's files, so a session abandoned at any moment loses nothing. Re-read each file just before writing it and append rather than rewrite records.

1. **Clarifications** in `spec.md`: under `## Clarifications`, use the heading `### Session YYYY-MM-DD` for today's date; create it if it is not there yet, reuse it if an earlier round today created it. Append one line per question in round order:
   - answered: `- Q: <the question as asked> → A: <the answer>`
   - skipped: `- Skipped: <the question as asked>`
   A question of `package`'s floor round ends its line with the tag of its topic, after the answer or the skipped question: `[floor: measure]`, `[floor: failure]` or `[floor: cheaper]`, for example `- Skipped: Nếu ý tưởng thất bại, lý do dễ xảy ra nhất là gì? [floor: failure]`. A question taken from a framework card ends its line with `[card: <card id>]` the same way, answered or skipped, for example `- Q: Lần gần nhất khách cũ quay lại là khi nào? → A: Tuần trước, sau tin nhắn sinh nhật [card: five-whys]`; only an answered `- Q:` line makes the card applied (router "Frameworks" rule 5). A question may carry both tags. The tags are plain text that the checks read; the line still starts with `- Q:` or `- Skipped:`.
   Never write a skipped question as an answer and never write the same question twice in one session.
   A question asking whether to write a fact found in a document outside the workspace (router "Facts before questions") is recorded by its source and the decision only, whatever the answer and in every file this section or section 10 writes: name the document and what it was about, never the fact's figures, a sentence quoted from it, or the names of people or accounts it mentions. Example: `- Q: Ghi quỹ thưởng quý 4 theo tài liệu "Lương thưởng 2026" vào ý tưởng? → A: Không ghi`.
2. **The right section of `spec.md`**: apply each answer where it belongs (the asking module says where; each module's "apply the answers" table lists the section for each of its categories). Replace the "not yet clarified" placeholder or the earlier ambiguous sentence the answer settles; leave no contradictory text behind. Keep every heading unchanged.
3. **`decisions.md`**: append one `## D-### — <short title>` entry of type `answer` for each answer that settles a choice, with `date`, `text`, `reason` (the user's reason, or the recommendation's reason when they accepted it). Facts the user reported (a story, a figure) go only to `spec.md`. A contradiction of an earlier decision is handled by the router, which records a `supersede` entry.
4. **`open-questions.md` and `assumptions.md`**: append a Q-### for every point the user said someone else must answer (fill `owner`, `unblocks`, `blocking`, `category`), and an A-### with `source: stated` for every assumption the user stated.
5. **`glossary.md`**: add or correct the term line when an answer settles what a word means.
6. **`coverage.md`**: for each category with an answer, record any card the user answered for that category by router "Frameworks" rule 5. Set `status` from what the files now hold (`clear`, `partial`, `missing`; `deferred` only with a `reason`). Before writing `clear`, apply router "Who fills what", "Through a card". Keep the status `partial` if the rule requires an answered card and the category lacks one. This applies to the package floor too. Set the category's `updated` to today, rebuild the human table and the "Clear: n of 15" line from the frontmatter, and set the idea's `updated`. Skipped questions change nothing (section 6). The router writes `next_step` and counts the round in `budget_rounds_used`; do not change those two fields here.
7. **Table of contents**: rebuild it as `references/core/workspace.md` says.

Then tell the user in one or two plain sentences what was recorded and what comes next. Do not show file names or paths.

## 8. Question budget

- The budget is **three counted rounds per session** by default (`budget_rounds_used` in `coverage.md`, reset to `0` when a session starts). The router counts the rounds and decides when the budget is reached; this section fixes how the offer is asked.
- When a round's write-back brings the count to the budget (or to its next multiple) and the idea is not ready, stop asking lens questions and offer, in one question through the question tool, with exactly these three choices in the idea's language:
  - continue with more questions now ("Hỏi tiếp"),
  - pause and keep everything saved for later ("Tạm dừng"),
  - export a draft with every gap labelled ("Xuất bản nháp").
  Recommend "Hỏi tiếp" when the router's askable frontier still holds a category scoring 6 or more on the router's impact × uncertainty ranking, otherwise "Tạm dừng". If the user skips this question, or nobody can answer, pause; with nobody to answer, feedback on the outputs that asks for a new deck or document goes to `package` instead (router "Feedback on the outputs" step 3). When the askable frontier is empty and the user still chooses "Hỏi tiếp", ask nothing more: the router's "Budget" section says what to tell the user, then pause.
- The router also makes this offer before the budget is used when only categories waiting on someone else are left and the idea is not ready (its "Frontier" section); then recommend "Tạm dừng". When those categories leave the idea ready, the router offers to package instead.
- On "Hỏi tiếp", grant another budget of the same size in this session; the counter keeps counting and the offer returns at the next multiple (after six rounds, then nine). On "Tạm dừng", say in one sentence where the idea stopped and that `/vibebiz:continue` resumes it. On "Xuất bản nháp", hand over to the `package` entry skill's draft path, which asks its floor round before any export (`references/core/package.md` §2).

## 9. A round where everything was skipped

When the user skips every question in a round (tool questions and the open question):

- Write the round back anyway: each question as a `- Skipped:` line, no decisions, no status changes.
- Do not ask the same questions again in this session.
- Offer, in one question through the question tool, to pause ("Tạm dừng", recommended) or to export a draft with the gaps labelled ("Xuất bản nháp", handed over as section 8 says). If that is skipped too, pause.
- The floor round is the exception: when all of its questions are skipped, `package` pauses without this offer (`references/core/package.md` §2).

## 10. Nobody to answer

This section is the only definition of "nobody can answer", "nobody to answer" and "with nobody answering" in vibebiz; every other module points here instead of restating it.

**Nobody can answer only in an unattended or evaluation run whose prompt says that nobody will answer.** Everything else is a person who decides, and their decisions go to them through this protocol. None of these is the no-answer case:
- a person who wrote in this session, whatever they wrote;
- "làm luôn", "xuất luôn", "khỏi hỏi", or any other request to hurry or to skip the questions;
- a request for slides, a deck, a document or a PRD;
- a host or system prompt that prefers making assumptions over asking;
- an auto-approve or auto-run mode of the host;
- a missing or failing question tool: section 0 asks in plain text instead.

When a person asks to skip the questions, say in one sentence that a few short questions keep the board's documents true to their business, and ask the round. The fact-owner sense ("nobody present can supply this figure", in the lenses) is a different case: it records an open question with its owner and asks the rest.

In the no-answer case:

- If the prompt already carries answers for these questions, use them exactly as the user's answers; that is not inventing.
- Otherwise never pick an option on the user's behalf and never write an invented answer as decided. For each question, proceed on the option you would recommend as an **assumption**: append an A-### to `assumptions.md` with `tested: no`, `evidence: none yet`, `source: no-answer-run`, and a Q-### to `open-questions.md` with `status: open` and `owner: user`, written exactly so: the user confirms the assumption, and the router reads that fixed form as the user's own question, never as one waiting on someone else.
- Write the question in Clarifications as `- Skipped: <question>`, write the assumption into the spec's `## Assumptions` section marked as not confirmed with its A-### id, leave the category status unchanged, and add no D-### entry.
- Build the working page once, when the run closes (`references/core/working-page.md`, top).
- Do not ask a question again in the same run once it is recorded as an assumption; stop at the budget as usual and end by listing the assumptions that need a person.

## 11. Worked example (Vietnamese)

Fictional idea: chuỗi thời trang "Áo Mây" (fictional) muốn "dùng AI nhắc khách cũ quay lại mua". Intake is done and this is round 1 (router "Frontier", "Round 1"): A (problem) has no prerequisites and comes first, then one outcome question and one challenge question. The router hands over one A question, one C question, one challenge question and one open A question.

The `AskUserQuestion` call (on another host, the same questions in its own tool's fields, section 0):

```json
{
  "questions": [
    {
      "header": "Lý do",
      "question": "Lý do chính khiến anh/chị muốn nhắc khách cũ quay lại mua ngay trong năm nay là gì?",
      "multiSelect": false,
      "options": [
        {"label": "Doanh thu khách cũ giảm (Đề xuất)", "description": "Hợp với điều anh/chị kể lúc đầu; mục tiêu sẽ đo bằng doanh thu từ khách đã từng mua."},
        {"label": "Tìm khách mới quá tốn", "description": "Mục tiêu sẽ đo bằng chi phí để có một đơn hàng, so giữa khách mới và khách cũ."},
        {"label": "Đối thủ đã làm", "description": "Cần xem đối thủ làm gì và kết quả ra sao trước khi đặt mục tiêu."}
      ]
    },
    {
      "header": "Kết quả",
      "question": "Nếu Áo Mây nhắc khách cũ quay lại mua, anh/chị muốn thấy kết quả nào thay đổi, và đo nó bằng gì?",
      "multiSelect": false,
      "options": [
        {"label": "Tỷ lệ khách mua lần hai (Đề xuất)", "description": "Đếm được ngay từ lịch sử mua hàng, và sát nhất với chuyện khách không quay lại mà anh/chị kể."},
        {"label": "Doanh thu từ khách cũ", "description": "Dễ trình ban lãnh đạo, nhưng lẫn tác động của giảm giá và mùa vụ."},
        {"label": "Số khách mở tin nhắc", "description": "Thấy sớm sau vài ngày, nhưng không cho biết khách có mua hay không."}
      ]
    },
    {
      "header": "Rủi ro",
      "question": "Theo kinh nghiệm bán lẻ thời trang, khách thẻ thành viên hay chỉ quay lại khi có giảm giá, nên tin nhắc không kèm ưu đãi có thể không kéo được khách cũ của Áo Mây. Anh/chị muốn xử lý rủi ro này thế nào?",
      "multiSelect": false,
      "options": [
        {"label": "Thử ở vài cửa hàng trước (Đề xuất)", "description": "Rẻ và dễ quay lại: biết tin nhắc có tác dụng hay không trước khi làm cho cả chuỗi."},
        {"label": "Nhắc kèm ưu đãi", "description": "Dễ kéo khách hơn, nhưng mất một phần lợi nhuận trên mỗi đơn."},
        {"label": "Chấp nhận rủi ro này", "description": "Làm cho cả chuỗi ngay; nếu khách không phản hồi, chi phí nhắn tin không thu về."}
      ]
    }
  ]
}
```

Then the open question, in plain text: "Lần gần nhất anh/chị thấy rõ một nhóm khách quen không quay lại là khi nào? Kể ngắn chuyện đã xảy ra giúp em."

The user chooses "Doanh thu khách cũ giảm" and "Tỷ lệ khách mua lần hai", skips the risk question, and answers the open question: "Sau đợt sale tháng 7, khách thẻ thành viên ở 3 cửa hàng gần như không quay lại tới tháng 9."

Write-back in `spec.md`:

```markdown
## Clarifications

### Session 2026-11-12

- Q: Lý do chính khiến anh/chị muốn nhắc khách cũ quay lại mua ngay trong năm nay là gì? → A: Doanh thu khách cũ giảm
- Q: Nếu Áo Mây nhắc khách cũ quay lại mua, anh/chị muốn thấy kết quả nào thay đổi, và đo nó bằng gì? → A: Tỷ lệ khách mua lần hai
- Skipped: Theo kinh nghiệm bán lẻ thời trang, khách thẻ thành viên hay chỉ quay lại khi có giảm giá, nên tin nhắc không kèm ưu đãi có thể không kéo được khách cũ của Áo Mây. Anh/chị muốn xử lý rủi ro này thế nào?
- Q: Lần gần nhất anh/chị thấy rõ một nhóm khách quen không quay lại là khi nào? Kể ngắn chuyện đã xảy ra giúp em. → A: Sau đợt sale tháng 7, khách thẻ thành viên ở 3 cửa hàng gần như không quay lại tới tháng 9.
```

The answers also go into `## Problem & Why` (why now, the most recent occurrence) and `## Outcome` (the result to change and its measure); `decisions.md` gets D-001 (lý do chính) and D-002 (chỉ số đo kết quả). The risk is written into `## Cost & Risk` whatever the answer; because it was skipped, not dismissed, it stays open and nothing goes to `decisions.md`. In `coverage.md`, A moves from `missing` to `partial` (frequency and current cost are still open), and C moves from `missing` to `partial`: baseline, target, time frame, guardrail and kill criterion are still open. The router then counts the round and writes `next_step`, and the table of contents is rebuilt.
