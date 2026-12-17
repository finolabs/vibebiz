# Module: specify

After workspace setup, save the user's description in a draft requirement and coverage record. Complete intake before handing over to the router.

The intake answer is the first place the user's own form of address can show (`references/core/writing-rules.md` §4).

## 0. Save the idea before asking

### Find the description

Use the user's first substantive description, including relevant earlier messages the request refers to. Treat a request to change a specific deck or document as a description. With only a command, greeting or subjectless request to resume, ask for the idea and wait.

### Write the draft

Remember whether `specs/` held an idea folder before this action. Before asking, set provisional values (§2), create the folder (§3), fill the draft and mark gaps (§§4–5), and rebuild the table of contents (workspace §7). In `coverage.md`, set `next_step` to “Answer the opening question about the idea” (“Trả lời câu hỏi mở đầu về ý tưởng” in Vietnamese, its direct translation in other languages).

**Intake still open.** While `next_step` holds the reserved text in the idea's language, resume at §1 in the same folder. The opening question is unanswered when that text is still set and Clarifications contains no answer to the opening question. Keep the text until §7 sets the router's next step.

Settle the scope by “Scope a whole plan” below.

When first use applies, follow `references/core/workspace/first-use.md` using the folder state remembered at the start of this action.

Done when the draft is saved and the scope and first-use steps are settled or waiting for a reply.

### Scope a whole plan

For a whole plan, follow router “Two ideas in one”, “A whole plan at intake”, after §0 saved the folder. Keep the chosen or first initiative in that folder and the whole message in Input. Save the scope choice in Clarifications when answered, or the open question the router calls for when nobody answers. On split, follow the router’s creation steps using the existing folder for the first initiative. Reuse any recorded scope when returning to this step.

## 1. Ask one open intake question

Read the current intake draft.

If the user means an existing deck or document, including one referred to in the chat, use it as an intake source by router “Facts before questions” and `references/core/router/documents.md`. Save any new change request in the Input line (§4) before looking up its source. Tell the user once that vibebiz will make a new deck and leave their file unchanged. Attribute any facts the source rules let you save and keep them out of the user's verbatim input.

Settle any unresolved whole-plan scope by “Scope a whole plan” in §0.

Ask exactly one open question, in plain text (not the question tool), about the situation behind the idea: what is happening today that made the user think of it. Ask for a real, recent case, not a hypothetical, because a concrete case reveals the problem, the people and the cost far better than a description of the solution.

Example in Vietnamese:

> Trước khi đi vào giải pháp, anh/chị kể giúp em lần gần nhất chuyện này xảy ra: chuyện gì đã diễn ra, ở cửa hàng hay kênh nào, ai bị ảnh hưởng và việc đó tốn của anh/chị những gì?

- Ask no other question with the open intake question.
- The intake question is not a question round and does not count toward `budget_rounds_used`.
- When the user already described a recent case, ask for their judgment or a detail still missing about that case. Reuse any opening answer identified in §0.
- A request in the first message for a deck, slides, a document or a PRD, or "làm luôn", never waives this question while a person is present: ask it. The router handles the request after intake and the first round ("Requests for outputs").
- If nobody can answer (`references/core/ask-protocol.md` §10), do not invent a situation: continue with what is on file and record what is missing as `missing`.

On an answer, update Input and Clarifications by §4 and rebuild the table of contents before §2 asks anything further.

Done when the question is waiting for an answer, the answer is saved, or the rule for nobody to answer applies.

## 2. Set the language and the kind

Set `language` from the first description: `vi` for Vietnamese, `en` for English, otherwise its language code. Default to `vi` if unclear or mixed. Correct it if the intake answer or chosen initiative clarifies it. Use this language in all questions and outputs.

Set `kind` from the user's own words: `review` when they want to judge what something already running delivered, cost or returned, otherwise `build`. Reassess it from the intake and the chosen initiative. When saving provisionally, skip the rest of §2. Otherwise say it in one plain sentence they can correct ("Em hiểu đây là tổng kết một việc đang chạy, không phải làm việc mới."). Only when both readings are plausible, ask one question in plain words through the question tool, whose options describe the two cases ("Đánh giá việc đang chạy", "Làm một việc mới") and never show the words build or review; it is not a question round. With nobody to answer, record the likelier kind as an assumption.

Done when the language and kind are set for this draft or update.

## 3. Name the idea and create its folder

1. Write a short title (at most about eight words) in the idea's language that names the problem or the outcome in the user's own terms, for example "Nhắc khách quay lại mua lần hai". Do not name a technology the user did not choose.
2. For a new idea, number and name the folder by `references/core/workspace/new-idea-folder.md`. If the chosen folder already exists, take the next free number; never write into another idea's folder. Create its files from `templates/idea/` by the workspace module's rules.
3. For the idea saved in §0, update `title`, `language`, `kind` and `vertical` in `coverage.md` as warranted by the intake, scope choice and ground rules. Keep the folder identity by the naming module’s rule. Preserve any answers, hand edits and other records already on file.

For a new folder, fill `coverage.md` frontmatter as follows:

| Field | Value |
|---|---|
| `id`, `slug`, `title` | from step 3 |
| `language` | from step 2 |
| `vertical` | `vertical` from `constitution.md` when its status is `set`; otherwise the vertical the user named; otherwise `not yet clarified` in the idea's language |
| `kind` | from step 2 |
| `cynefin` | `complicated` as a provisional value; the router owns this field and revises it |
| `status` | `clarifying` |
| `estimate_status` | `not-tech-reviewed` |
| `budget_rounds_used` | `0` |
| `latest_export` | `null` |
| `next_step` | §0 for the early save; otherwise §7 |
| `created`, `updated`, every category's `updated` | today's date, `YYYY-MM-DD` |
| `categories` | statuses from step 5; keep `prerequisites` and `filled_by` exactly as in the template |

Done when the draft has its folder and current identity.

## 4. Draft the requirement

Write or update `spec.md`; keep every heading exactly as written in the template, in every language, because the tech team's tools rely on them.

- **Title line**: write the current title.
- **Feature Branch**: `NNN-<slug>`. **Created**: today's date. **Status**: `Draft`.
- **Input**: record the idea in the user's words: `User description: "<first message, verbatim>"`. Append the user's relevant earlier context or later changes in the same line, verbatim, if they are separate messages. Append the intake answer there too when it adds to the description. Keep the original input when the scope narrows. Do not correct, translate or summarize their words.
- **Business sections** (Problem & Why, Outcome, Alternatives, AI-fit, Cost & Risk): write what the user actually said, in the idea's language and close to their wording. After source lookup in §1, add only facts allowed by its source rules, with attribution. Every element the section's comment lists that has no answer yet is written as the phrase for "not yet clarified" in the idea's language (`chưa làm rõ` in Vietnamese, `not yet clarified` in English), so every gap is visible.
- **Numbers**: a figure the user gave gets its source (the user, today), its period when they gave one, and the label `assumed` unless they named the report or count it comes from. A baseline the user did not give is a gap, never an estimate of yours.
- **Clarifications**: append `- Q: <intake question> → A: <answer>` under today’s `### Session YYYY-MM-DD` when the user answers. Keep earlier entries and write each answer only once.
- **Spec Kit sections** (User Scenarios & Testing, Requirements, Success Criteria, Assumptions): replace the template's bracketed example placeholders with draft content or the "not yet clarified" phrase; keep the headings and subheading patterns (`### User Story 1 - <title> (Priority: P1)`, `### Edge Cases`, `### Functional Requirements`, `### Key Entities`, `### Measurable Outcomes`) and the `FR-###` and `SC-###` id formats. Draft User Story 1 from the situation the user described when they gave enough for it; otherwise leave its fields as "not yet clarified". Write a functional requirement only for behavior the user asked for; a vague quality word such as "nhanh", "thông minh" or "real-time" stays out of the requirement until the router has asked for a measurable value (`references/core/writing-rules.md`).
- Leave the HTML comments in place; later modules follow them.

Done when the draft holds the input and sourced facts available so far, with the remaining gaps marked.

## 5. Set the initial category statuses

For each category A–O (the elements are listed in the router's frontier table, `references/core/router.md`), judge it against the intake facts on file:

- `clear`: the facts on file cover every element and the category meets the router’s "Through a card" rule ("Who fills what"). Use `partial` while the rule requires an answered card and intake has none.
- `partial`: the facts on file cover some elements, or cover them all and an answered card is still required.
- `missing`: nothing yet.

For a review, read `references/core/review.md` and close the categories its §1 closes; no other category is `deferred` at intake, since that needs the user's own reason. Never mark a category `clear` because its answer seems obvious; obvious answers are where ideas go wrong. Typical intake results: A and B `partial`, sometimes C or E `partial`, the rest `missing`. Set `reason: null` for categories that are not deferred.

Then rebuild the body table of `coverage.md` from the frontmatter and update the "Clear: N of 15" line. The body is in the idea's language; frontmatter keys and values stay in English.

Done when the frontmatter and coverage table agree.

## 6. Show what is clear and what is missing

Show the user a short table, in the idea's language, with one row per category, its plain name and its status word, followed by one sentence on what comes next. Do not show codes, field names or file paths. Vietnamese names and status words:

| Category | Vietnamese name |
|---|---|
| A | Vấn đề và lý do |
| B | Người dùng và các bên liên quan |
| C | Kết quả mong muốn và cách đo |
| D | Các phương án khác |
| E | Phạm vi và cách hoạt động |
| F | Có cần AI hay không |
| G | Dữ liệu |
| H | Kết nối với hệ thống khác |
| I | Yêu cầu vận hành (số người dùng, giờ cao điểm, thiết bị) |
| J | Tình huống ngoại lệ và lỗi |
| K | Rủi ro và tuân thủ |
| L | Thay đổi trong tổ chức |
| M | Chi phí, nguồn lực và lợi ích |
| N | Thuật ngữ |
| O | Dấu hiệu hoàn thành |

Status words: `clear` → "Đã rõ", `partial` → "Rõ một phần", `missing` → "Chưa có". Keep the table to the fifteen rows; no commentary per row.

Done when the user sees the fifteen statuses and the next action.

## 7. Set the next step and hand over

1. Write `next_step` in the idea's language: one short action naming the first topic the router will ask about, for example "Trả lời vòng câu hỏi đầu tiên về vấn đề và người bị ảnh hưởng". The router overwrites it after every round.
2. Set `updated` to today and rebuild the table of contents by the workspace module's rules.
3. Read `references/core/working-page.md` and make the idea's working page by its §4. Its link goes out with the first question. With nobody to answer, the page is made once instead, when the run closes (router "Close the run").
4. Hand over to the router to start the first round. If the intake already shows two independent problems, the router proposes the split before its first round.

Done when the next step and table of contents are current and the router has the idea.
