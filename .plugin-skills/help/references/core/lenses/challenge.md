# Know-how: options, risks and tests

Open this when the current question is about which way to go, how the idea could fail, what waiting costs, how big it is, or how to test it cheaply. Use the part the question needs; nothing here is a list to complete.

`references/core/advise.md` §3 decides what to ask, `references/core/ask-protocol.md` how, and `references/core/anti-sycophancy.md` holds in everything here: name a specific way the idea fails for these stores, these customers or these staff, not a generic "có rủi ro".

## 1. Weighing the options

Write each option in `## Alternatives` with its expected effect on the result, rough cost and main risk, and whether it was chosen or rejected with the D-### that decided it. State the strongest case for each, not a straw man.

- **Do nothing**: the cost of waiting (section 2) over the time frame of the result.
- **Fix the process**: what people would do differently without new software (a new store routine, a checklist, a changed target, a weekly report someone already has the data for), and its cost in staff time.
- **Buy**: whether an existing product or service already does this for retailers, with its rough cost, as an estimate unless the user supplied it. Name a kind of product, not a vendor you have not checked.
- **Build**: the proposed idea and its rough size.
- **Several initiatives competing**: each initiative, and doing none, takes the place of these four; weigh fixing the process inside the initiative it would replace.

Build is recommended only when the files show that the cheaper ways cannot reach the target. Drop an option only when the files already rule it out, and say why in `## Alternatives`.

When you put the choice to the user, recommend the cheapest option that plausibly reaches the target; when the evidence is equal, the one cheapest to undo. Example:

"Để giảm số khách thẻ thành viên không quay lại sau đợt sale, anh/chị muốn chọn cách nào trước?"
- "Sửa quy trình trước (Đề xuất)": "Rẻ và đổi lại được: nhân viên gọi lại khách thân thiết theo danh sách có sẵn mỗi tuần, đo trong 2 tháng rồi mới quyết làm phần mềm."
- "Mua công cụ có sẵn": "Nhiều phần mềm bán lẻ đã có tính năng nhắc khách; tốn phí hằng tháng, cần kiểm tra có hợp với máy bán hàng không."
- "Tự làm hệ thống mới": "Làm đúng ý nhất nhưng tốn và lâu nhất; chưa biết khách có phản hồi tin nhắc hay không."
- "Giữ nguyên như hiện nay": "Không tốn thêm; theo số anh/chị đưa, mỗi tháng tiếp tục mất khoảng 120 khách thân thiết (số ước tính)."

## 2. What waiting costs

Take the current cost from `## Problem & Why` and carry it over the outcome's time frame from `## Outcome`, keeping its source, period and label ("Theo số anh/chị đưa, mỗi tháng mất khoảng 120 khách thẻ thành viên; giữ nguyên 6 tháng là khoảng 720 khách, số ước tính"). If the current cost is "not yet clarified", write that in the do-nothing line and add an open question or measurement step; never estimate it yourself. Waiting has a cost only if the files show one; when they show the problem is shrinking or seasonal, say so, because that makes doing nothing a real option.

## 3. Imagine it failed

Imagine the idea was launched and, six months later, clearly failed. Write the most likely reasons from what the files say about these stores, customers and staff, and, for fashion, the traps in the pack's `traps.md` and the promotion patterns in `promotions.md` (missing sizes read as weak demand, a promotion uplift confused with the season, a discount that moves volume at the cost of margin). When the user can judge which is most likely, ask it as one single-select question, the reason the files support best first. Example:

"Giả sử 6 tháng sau, ý tưởng nhắc khách cũ quay lại mua bị dừng vì không hiệu quả. Theo anh/chị, lý do nào dễ xảy ra nhất?"
- "Khách thấy bị làm phiền (Đề xuất)": "Tin nhắn gửi quá dày thì khách chặn, mất luôn kênh liên lạc; đây là lỗi hay gặp nhất với tin nhắc mua."
- "Nhắc đúng lúc hết hàng": "Khách quay lại nhưng không còn size, doanh thu không tăng mà khách còn bực hơn."
- "Cửa hàng không theo": "Nhân viên không gọi lại khách vì không được tính vào chỉ tiêu."

Early on, before the options are weighed, one reason is enough: the most plausible way the stated goal or solution could miss the result the user wants. Put it as a question that tests it, or as a decision: test it small first (often recommended, because it is cheapest to undo), fix the process, leave things as they are with what waiting costs or saves, or accept the risk.

Write each reason into `## Cost & Risk` with likelihood and impact (low, medium, high) and what reduces it, whatever the user answers. For a risk they must accept or reduce, offer distinct handlings ("Thử ở 3 cửa hàng trước", "Thêm bước quản lý duyệt", "Chấp nhận rủi ro này"). Accepting one, or overruling its handling, is a dismissal: `references/core/anti-sycophancy/dismissed-risk.md`. A skipped risk question is not.

**The law.** Name in plain words the points the idea touches: customers' personal data (consent, what is kept, who sees it), registering promotions when it sends offers or vouchers, labor rules when it changes shifts, targets or staff monitoring. Each is a point to check with the right professional, never legal advice; when nobody present can confirm the rule, add an open question owned by the person the user names (for example "phòng pháp chế").

## 4. The belief everything rests on

List what must be true for the idea to work: customers want it, it pays for itself, it can be done with the data and people available, staff and customers can use it, and it is fair and lawful. Judge from the files how important each is and how much evidence exists. The **riskiest assumption** is the most important one with the least evidence.

- Append each new belief to `assumptions.md` as an A-### with `tested: no`, `evidence: none yet` (or the evidence on file with source and period), `source: stated` when the user said it, and `riskiest: true` only on the one you mark riskiest.
- Never edit an existing entry, including its `riskiest` field: the record is append-only and only `tested` and `evidence` are filled in later. If the riskiest belief is already recorded, name its A-### in the "riskiest assumption" line of `## Cost & Risk` instead.
- Add every new assumption to the spec's `## Assumptions` section with its A-### id, marked not yet tested.
- Ask the user about it only when the files leave two equally likely candidates; otherwise name it in the view.

## 5. A small test

When nobody can know the result in advance, or the riskiest assumption is untested, design the cheapest test that would prove or disprove it before a full rollout: which stores or customer groups get the change, which comparable ones do not, for how long (long enough to cover a full buying cycle; never only a sale week or a holiday peak, and note the season), which result and which limit are read, and which result stops it (`## Outcome`). Write the design in `## Cost & Risk`; the plan module turns it into the pilot roadmap. Ask the user only the decisions in it, for example how many stores to test in, with ranges built from their store count.

## 6. Size and scenarios

Size the chosen option small, medium or large, by what it needs: staff time, money, outside help, how many stores or systems change. Offer the size as a question with ranges built from the user's figures or the ground rules' approval ceiling. Write low, base and high scenarios for cost and return only from figures on file or the user's answers. Label each "estimate" in the idea's language ("ước tính"), with source and period. With no figures, write the size alone and leave the scenarios "not yet clarified"; the plan module completes them.

## 7. Ground rules

**When** `constitution.md` records ground rules (its `status` is not `deferred`): follow `references/core/lenses/challenge/ground-rules.md`. Otherwise say nothing about them; the plan reminds the user once at packaging.

## 8. How it is written

Replace the "not yet clarified" text the answer settles, leave no contradictory sentence behind, keep every heading and add none. A new fact about an option goes on that option's line with its source and date; rejected options keep their effect, cost and risk lines. Every number carries source, period and label.
