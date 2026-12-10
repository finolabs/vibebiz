---
name: constitution
description: "Record or update the organization's ground rules that vibebiz checks every idea against: this year's priorities, the budget the user approves alone, the retail business they are in, the steps that always need a person to approve, and optionally the company's strategy objectives and OKRs and its main colour for the slides and documents. First recording ('ghi luật chung cho công ty', 'set our ground rules'); a change ('đổi mức chi tôi tự duyệt'); strategy or OKRs ('thêm OKR năm nay của công ty'); the company colour ('dùng màu của công ty cho slide', 'đổi màu công ty'). Not for a yearly strategy or list of initiatives to turn into an idea (idea), work on one idea (continue) or how to use vibebiz (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/constitution/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: ground rules

Record the organization's ground rules in one short round, or update rules already recorded. vibebiz checks every idea against them when it challenges the idea and drafts its plan, and flags an idea that breaks one. The user is a non-technical retail leader; everything they read follows `references/core/writing-rules.md`. The ground rules belong to no idea, so use the default address form unless the user's own messages in this session use another pair.

Load each module a step names, from this skill's own folder, when that step starts, and follow it exactly.

The template is `references/templates/workspace/constitution.md`. Its frontmatter is the source of truth; the body below it is a human view rebuilt from the frontmatter.

## 1. Check where the workspace lives

Run the storage check (`references/core/workspace.md` §1) first; when it stops, stop.

Done when the run has a local folder or a Drive workspace, or the check's stop message was given and nothing was written.

## 2. Set up or repair the workspace

Ground rules can be recorded before the first idea, so this skill may meet any folder state. Apply `references/core/workspace.md` §3–§5 to it (folder state, scaffold, repair). Create no idea folder.

If a file named `constitution.md` exists but does not carry the workspace's marker (frontmatter with `status` `set` or `deferred`), it is the user's own file: do not touch it, tell the user in one sentence that a file of theirs already uses the name vibebiz needs for the ground rules, and stop.

Done when the workspace exists and no idea folder was created, or the user was told their own file was left alone and the run stopped.

## 3. Read what is recorded

Re-read `constitution.md` now; the user may have edited it by hand, and hand edits win. Note for each field whether it holds a value the user gave:

- `priorities`, `mandatory_approvals`: given when the list is not empty.
- `approval_ceiling`: given when `amount` is a number.
- `vertical`: given only when `status` is `set` (while deferred it holds the template's default, `fashion`, which nobody chose).
- `strategy_map`, `okrs`: given when present with at least one objective.
- `brand`: given when `brand.color` is present.

Then look facts up before asking (ask protocol §1): the user's message, documents they pointed to or attached, and the ideas already in `specs/` (their `vertical`, the business they describe). A priority list, an approval limit or company objectives the user already stated or attached are facts to propose, not questions to ask from scratch. Read only; send nothing anywhere.

Decide the mode:

- **Colour only**: the user asked only to set or change the company colour ("đổi màu công ty"), whatever `status` is. Go straight to §5a, ask nothing else, then §6 and §7; a deferred file stays deferred.
- **First recording**: `status` is `deferred`. Ask the round in §4.
- **Update**: `status` is `set`. When the user named what to change ("đổi mức tự duyệt thành 300 triệu"), ask only about that field, or nothing when their words already give the new value. When they did not say, ask the round in §4 with each question showing the current value and keeping it as the recommended option.

Done when every field is marked given or not and one mode is chosen.

## 4. The round: at most four questions

With nobody to answer (ask protocol §10): record only the answers the prompt carries, exactly; when it carries none, leave `constitution.md` unchanged (a deferred file stays deferred, §7 step 2), record no rule, and go to §8, ending with one sentence saying the ground rules still need a person to set them. Ground rules are the user's own decisions; a guessed approval limit would mislead every plan checked against it.

One round, at most four questions in total, each written by ask protocol §3, naming what the rule is for. The round is not counted against any idea's question budget. Send the tool questions in one question-tool call (split as the ask protocol says when the tool takes fewer) and the open question after it. Drop a question whose answer is already on file or in the user's message; ask only what is left.

1. **Business** (`vertical`), single select: two to four kinds of retail built from the user's words and the ideas on file, for example thời trang, điện máy và điện tử, đồ gia dụng, mỹ phẩm. Recommend the one their words point to, or fashion when nothing does, saying why in the description: vibebiz's question pack in this version is written for fashion, and other businesses get general retail questions. On update, the current value is the recommended option.
2. **Budget the user approves alone** (`approval_ceiling`), single select: two to four example amounts in the user's currency (Vietnamese đồng by default), each said to be an example and not a figure about their business; the free-text box takes their exact amount. Offer amounts rather than ranges, because a check needs one figure. With nothing to go on, recommend the lowest amount, because a low limit flags more ideas for someone above the user to approve, which is the safer mistake. On update, the current amount is the recommended option.
3. **Steps that always need a person** (`mandatory_approvals`), `multiSelect`: steps an automation or an AI could otherwise do alone, for example đổi giá bán, gửi tin cho khách, hoàn tiền cho khách, dùng dữ liệu cá nhân của khách. Put first, with the marker, the use of customers' personal data, because the personal-data protection law makes a person accountable for it. On update, the options are the current steps plus the most likely additions.
4. **This year's priorities** (`priorities`): the round's one open question, in plain text, because only the user knows them. Ask for two or three in their own words. On update, quote the current priorities and ask what changes.

A worked example of the round in Vietnamese: `references/core/examples/constitution.md`.

**Reading the answers.** Follow ask protocol §6. Record a chosen option without the marker. A vertical chosen as fashion is written `fashion`; any other business is written in the user's words. An amount typed as text ("300 triệu") is written as the number with its currency code (`amount: 300000000`, `currency: VND`); when you cannot tell the amount or the currency for certain, do not write it, and say in one sentence what was unclear. A skipped question leaves its field exactly as it was.

Done when every field the round asked holds its answer read by these rules, or stays as it was after a skip or an unclear amount.

## 5. Strategy map and OKRs (optional)

These are optional and never become questions of their own: the round stays at four questions.

- After the round, add one sentence offering them, for example: "Nếu công ty đã có mục tiêu chiến lược theo bốn góc nhìn (tài chính, khách hàng, quy trình nội bộ, học hỏi và phát triển) hoặc OKR năm nay, anh/chị dán vào đây hoặc chỉ em tài liệu, em ghi lại để đối chiếu với từng ý tưởng." Skip the sentence when they are already recorded and the user did not ask to change them.
- **When** the user gives them, in a message or a document they point to: record them by [okrs.md](okrs.md).

Done when the offer sentence was added or rightly skipped, and anything the user gave was recorded by `okrs.md`.

## 5a. Company colour (optional)

One optional question for the company's main colour, which the board deck and the requirements document then use instead of vibebiz's own colours. It is not a ground rule: nothing is checked against it, and it never counts toward the round's four questions.

**When to ask.** On a first recording, after the round and the §5 sentence. On an update only when the user asked to set or change the company colour (then ask nothing else); an update aimed at other rules does not ask it. With nobody to answer, ask nothing and record nothing. A diagram-design brand profile, when the user has one, still wins over this colour in the outputs; say so in the description only when the session lists diagram-design.

**The question** (single select, written by ask protocol §3):

> "Anh/chị có muốn slide và tài liệu dùng màu chủ đạo của công ty không? Nếu không, vibebiz dùng màu mặc định: tím cho slide, xanh bạc hà cho tài liệu kỹ thuật."
> - "Dùng màu mặc định (Đề xuất)": "Đổi lúc nào cũng được, chỉ cần nói 'đổi màu công ty'."
> - "Tôi nói tên hoặc mã màu": "Gõ vào ô bên dưới, ví dụ 'xanh navy' hoặc '#1F3A93'."
> - "Tôi gửi logo": "Đính kèm ảnh logo; vibebiz đọc màu chính rồi hỏi lại để anh/chị xác nhận."

On update, the current colour (in words and code) is the recommended option instead of the default.

**Reading the answer.** *Default* or Skip records nothing, and a recorded colour stays as it was. **When** the answer is anything else (a code, a colour name, a logo, a font, or text naming none): read it by [colour-answer.md](colour-answer.md).

Done when a colour the user confirmed is ready for §7, or nothing is recorded.

## 6. Show the change and confirm before writing

A value the user gave earlier changes only with their yes.

- **First recording** (every field was deferred or empty): no confirmation; go to §7.
- **Update**: when at least one given value would change or be removed, show the changes as "before → after" lines in plain words, then ask one confirmation through the question tool with two options, "Lưu thay đổi" and "Giữ như cũ", neutral, with neither marked recommended, because the user is choosing between their own two values. On "Lưu thay đổi", write. On "Giữ như cũ" or Skip, write nothing, and say in one sentence that the rules are unchanged. Adding to an empty field needs no confirmation.

Example: "Mức chi anh/chị tự duyệt: 50 triệu đồng → 300 triệu đồng. Việc luôn cần người duyệt: thêm 'Hoàn tiền cho khách'."

Done when every change to a given value has the user's yes, or nothing will be written.

## 7. Write `constitution.md`

Re-read the file just before writing; a hand edit since §3 wins over your copy.

1. **Frontmatter**: keep the template's keys and their order; change only the fields that were answered or confirmed. Add `strategy_map`, `okrs` and `brand` only when recorded, where the template's comments place them. Keep the comment lines, and keep `companions` exactly as it is: `package` owns it and the body shows no line for it.
2. **Status**: set `status: set` when at least one ground rule (any field but `brand` and `companions`) now holds a value the user gave; a colour alone leaves `status` as it was. When every question was skipped, or nobody answered, leave `status` exactly as it was: a deferred file stays `deferred`, and nothing in it changes.
3. **Updated**: set `updated` to today's date only when something changed.
4. **Body**: rebuild the human view from the frontmatter, in the user's language, keeping the heading `# Ground rules` and the HTML comment. One line per field, "chưa đặt" ("not yet set") for an empty one, the amount written with its currency in the user's style (for example "50.000.000 đồng"). Add a line for the strategy map, one sub-line per perspective, one for OKRs, one sub-line per objective with its key results, and one for the company colour (its words and code, and the font when recorded), only when they are recorded. Vietnamese labels: "Trạng thái" (đã đặt, để sau), "Ưu tiên năm nay", "Mức chi tôi tự duyệt", "Ngành hàng", "Việc luôn cần người duyệt", "Mục tiêu chiến lược", "OKR", "Màu chủ đạo".
5. **Table of contents**: rebuild it by the workspace module's rules; its ground-rules status follows the file's `status`.

Done when the file reads back with only the answered or confirmed fields changed, and the table of contents is rebuilt.

## 8. Tell the user

In two or three plain sentences: what was recorded or changed, what stays unset, and what the rules do now (example: `references/core/examples/constitution.md`). No file names, field names or paths, and no praise. Ideas already packaged are not re-checked until they are packaged again; say so in one sentence when the workspace holds packaged ideas. When a company colour was recorded or changed, say in one sentence that the next slides and documents use it and that outputs made earlier keep their colours.

Done when the user has that summary and nothing else was asked.

## Refusals

This skill writes only `constitution.md` and the table of contents, inside the working folder; every rule it records is one the user gave.
