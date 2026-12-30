# Know-how: data, systems and words

Open this when the current question is about the data the idea needs, the systems it works with, or what a word means. Most of it matters only to the people who build the idea: ask about it before the recommendation only when the answer could change the advice; the rest waits until the owner chooses the requirements document.

`references/core/advise.md` §3 decides what to ask and `references/core/ask-protocol.md` how.

## 1. What to find out

Each item is a business fact or decision, never a technical design.

**Data.** For each thing the idea keeps or uses (customer, order, product, store, voucher, message…):
- what it is in the user's words and the few facts kept about it (for a customer: phone number, member tier, last purchase date);
- how one is told apart from another (is a customer who buys online and in store the same customer, and by what: phone number, member card);
- where the data comes from today, who owns it (a role, such as "phòng CRM"), and how trustworthy it is (complete, out of date, duplicated);
- the states it moves through when that matters (a voucher: issued, used, expired);
- rough volume in plain numbers (how many customers, orders per day), with source, period and a measured or assumed label.

**Connected systems.** For each system the idea must work with (point of sale, ERP, marketplaces, chat apps such as Zalo, logistics, the loyalty program):
- what goes in or out and in which direction, in business words ("lấy lịch sử mua từ máy bán hàng", "gửi tin qua Zalo OA");
- how fresh it must be, as a number ("cập nhật mỗi đêm", "trong 15 phút");
- what happens for the user when that system is unavailable;
- who owns the system or the vendor relationship.
An idea whose chosen alternative needs no system (for example "fix the process") has nothing to integrate: write that sentence in Requirements with the D-### that chose the alternative.

**Words.** Every word the idea relies on has one meaning shared by everyone:
- business words the user uses that people in the company may read differently ("khách VIP", "khách quay lại", "tồn kho", "đơn hoàn");
- two words used for the same thing in the idea's files (choose one);
- unquantified quality words from the writing rules' list, which must become a number or an open question.

## 2. Before asking

- Look facts up first (ask protocol, section 1): data sources, system names and volumes are often in the workspace or the user's connected documents. Ask only for the decision or the confirmation.
- What is about how to build (which database, which vendor's interface, which programming method) belongs to the tech team: it goes to `open-questions.md` with them as owner, and only if it blocks a business decision.

## 3. Write each question

Spec Kit's `clarify` asks one question at a time in text with a lettered table; vibebiz asks a batch through the question tool (ask protocol section 0). Keep upstream's quality rules and adapt the form:

- **A real question, not a label.** The `question` text is a full question ending with "?" that makes sense alone. A topic name ("Nguồn dữ liệu khách hàng"), a category code or a requirement id is never a question; the topic goes in `header`.
- **The stake in the options.** Upstream adds a "why it matters" line; here each option's `description` says what choosing it means for the idea, and the recommended option's description starts with why you recommend it.
- **Recommended first.** Choose the recommendation from the ground rules, the vertical pack, earlier answers and common retail practice, and put it first with the marker the ask protocol defines.
- **Short answers become options or open text.** Where upstream would ask for a short free answer, offer two to four options under ask protocol rules 5 and 10 and let the free-text box take anything else. Where no sensible options exist ("Ai đang giữ danh sách khách thành viên?"), use the round's one open question in plain text.
- **Everyday words.** No "API", "schema", "entity", "đồng bộ dữ liệu" or similar unless explained in the same sentence. Say "máy bán hàng ở cửa hàng" rather than "POS", "danh sách khách hàng" rather than "bảng khách hàng".

Examples:

- Data: "Khi một khách vừa mua ở cửa hàng vừa mua trên website, anh/chị muốn hệ thống coi đó là một khách hay hai khách?" with options "Một khách, nhận theo số điện thoại (Đề xuất)", "Hai khách riêng".
- Systems: "Lịch sử mua hàng ở cửa hàng cần được cập nhật vào danh sách nhắc khách nhanh đến mức nào?" with options "Mỗi đêm (Đề xuất)", "Trong vòng 1 giờ", "Ngay khi khách thanh toán".
- Words: "Trong ý tưởng nhắc khách quay lại, \"khách VIP\" nghĩa là khách như thế nào?" with options built from the user's member tiers.

## 4. Apply each answer to the spec

After the ask protocol's write-back (its section 7), each answer goes where it belongs:

| What the answer settles | Where it goes in `spec.md` |
|---|---|
| An entity, its key facts, how one is told apart, its states, its volume | `### Key Entities`: one bullet per entity, `**<name>**: <what it is, key facts, relationships>`, in the user's words; add or update, never duplicate |
| Where data comes from, who owns it, how good it is | the entity's bullet in Key Entities; a doubt about quality also becomes an A-### and a line in `## Assumptions` |
| What the idea must receive from or send to another system, and how fresh | `### Functional Requirements`: a new `FR-###` with the next free number ("Hệ thống PHẢI lấy lịch sử mua từ máy bán hàng mỗi đêm"); never reuse a number |
| What the idea relies on another system or team to provide | `## Assumptions`, and an A-### with `source: stated` |
| What happens when the other system is down | `### Edge Cases` |
| The meaning of a term | `glossary.md` as `- **<term>**: <plain-language meaning>`, sorted alphabetically; then use that one term across `spec.md`, adding "(trước đây gọi là \"X\")" once where the old word was used |
| A vague quality word turned into a number | the requirement or success criterion that used it (`### Functional Requirements` or `### Measurable Outcomes`), with the number and its source, period and label |

Rules for every edit:

- Replace the placeholder, the "not yet clarified" text or the ambiguous sentence the answer settles; do not leave the old and new versions side by side.
- Keep each edit short and testable; do not add narrative.
- Do not reorder sections and do not add, rename or translate headings. The only heading to add is `### Session YYYY-MM-DD` under `## Clarifications`, and only when today's is missing.
- Every number you write carries its source, period and a measured or assumed label; never invent a figure to fill a gap.
- A skipped question changes nothing here (its `- Skipped:` line in Clarifications is the only trace).

## 5. Check the files agree

After every write, check and fix:

- Clarifications has exactly one line per question asked this session, answered or skipped, with no duplicates.
- No placeholder, "not yet clarified" text or `[NEEDS CLARIFICATION]` marker remains for a point that was answered.
- No earlier sentence contradicts a new answer. Search `spec.md` for every mention of each answered point (a figure's period, a name, a count) and update each one, including success criteria and the `## Assumptions` lines. `assumptions.md` is append-only: for an A-### the answer settles, fill in only its `tested` and `evidence` fields.
- One term per meaning across `spec.md` and `glossary.md`.
- Headings are unchanged and `coverage.md`'s table matches its frontmatter.
