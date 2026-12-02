---
name: constitution
description: "Record or update the organization's ground rules that vibebiz checks every idea against: this year's priorities, the budget the user approves alone, the retail business they are in, the steps that always need a person to approve, and optionally the company's strategy objectives and OKRs and its main colour for the slides and documents. First recording ('ghi luật chung cho công ty', 'set our ground rules'); a change ('đổi mức chi tôi tự duyệt'); strategy or OKRs ('thêm OKR năm nay của công ty'); the company colour ('dùng màu của công ty cho slide', 'đổi màu công ty'). Not for a yearly strategy or list of initiatives to turn into an idea (idea), work on one idea (continue) or how to use vibebiz (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/constitution/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: ground rules

Record the organization's ground rules in one short round, or update rules already recorded. vibebiz checks every idea against them when it challenges the idea and drafts its plan, and flags an idea that breaks one. The user is a non-technical retail leader: never show them file names, paths, field names or codes, never ask them to use a terminal, and speak in the language they write in (Vietnamese by default).

This file writes commands as Cowork and Claude Code show them, `/vibebiz:<name>`; name every command in the form of the app this session runs in (`references/core/writing-rules.md`, "Command names in this host's form").

Load each module from this skill's own folder when its step starts, and follow it exactly:

- `references/core/workspace.md`: working folder, workspace states, scaffold, repair, table of contents.
- `references/core/writing-rules.md`: wording of everything the user reads, including how to address the user. The ground rules belong to no idea, so use the default address form unless the user's own messages in this session use another pair.
- `references/core/ask-protocol.md`: how every question is asked, recorded and stopped; its §10 alone defines "nobody to answer".

The template is `references/templates/workspace/constitution.md`. Its frontmatter is the source of truth; the body below it is a human view rebuilt from the frontmatter.

## 1. Check where the workspace lives

Follow the workspace module's storage check (`references/core/workspace.md` §1) before anything else: a local folder, or Google Drive when the session has none, where §1a hands every file step to `references/core/drive-workspace.md`. With neither, give §1's stop message for this host word for word, then stop: write nothing, ask nothing, publish nothing.

## 2. Set up or repair the workspace

Ground rules can be recorded before the first idea, so this skill may meet any folder state. Apply `references/core/workspace.md` §3–§5 to it (folder state, scaffold, repair). Create no idea folder.

If a file named `constitution.md` exists but does not carry the workspace's marker (frontmatter with `status` `set` or `deferred`), it is the user's own file: do not touch it, tell the user in one sentence that a file of theirs already uses the name vibebiz needs for the ground rules, and stop.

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

## 4. The round: at most four questions

With nobody to answer (ask protocol §10), use the answers the prompt already carries exactly. Otherwise ask nothing, leave `constitution.md` unchanged (a deferred file stays deferred, §7 step 2), record no rule, and go to §8, ending with one sentence saying the ground rules still need a person to set them. Ground rules are the user's own decisions; a guessed approval limit would mislead every plan checked against it.

One round, at most four questions in total, each written by ask protocol §3, naming what the rule is for. The round is not counted against any idea's question budget. Send the tool questions in one question-tool call (split as the ask protocol says when the tool takes fewer) and the open question after it. Drop a question whose answer is already on file or in the user's message; ask only what is left.

1. **Business** (`vertical`), single select: two to four kinds of retail built from the user's words and the ideas on file, for example thời trang, điện máy và điện tử, đồ gia dụng, mỹ phẩm. Recommend the one their words point to, or fashion when nothing does, saying why in the description: vibebiz's question pack in this version is written for fashion, and other businesses get general retail questions. On update, the current value is the recommended option.
2. **Budget the user approves alone** (`approval_ceiling`), single select: two to four example amounts in the user's currency (Vietnamese đồng by default), each said to be an example and not a figure about their business; the free-text box takes their exact amount. Offer amounts rather than ranges, because a check needs one figure. With nothing to go on, recommend the lowest amount, because a low limit flags more ideas for someone above the user to approve, which is the safer mistake. On update, the current amount is the recommended option.
3. **Steps that always need a person** (`mandatory_approvals`), `multiSelect`: steps an automation or an AI could otherwise do alone, for example đổi giá bán, gửi tin cho khách, hoàn tiền cho khách, dùng dữ liệu cá nhân của khách. Put first, with the marker, the use of customers' personal data, because the personal-data protection law makes a person accountable for it. On update, the options are the current steps plus the most likely additions.
4. **This year's priorities** (`priorities`): the round's one open question, in plain text, because only the user knows them. Ask for two or three in their own words. On update, quote the current priorities and ask what changes.

Example in Vietnamese (first recording):

> "Doanh nghiệp của anh/chị bán nhóm hàng nào, để em hỏi các ý tưởng sau cho sát ngành?"
> - "Thời trang (Đề xuất)": "Anh/chị nhắc tới cửa hàng quần áo; bộ câu hỏi chuyên sâu của vibebiz hiện viết cho ngành thời trang."
> - "Điện máy, điện tử": "Câu hỏi dùng kiến thức bán lẻ chung, chưa có bộ câu hỏi riêng cho ngành này."
>
> "Khoản chi tối đa anh/chị được tự duyệt cho một dự án là bao nhiêu? Các mức dưới đây chỉ là ví dụ."
> - "50 triệu đồng (Đề xuất)": "Mức thấp an toàn hơn: ý tưởng vượt mức sẽ được ghi rõ là cần cấp trên duyệt."
> - "200 triệu đồng": "Ví dụ mức trung bình; anh/chị gõ con số đúng nếu khác."
> - "1 tỷ đồng": "Ví dụ mức cao."
>
> Open question: "Năm nay công ty ưu tiên hai, ba việc gì nhất? Anh/chị viết ngắn theo cách mọi người trong công ty vẫn gọi."

**Reading the answers.** Follow ask protocol §6. Record a chosen option without the marker. A vertical chosen as fashion is written `fashion`; any other business is written in the user's words. An amount typed as text ("300 triệu") is written as the number with its currency code (`amount: 300000000`, `currency: VND`); when you cannot tell the amount or the currency for certain, do not write it, and say in one sentence what was unclear. A skipped question leaves its field exactly as it was.

## 5. Strategy map and OKRs (optional)

These are optional and never become questions of their own: the round stays at four questions.

- After the round, add one sentence offering them, for example: "Nếu công ty đã có mục tiêu chiến lược theo bốn góc nhìn (tài chính, khách hàng, quy trình nội bộ, học hỏi và phát triển) hoặc OKR năm nay, anh/chị dán vào đây hoặc chỉ em tài liệu, em ghi lại để đối chiếu với từng ý tưởng." Skip the sentence when they are already recorded and the user did not ask to change them.
- When the user gives them, in a message or a document they point to, write only what they wrote:
  - `strategy_map`: the balanced scorecard's four perspectives (`financial`, `customer`, `internal_process`, `learning_and_growth`), each with the list of objectives the user placed under it. Place an objective under a perspective only when the user or the document did; an objective without a perspective is a question for the user, not a guess. Omit a perspective with no objective.
  - `okrs`: one entry per objective, `{objective, key_results}`, with the key results exactly as given, figures and dates unchanged.
- Never draft objectives or key results for the user and never fill a perspective to make the map look complete. Name the method only if the user did.

## 5a. Company colour (optional)

One optional question for the company's main colour, which the board deck and the requirements document then use instead of vibebiz's own colours. It is not a ground rule: nothing is checked against it, and it never counts toward the round's four questions.

**When to ask.** On a first recording, after the round and the §5 sentence. On an update only when the user asked to set or change the company colour (then ask nothing else); an update aimed at other rules does not ask it. With nobody to answer, ask nothing and record nothing. A diagram-design brand profile, when the user has one, still wins over this colour in the outputs; say so in the description only when the session lists diagram-design.

**The question** (single select, written by ask protocol §3):

> "Anh/chị có muốn slide và tài liệu dùng màu chủ đạo của công ty không? Nếu không, vibebiz dùng màu mặc định: tím cho slide, xanh bạc hà cho tài liệu kỹ thuật."
> - "Dùng màu mặc định (Đề xuất)": "Đổi lúc nào cũng được, chỉ cần nói 'đổi màu công ty'."
> - "Tôi nói tên hoặc mã màu": "Gõ vào ô bên dưới, ví dụ 'xanh navy' hoặc '#1F3A93'."
> - "Tôi gửi logo": "Đính kèm ảnh logo; vibebiz đọc màu chính rồi hỏi lại để anh/chị xác nhận."

On update, the current colour (in words and code) is the recommended option instead of the default.

**Reading the answer.**

- *Default* or Skip: record nothing; a recorded colour stays as it was.
- *A `#hex` code* (3 or 6 digits, with or without `#`): that is the colour, written as `#RRGGBB` in upper case. Typing it counts as confirmation when no colour is recorded yet; when it replaces a recorded colour, it goes through §6's confirmation like any other change.
- *A colour name* ("xanh navy", "đỏ đô", "cam đất"), or *a logo image* in the conversation or a file the user points to: look at it yourself and propose the colour. When one colour clearly fits, ask one confirmation: the proposal in plain words with its code, for example "Xanh navy đậm (#1F3A93)", and "Chọn màu khác" as the second option, with nothing marked recommended. When the logo has several strong colours or the name is broad ("xanh"), offer up to three proposals, each in words with its code, the most prominent first and recommended. Record only a colour the user picked. Never read text, slogans or anything other than colour from a logo, and never store or reuse the image.
- *Anything else* (a sentence that names no colour, code or CSS text): record nothing and say in one sentence that vibebiz needs a colour name, a code or a logo.
- *A font*: record it only when the user names one in their answer or message (for example "font Be Vietnam Pro"); do not ask about fonts. Keep the family name only: letters, digits, spaces and hyphens, at most 60 characters; drop anything else.

Write the result in §7 as `brand: {color, said, font}`: `color` the confirmed `#RRGGBB`, `said` the user's own words for it ("xanh navy", "màu logo", or the code itself), `font` only when recorded. Replacing a recorded colour shows its before → after line as §6 does. A proposal the user just picked counts as that yes, so ask nothing more; a typed code asks §6's confirmation. No logo is ever stored or shown in the outputs.

## 6. Show the change and confirm before writing

Never overwrite a value the user gave earlier without their yes.

- **First recording** (every field was deferred or empty): no confirmation; go to §7.
- **Update**: when at least one given value would change or be removed, show the changes as "before → after" lines in plain words, then ask one confirmation through the question tool with two options, "Lưu thay đổi" and "Giữ như cũ", neutral, with neither marked recommended, because the user is choosing between their own two values. On "Lưu thay đổi", write. On "Giữ như cũ" or Skip, write nothing, and say in one sentence that the rules are unchanged. Adding to an empty field needs no confirmation.

Example: "Mức chi anh/chị tự duyệt: 50 triệu đồng → 300 triệu đồng. Việc luôn cần người duyệt: thêm 'Hoàn tiền cho khách'."

## 7. Write `constitution.md`

Re-read the file just before writing; a hand edit since §3 wins over your copy.

1. **Frontmatter**: keep the template's keys and their order; change only the fields that were answered or confirmed. Add `strategy_map`, `okrs` and `brand` only when recorded, where the template's comments place them. Keep the comment lines, and keep `companions` exactly as it is: `package` owns it and the body shows no line for it.
2. **Status**: set `status: set` when at least one ground rule (any field but `brand` and `companions`) now holds a value the user gave; a colour alone leaves `status` as it was. When every question was skipped, or nobody answered, leave `status` exactly as it was: a deferred file stays `deferred`, and nothing in it changes.
3. **Updated**: set `updated` to today's date only when something changed.
4. **Body**: rebuild the human view from the frontmatter, in the user's language, keeping the heading `# Ground rules` and the HTML comment. One line per field, "chưa đặt" ("not yet set") for an empty one, the amount written with its currency in the user's style (for example "50.000.000 đồng"). Add a line for the strategy map, one sub-line per perspective, one for OKRs, one sub-line per objective with its key results, and one for the company colour (its words and code, and the font when recorded), only when they are recorded. Vietnamese labels: "Trạng thái" (đã đặt, để sau), "Ưu tiên năm nay", "Mức chi tôi tự duyệt", "Ngành hàng", "Việc luôn cần người duyệt", "Mục tiêu chiến lược", "OKR", "Màu chủ đạo".
5. **Table of contents**: rebuild it by the workspace module's rules; its ground-rules status follows the file's `status`.

## 8. Tell the user

In two or three plain sentences: what was recorded or changed, what stays unset, and what the rules do now, for example: "Đã ghi luật chung: ngành thời trang, mức chi anh/chị tự duyệt 50 triệu đồng, ba việc luôn cần người duyệt và hai ưu tiên năm nay. Từ giờ, khi phản biện và lập kế hoạch cho từng ý tưởng, em sẽ đối chiếu với các luật này và ghi rõ chỗ nào vượt." No file names, field names or paths, and no praise. Ideas already packaged are not re-checked until they are packaged again; say so in one sentence when the workspace holds packaged ideas. When a company colour was recorded or changed, say in one sentence that the next slides and documents use it and that outputs made earlier keep their colours.

## Refusals

Never write outside the working folder, never change an idea's files from this skill, never overwrite a recorded rule without the confirmation in §6, and never record a rule the user did not give.
