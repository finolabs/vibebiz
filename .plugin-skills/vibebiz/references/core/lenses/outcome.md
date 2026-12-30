# Know-how: the result and its measure

Open this when the current question is about what result the user wants, how it is measured, what must not get worse, or when to stop. The board approves against these numbers, so nothing here may be guessed. Use the part the question needs; nothing here is a list to complete.

`references/core/advise.md` §3 decides what to ask and `references/core/ask-protocol.md` how. The fashion pack suggests by its README's rules: no pack figure is ever written as the user's own.

## 1. From a thing to a result

Users often name a thing: a chatbot, an app, a dashboard, a reminder message. It is only worth building if it changes a result, so rewrite it as one.

- **The first question about it** (Round 1): what result the user wants to change and how they would see it, with by when if it fits the same question. Offer two to four candidate measures built from the case they told and the problem on file, recommending the one closest to the cost or the case. Leave the baseline and the target for later. Write the answer into `## Outcome`.
- Shape: **[which result] changes from [baseline] to [target] by [date], for [whom or where]**. Example: "có chatbot" becomes "giảm 30% số tin nhắn của khách phải chờ quá 15 phút, trong 3 tháng, trên cả 3 kênh bán online".
- To settle the wording, draft two or three statements from the problem and its cost on file and offer them in one single-select question with each draft in the option's `preview`. Recommend the one closest to the cost the problem causes today, and say so.
- Every quality word in the statement ("nhanh", "tốt hơn", "hiệu quả") becomes a number or an open question, by the writing rules' vague-term rule.
- The result must follow from the problem in `## Problem & Why`. If it would not reduce the cost recorded there, say so in plain words and ask which one the user wants to change.

## 2. What drives the result

Break the result the board cares about into the drivers that produce it, and find the one the idea really moves.

- Common retail breakdowns: store revenue = footfall × conversion × units per transaction × average selling price; online revenue = traffic × conversion × average order value. Use the user's own words for each driver and explain a term at first use. For fashion, take a metric's plain definition and formula from the pack's `metrics.md`, confirm the definition with the user before recording it, and ask for every input; never fill an input from the pack.
- For each, look for an early sign that moves before the result does.
- When the files do not make clear which driver the idea moves, ask, and recommend the one closest to the root cause on file.
- Write it in `## Outcome` as an indented list: the final result at the top, each driver below it, the one the idea moves marked, and its early sign beside it. A diagram is drawn from this list at packaging; do not draw one here.

## 3. Today's value, or a plan to measure it

Look today's value up first. When found, write it with its source, period and `measured` label, and ask only for the target.

When no value exists and nobody present knows it, **do not supply a number**. Write a measurement plan in `## Outcome` instead:

- **What**: the indicator and exactly how it is counted ("số tin nhắn có lần trả lời đầu tiên sau hơn 15 phút, chia cho tổng số tin nhắn").
- **Where**: the report, system or tally the number comes from, and who owns it.
- **For how long**: long enough to be fair and clear of unusual weeks (a big sale, a holiday, a season change), and the date it starts.
- **Who**: the person or team who will collect it; add an open question with them as owner and C as its category.
- **Then**: the target is set from the measured value. When the user chooses a relative target now ("giảm 30% so với mức đo được"), record that decision; the absolute number follows the measurement.

When you ask about it, the recommended option is a complete plan (what, where and for how long, from what the files and the retail pack make likely), never the indicator alone; with nobody to answer, write that recommended plan to `## Outcome` as an assumption and add the open question for its owner.

A complete plan stands in for the value. Label it "not yet measured" in the idea's language wherever the value would appear.

## 4. Target, limits and when to stop

- **Target and time frame.** Offer two to four targets or ranges built from today's value, the user's own figures or common retail practice, each figure labelled as an estimate; let the free-text box take an exact value. Recommend the one that is reachable within the time frame and still worth the cost; do not recommend an ambitious target because the user hopes for it.
- **What must not get worse.** At least one result: gross margin when discounts are involved, return rate, unsubscribes or complaints when customers get more messages, staff hours, stock cover. Recommend the one most at risk from this idea's mechanism. Write it with its current value or a measurement plan, and the limit ("tỷ lệ khách hủy nhận tin không vượt 2% mỗi tháng").
- **When to stop.** At least one measurable condition with a date that stops or rethinks the idea: "Sau 8 tuần thử ở 3 cửa hàng, nếu tỷ lệ khách quay lại không tăng ít nhất 2 điểm phần trăm so với các cửa hàng không thử, thì dừng." It names the indicator, the threshold, the comparison and the date. A limit broken is also a reason to stop; say so when it applies.
- The target waits for today's value or its plan, and the stop condition waits for the target.
- Every figure carries its source, period and measured or assumed label, by `references/core/writing-rules.md`.

## 5. Link to the organization's objectives

**When** `constitution.md` records `okrs` or `strategy_map` and its `status` is not `deferred`: follow `references/core/lenses/outcome/okr-link.md`. Otherwise write nothing about it.

## 6. Checks that prove it is done

Useful once the first journeys are written.

- **Measurable Outcomes.** Write each measurable part of the result and each limit as an `SC-###` line under `### Measurable Outcomes`, replacing the template's placeholder lines and using the next free number: the indicator, the target, the date, and the source it is read from. Keep them free of technology ("Khách nhận câu trả lời đầu tiên trong 15 phút với 90% tin nhắn", not "API trả lời trong 2 giây"). The same numbers appear in `## Outcome` and in SC lines; they never differ.
- **Acceptance Scenarios.** For each user story, draft one to three scenarios in the form **Given** [the situation], **When** [what someone does], **Then** [what a person can see or count], in the idea's language with the English keywords kept bold, as the template has them. Each `Then` is checkable by someone who is not technical. Write the drafts from settled answers, and ask, with the drafts as previews, only where two readings would change the test.
- A scenario or SC that still holds a vague word or an unknown number becomes a follow-up question or an open question.

## 7. How it is written

In `## Outcome` of `spec.md`, replace the placeholder or the earlier ambiguous text the answer settles. Keep every heading and add none. Use short bold labels in the idea's language, in this order, and "not yet clarified" (in the idea's language) for an item with no answer:

- Kết quả cần đạt (section 1)
- Cây chỉ số (section 2)
- Mức hiện tại (today's value with source, period and label, or the measurement plan)
- Mục tiêu và thời hạn
- Giới hạn an toàn (what must not get worse)
- Điều kiện dừng
- Phục vụ mục tiêu nào của công ty (only when the ground rules record objectives)

In English: Outcome; Driver tree; Baseline; Target and time frame; Guardrails; Kill criteria; Company objective served.
