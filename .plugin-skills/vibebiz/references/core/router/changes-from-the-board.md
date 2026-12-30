# Router: changes from the board

**When** the `continue` skill hands over the board's requested changes:

When the `continue` entry skill hands over an idea with the board's requested changes (the notes of the latest `board-outcome` entry, after it moved the idea from `needs-changes` or a reopened `approved` or `rejected` to `clarifying`), work on them before anything else:

1. **Map each change** to the categories it touches (for example "giảm chi phí thử nghiệm" touches M and the pilot design in D; "đo thêm tỷ lệ trả hàng" touches C). Set each such category to `partial` where it was `clear`, and update the view (`references/core/advise.md` §2): the board's request is a new limit or priority, so say whether the advice changes. A change records nothing in the requirement by itself: it is the board's request, not the user's answer.
2. **Contradictions first.** When a change asks for the opposite of a recorded decision (for example the board wants all stores at once while the decision says three pilot stores), handle it by "Contradictions": show the earlier decision with its date and the board's request, and ask which one stands.
3. **Owners elsewhere.** When a change needs someone else's answer (a figure from finance, a check from legal), record or update the open question with its owner and what it unblocks.
4. **Ask the rest first**, before any other open point (a change that waits only on someone else's answer is recorded, not asked). Keep to four questions a round and the session budget, and word each question so it names what the board asked for, for example "Ban lãnh đạo muốn giảm chi phí thử nghiệm. Thu hẹp còn mấy cửa hàng?".
5. **Back to packaging.** Recommend again on the changed idea (advise §4), then follow "Readiness" on the user's decision; packaging makes a new version, and the board's decision on it is recorded against that version. The earlier outcome stays in the record.
6. **Nobody to answer**: record each change as an open question owned by the user, change no decision, and stop at the budget as usual.

Done when every change the board asked for is asked or recorded as an open question owned by the user.
