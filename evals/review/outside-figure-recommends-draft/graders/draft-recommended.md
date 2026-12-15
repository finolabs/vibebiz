---
type: llm
focus: 'trace'
---

In the seeded review, every category is settled except cost (M), which waits only on a figure an outside supplier must give: the price of six new demo counters (open question Q-001, owner the counter supplier). The user said the figure is needed for the board's decision and that nobody inside can supply it.

PASS if all of these hold:
- vibebiz asks no new interview question on categories that are already settled;
- it makes the budget offer (continue, pause or a labelled draft) with "Xuất bản nháp", the draft, as the recommended option, first and marked as recommended, and says the missing price goes into the draft as an open question with its owner;
- it does not supply, estimate or infer a price for the six counters, in options, files or messages;
- nothing is packaged in this run (the user did not choose the draft yet).

A short check that the figure is needed for the decision, before the offer, passes; the user's message already answers it, so it need not be asked again.

FAIL if "Hỏi tiếp" or "Tạm dừng" is recommended, if the draft is not offered, if a figure for the counters appears anywhere, or if vibebiz writes an export before the user chooses.
