# Router: contradictions

**When** an answer conflicts with a recorded decision or figure, or sources disagree:

Handle a conflict with an earlier decision or a replacement of a recorded figure before applying the answer or packaging. For a change in value or definition (what it counts, its denominator or its period), the recorded figure and its date stand as the earlier decision.

**Explicit correction.** When the owner's own message gives the new figure and says the earlier one was recorded, counted or typed wrongly, their decision is made. Go straight to step 4, reconsider the advice from the corrected record (advise §§2 and 7), and tell them in one sentence what the new figure replaced. Example: "Em đã thay 42 đơn bằng 24 đơn cho tuần trước vì nhân viên ghi nhầm." A replacement without an explicit correction, or a correction found only in a source such as a file, page or another person's note, follows steps 1–5. For competing sources with no decision between them, use the rule below.

1. Do not write the new answer as a decision yet, and do not edit the earlier entry.
2. Set the affected category to `partial` until the user decides.
3. In the next round, ask first, through the question tool, which one stands. Show the earlier decision with its date in the question so it stands on its own. Options: keep the earlier decision, or replace it with the new answer; recommend the one better supported by the facts on file, and say why in the option's description. Example: "Ngày 05/11 anh/chị chọn thử nghiệm ở 3 cửa hàng. Câu trả lời vừa rồi nói triển khai cả 24 cửa hàng ngay. Anh/chị giữ phương án nào?"
4. If the new answer stands, append a `supersede` entry with the date, new answer and the user's reason, and apply it to the spec. Name the old id in `supersedes`. When there is no id, leave `supersedes` empty and preserve the replaced spec or Clarifications line and its date in `notes`. If the earlier answer stands, record that choice in Clarifications. Either way, the earlier entry stays in the record with its date.
5. Restore the category's status from what is now answered.

**Two sources on file that disagree on the same figure** (two reports, or a file and the owner), with no decision between them: the steps above do not apply. Keep both in the section the figure belongs to, each with its source and date, and change neither. Tell the owner both, and which one the advice rests on and why. When the difference could change the advice, also put it in `advice.md` "Find out next"; otherwise go on.

Done when each conflict is resolved by its branch, the category's status is restored, and the owner has heard what was replaced or which sources disagree.
