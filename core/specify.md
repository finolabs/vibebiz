# Module: specify

After workspace setup, save the user's description in a draft requirement and coverage record. Complete intake before handing over to the router.

The intake answer is the first place the user's own form of address can show (`references/core/writing-rules.md` §4).

## 0. Save the idea before asking

### Find the description

Use the first substantive description and relevant earlier chat. A named idea to resume or a request to change a specific deck or document supplies a subject. With only a command, greeting or subjectless resume request, ask what idea they want to work on and wait before workspace setup.

### Write the draft

Remember whether `specs/` or the local index listed an idea before this action. Set provisional values (§2), create the folder (§3), and write the draft and coverage (§§4–5). In `coverage.md`, set `next_step` to “Answer the opening question about the idea” (“Trả lời câu hỏi mở đầu về ý tưởng” in Vietnamese, its direct translation in other languages).

For a restart, record its origin by `references/core/workspace/missing-idea.md`.

Rebuild the table of contents (workspace §7) and read any supplied deck or document by “Read the source” in §1.

Before any intake question, say in one plain sentence where the draft was saved and that it contains the user's words, including relevant earlier chat carried forward. Name `vibebiz/` in that sentence when it became the local root.

**Intake still open.** While `next_step` holds the reserved text, resume in the same folder at §2 if Clarifications has the opening answer, otherwise at §1. Skip the resume summary. Only §7 replaces the marker.

Settle the scope by “Scope a whole plan” below.

When first use applies, follow `references/core/workspace/first-use.md` using the workspace state remembered at the start of this action.

Done when the draft is saved and the scope and first-use steps are settled or waiting for a reply.

### Scope a whole plan

For a whole plan, follow router “Two ideas in one”, “A whole plan at intake”. Save the chosen initiative in Clarifications, or in the scope question when nobody answers. On split, use the saved folder for the first initiative. Once recorded, reuse that scope: only that initiative supplies facts, the opening case and the router's two-problem check. Revise the provisional draft and coverage (§§4–5) before asking further, keeping the full Input.

## 1. Complete the opening intake

Read the current intake draft.

Settle any unresolved whole-plan scope by “Scope a whole plan” in §0.

Use “Read the source” below if the source has yet to be read in this run. Attribute permitted facts within the settled scope outside verbatim Input.

If the user already gave a real, recent case, record it as the opening answer in Clarifications (§4), rebuild the table of contents and go to §2.

Otherwise, with a person present, ask exactly one open question in plain text about the real, recent situation behind the idea. A concrete case reveals the problem, people and cost.

Example in Vietnamese:

> Trước khi đi vào giải pháp, anh/chị kể giúp em lần gần nhất chuyện này xảy ra: chuyện gì đã diễn ra, ở cửa hàng hay kênh nào, ai bị ảnh hưởng và việc đó tốn của anh/chị những gì?

- Ask no other question with the open intake question.
- The intake question is not a question round and does not count toward `budget_rounds_used`.
- A request for a deck, slides, a document or a PRD, or "làm luôn", never waives the opening question. The router handles the request after intake and the first round ("Requests for outputs").
- If nobody can answer (`references/core/ask-protocol.md` §10), do not invent a situation: continue with what is on file and record what is missing as `missing`.

On an answer, update Input and Clarifications by §4 and rebuild the table of contents before §2 asks anything further.

Done when the question is waiting for an answer, the answer is saved, or the rule for nobody to answer applies.

### Read the source

For a supplied deck or document, save the change request and source reference in Input before lookup. Use the host's read tools or skills, including Google Slides and Docs, by router “Facts before questions” and `references/core/router/documents.md`. Say once that vibebiz will make a new deck and leave the supplied file unchanged.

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
- **Input**: record the idea in the user's words: `User description: "<first message, verbatim>"`. Append relevant earlier chat and later changes or output requests in the same line, verbatim. Append the intake answer when it adds to the description. Keep the original input when the scope narrows. Do not correct, translate or summarize their words. In Input also record any supplied deck or document reference (title, filename, link or ID as supplied).
- **Business sections** (Problem & Why, Outcome, Alternatives, AI-fit, Cost & Risk): write what the user actually said, in the idea's language and close to their wording. After source lookup in §1, add only facts allowed by its source rules, with attribution. Every element the section's comment lists that has no answer yet is written as the phrase for "not yet clarified" in the idea's language (`chưa làm rõ` in Vietnamese, `not yet clarified` in English), so every gap is visible.
- **Numbers**: a figure the user gave gets its source (the user, today), its period when they gave one, and the label `assumed` unless they named the report or count it comes from. A baseline the user did not give is a gap, never an estimate of yours.
- **Clarifications**: when §1 has an opening answer, append `- Q: <intake question> → A: <answer>` under today’s `### Session YYYY-MM-DD`. For a real, recent case supplied in the description, label Q “Opening intake (answered in the description)” in the idea's language and quote the user's case in A. Keep earlier entries and write each answer only once.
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

1. Preserve any request for an output by the router's intake handoff rule. Write `next_step` in the idea's language as one short action naming the first interview topic.
2. Set `updated` to today and rebuild the table of contents by the workspace module's rules.
3. Read `references/core/working-page.md` and make the idea's working page by its §4. Its link goes out with the first question. With nobody to answer, the page is made once instead, when the run closes (router "Close the run").
4. Hand over to the router to start the first round. If the intake already shows two independent problems, the router proposes the split before its first round.

Done when the next step and table of contents are current and the router has the idea.
