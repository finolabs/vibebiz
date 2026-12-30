# Know-how: how it would work

Open this when the current question is about how the work runs today and after, which way to do it, whether a rule, an automation or AI is the right tool, what to do first, what can go wrong in use, or whose work changes. Use the part the question needs; nothing here is a list to complete.

`references/core/advise.md` §3 decides what to ask and `references/core/ask-protocol.md` how. A question about how to build (which database, which programming method) belongs to whoever builds it.

## 1. Sketch the option in view

Sketch the option the user chose, or the one you now favour, not the user's first idea:

- **Fix the process**: the journeys are the new routine (who does what, when, with which list or report). The AI-fit check usually ends at "a rule" or "no system needed"; write that.
- **Buy**: the journeys describe how staff use the bought product in the user's stores; what the product must do becomes requirements to check vendors against.
- **Build**: the journeys describe the new system.
- **Do nothing**: there is nothing to sketch. Write in the first user story's place that the idea was not taken forward, with the D-### id.

Keep it as light as the decision needs: one journey is enough to choose a course. The rest is for the people who build it.

## 2. Before and after

Draft both journeys from the files as short numbered steps, each naming who acts (customer, store staff, store manager, online team, warehouse, head office), for example:

- Hiện nay: 1. Hết đợt sale, cửa hàng không liên hệ lại khách. 2. Phòng CRM xuất danh sách khách thẻ thành viên mỗi quý. 3. Không ai kiểm tra khách nào đã quay lại.
- Sau khi có: 1. Mỗi sáng thứ Hai, danh sách khách chưa quay lại sau 60 ngày được gửi cho từng cửa hàng. 2. Nhân viên gửi tin nhắc qua Zalo theo mẫu đã duyệt. 3. Cửa hàng trưởng xem số khách đã quay lại mỗi tuần.

Show the future journey as option previews when there are real variants to choose between (ask protocol, rule 7); otherwise state it in the view and let the user correct it. Write both journeys into the first user story's description, then the diagram brief (section 8). It is drawn as a swimlane (one lane per role) or, when only one role acts, a flowchart.

## 3. More than one way to do it

When the way of doing it could change the cost, the result or the risk, describe genuinely different ways to deliver the chosen option, for example for win-back reminders: staff send reminders by hand from a weekly list; the reminders are sent automatically on fixed dates; a model predicts which customers are about to leave and only those are contacted. For each, give the effect on the result, a rough size (small, medium or large, labelled as an estimate) and the main risk. Recommend the simplest one that reaches the target, and say why. Record the choice as an `answer` decision whose `notes` list the ways not chosen and why.

**What it will not do.** List it in plain words. Ask only when leaving something out changes the board's decision (for example "chỉ cửa hàng, chưa làm kênh online").

## 4. A first step that stands alone

User story P1 must deliver value and be demonstrable on its own, even if nothing after it is ever built: someone can see it work in one store or for one customer group, and the result can move. Test it: if P2 were cancelled, would P1 still be worth what it costs? If not, cut or reorder until it is. Typical first steps are the manual or rule-based version in a few stores. When nobody can know the result in advance, keep it small enough to run as the test (`references/core/lenses/challenge.md` section 5).

## 5. A rule, an automation or AI

Run this when the idea involves AI or the user expects it to, in this order, and stop at the first answer that reaches the result. Otherwise write one line saying AI is not involved and why. A user who already says "dùng AI" has stated a preference, not the answer: run steps 1 and 2 as well, write in `## AI-fit` what a rule and an automation would do and why each is or is not enough, and record AI as the decision only when the user chose it after seeing that comparison. Until then the preference is an assumption, never a D-### entry. The simplest tool that works is the right one: it is cheaper, easier to explain to staff and easier to check.

1. **Is a rule enough?** If the right action can be written as a fixed rule that gives the same answer every time ("khách không mua sau 60 ngày thì nhắc", "tồn dưới 3 cái thì báo"), it is a rule. No AI.
2. **Is an automation enough?** If the work is a repeated sequence of steps without judgment (export a list, send a message, fill a report, move data from one place to another), it is an automation. No AI.
3. **Is AI required?** Only when the task needs judgment on varied input that a rule cannot cover: reading free text or images, predicting who will do what, choosing among many options for each customer or product. Then answer the next three:
   - **Data**: what it learns or reads from, whether that data exists today, how much, how good, and who owns it. Use the matching pattern in `references/packs/ai-patterns-retail/` for what is usually needed (its `data_needed`), the usual cost (`rough_cost`), the usual risks (`risks`), where it has been done before (`prior_art`) and whether the pattern is typically a rule, an automation or AI (`fit`). Say plainly when the user's data falls short of the pattern's needs.
   - **Cost of an error**: what happens when the AI is wrong (a wrong size suggested, a message to a customer who already bought, a markdown too deep), who carries the cost, and how often an error is acceptable. Ask for the acceptable error as a number, never "chính xác".
   - **Human approval points**: where a person checks before the result reaches a customer or changes money, stock or prices. Include every step listed in the ground rules' `mandatory_approvals`. Recommend an approval point wherever an error reaches a customer or costs money and cannot be undone.

When no pattern in the catalog matches, say so, use the three questions above without the catalog's figures, and add an open question for whoever will build it about data and cost. Never quote a pattern's cost as the user's cost: it is an estimate, labelled "estimate".

Example question when the files leave a real choice:

"Với ý tưởng nhắc khách cũ quay lại mua, anh/chị muốn chọn khách cần nhắc theo cách nào?"
- "Theo quy tắc ngày mua (Đề xuất)": "Đủ để bắt đầu và dễ kiểm tra: nhắc mọi khách không mua sau 60 ngày; không cần AI."
- "Để AI dự đoán khách sắp rời": "Nhắc ít khách hơn nhưng cần lịch sử mua đủ dài và sạch; khi AI đoán sai, khách trung thành bị bỏ sót."

The check is drawn as a decision flowchart; the package step writes that brief.

## 6. In use

- **Conditions**, in plain words with numbers: how many people use it and where; how many customers it touches per day or month; peak times (sale days, Lunar New Year, evenings); internet quality and the devices staff actually use; how long a stop is acceptable, and what staff do meanwhile.
- **What can go wrong and what happens then**: missing or wrong data, the customer does not respond or refuses, stock runs out, a store is offline, the same customer appears twice, a sale period changes the pattern, a person does not do their step. For fashion, draw the sale and promotion cases from the pack's `promotions.md` and the stock and size cases from its `drivers.md`.
- **Whose work changes**: what they do differently, the training they need, the targets or bonuses that must change so they do it, and who loses work, authority or information.

## 7. How it is written

| What is settled | Where it goes in `spec.md` |
|---|---|
| a journey and its priority | `## User Scenarios & Testing`: one `### User Story N - <title> (Priority: PN)` per journey, in priority order, using the template's fields. The description holds the journey in plain words; for P1 it holds both "Hiện nay" and "Sau khi có" step lists. "Why this priority" says why it comes in this order; "Independent Test" says how it can be shown working on its own. Leave **Acceptance Scenarios** as "not yet clarified" until section 6 of `references/core/lenses/outcome.md` fills them |
| the chosen approach | the P1 description names it with its D-### id; the two not chosen stay in that decision's `notes` |
| a capability a journey needs | `### Functional Requirements`: a new `FR-###` with the next free number, testable, no vague words; never reuse a number |
| out of scope | the last line of `## User Scenarios & Testing` before `### Edge Cases`, as "Ngoài phạm vi: …" |
| rule, automation or AI; data; cost of an error; approval points | `## AI-fit`, one short paragraph or list per point; when AI is not involved, one line saying so and why |
| data that does not exist yet or an owner nobody knows | `## AI-fit`, and an open question with an owner |
| users, volumes, peak times, devices, store conditions, acceptable delay | `### Functional Requirements` as `FR-###` with the number, unit and source |
| what can go wrong and what happens then | `### Edge Cases`, one line per case: the situation, then what happens |
| whose work changes, training, changed targets, who loses work or authority | `## Cost & Risk`, in its organizational change part |
| any premise the user states | `assumptions.md` with `source: stated`, and the spec's `## Assumptions` with its A-### id |

Replace the "not yet clarified" text or the placeholder the answer settles, including the template's example stories and requirements once real ones exist; leave no contradictory sentence behind; keep every heading and add only the user story headings the template's pattern provides; every number carries source, period and a measured or assumed label.

## 8. The journey diagram brief

When the current and future journeys are written, create or update the journey brief in the idea's `diagrams/` folder. Use the next free two-digit number, or the existing journey brief's number if one is there; never create a second journey brief. Write it as:

```markdown
---
message: "<the takeaway in the idea's language, e.g. Sau thay đổi, cửa hàng gọi lại khách chưa quay lại mỗi tuần thay vì mỗi quý>"
type: swimlane            # or flowchart when only one role acts
source_fields:
  - "spec.md: User Story 1 (Hiện nay, Sau khi có)"
placement: "board slide 5; tech view, user journeys"
rendered: none
rendered_with: none
---

Lanes or steps, before and after, copied from the spec in the idea's language.
```

- `rendered` and `rendered_with` stay `none` here. The package step asks the diagram-design companion to render the brief and then fills `rendered` with the file name and `rendered_with` with both versions, for example `vibebiz 0.1.0, diagram-design 1.0.0`. Without diagram-design both stay `none`, and the package module §5 "Without diagram-design" says who draws them then.
- When an answer changes a journey, update the brief's body and message in the same round and set `rendered` and `rendered_with` back to `none`, so the stale picture is redrawn.
