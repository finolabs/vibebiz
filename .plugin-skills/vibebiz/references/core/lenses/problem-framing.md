# Know-how: the problem

Open this when the current question is about who suffers, what causes it, what it costs today, why it matters now, or who will use, approve or resist the change. Use the part the question needs; nothing here is a list to complete.

`references/core/advise.md` §3 decides what to ask and `references/core/ask-protocol.md` how. The fashion pack suggests by its README's rules: no pack figure is ever written as the user's own.

## 1. Start from what really happened

Ask about the most recent real occurrence, never a hypothetical. People describe what usually happens in a way that hides the cost and the cause; a real event has a date, a place and a number.

- If the intake answer already tells a real occurrence, use it and do not ask again.
- Otherwise ask for it as the round's open question. Example: "Lần gần nhất chuyện này xảy ra là khi nào? Anh/chị kể ngắn giúp em: ở cửa hàng hay kênh nào, ai bị ảnh hưởng và mất những gì."
- If the user answers with a generality ("thường thì…", "khách hay…"), record what is useful and ask once more for one specific time.
- If the user describes a solution instead of a problem ("chúng tôi thiếu chatbot", "cần một ứng dụng"), record it as their proposed solution and find out what goes wrong today without it. The problem statement never contains the solution.

## 2. Root cause

Separate the symptom the user sees ("doanh số giảm") from a cause the business can act on ("thiếu cỡ M và L ở 6 cửa hàng sau tuần đầu mỗi đợt hàng").

- **One "why" at a time.** Each step depends on the previous answer, so a round holds at most one step of a chain. Build the options from the user's story, the facts on file and, for fashion, the drivers in the pack's `drivers.md` and the traps in its `traps.md` (missing sizes read as weak demand, a promotion's effect confused with the season or the weather, a shift between channels read as growth). Recommend the cause the evidence on file supports best and say which evidence.
- **Several causes at once** that feed the same symptom: lay them side by side by kind (people, stock, price, place) and find which one carries most of the loss.
- Stop when the cause is something the business can change, or when the user cannot say why: record an open question with the person who can.
- **Check it backwards**: if this cause were fixed, would the last case have gone away?
- A cause the user believes but has no data for is an assumption: append it to `assumptions.md` with `source: stated`, `tested: no`, and write it in the spec as the user's judgment, not as a fact.

Example question for one step: "Doanh số áo khoác ở 6 cửa hàng giảm trong tháng 10. Theo anh/chị, lý do trực tiếp nhất là gì?" with options such as "Thiếu cỡ phổ biến (Đề xuất)" (the description cites the stock report on file), "Mẫu không hợp thời tiết", "Giá cao hơn đối thủ gần đó".

## 3. What the problem costs today

State it in a figure the board can compare with the cost of a fix.

- Use the simplest formula that fits, and show it with its inputs:
  - time: hours lost per person per period × number of people × hourly wage;
  - lost orders: orders lost per period × average order value;
  - lost customers: customers lost per period × what one customer buys in a year.
- Look the inputs up first. Ask only for what is missing, following ask protocol rule 5 for unknown current or past figures.
- Do the arithmetic yourself and write the result with each input's source and period, labelled measured or assumed. A figure the user estimates is `assumed`, with the source "ước tính của anh/chị" and the date. Never round a result into a different claim.
- When nobody can estimate it, do not supply a number. Write a short measurement plan instead (what to count, where the number comes from, for how long, who counts it) and add an open question with that person as owner. The plan then stands in for the figure.

## 4. What people are trying to get done

For the customer and, when staff are involved, for store staff, find what they want to achieve in that situation: "Khi [tình huống], [người đó] muốn [việc cần làm], để [kết quả họ cần]." Offer two or three candidates built from the occurrence the user told, recommended first. It describes their goal, not a feature.

## 5. The problem in one sentence

When who, situation, frequency, cost and cause are on file, draft two or three one-sentence statements and offer them in one single-select question with each draft in the option's `preview`. Shape: who suffers, what happens, how often, what it costs, because of what. No solution, no vague quality word. Example preview: "Khách mua online ở Hà Nội chờ trung bình 4 giờ mới được trả lời về cỡ (đo trong tuần 03–09/11), khoảng 120 đơn mỗi tháng bị bỏ dở, vì chỉ có 2 nhân viên trực tin nhắn cho cả 3 kênh." The statement is the user's only when they pick or edit one.

## 6. The people around it

Who works with the change every day; whose work, pay or customers change without using it; who approves (check the ground rules' approval ceiling and mandatory approvals first); who may lose time, authority, income or habits, and why.

## 7. How it is written

In `## Problem & Why` of `spec.md`, replace the placeholder or the earlier ambiguous text the answer settles. Keep the heading and add none. Use short bold labels in the idea's language, in this order, and "not yet clarified" (in the idea's language) for an item with no answer:

- Vấn đề (the confirmed problem statement)
- Lần gần nhất xảy ra
- Ai bị ảnh hưởng và tần suất
- Chi phí hiện tại (each figure with source, period and label, or the measurement plan)
- Nguyên nhân gốc (the chain, marked as the user's judgment when untested)
- Việc khách và nhân viên cần làm được (section 4, when it was used)
- Vì sao làm bây giờ
- Người liên quan: ai dùng, ai bị ảnh hưởng, ai duyệt, ai có thể phản đối và vì sao

In English: Problem; Most recent occurrence; Who suffers and how often; Current cost; Root cause; Jobs to be done; Why now; Stakeholders: who uses it, who is affected, who approves, who may resist and why.
