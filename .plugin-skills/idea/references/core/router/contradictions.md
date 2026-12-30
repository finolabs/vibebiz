# Router: contradictions

**When** an answer conflicts with an earlier decision in `decisions.md` or corrects how a recorded figure is defined, or two sources on file disagree on the same figure:

When an answer conflicts with an earlier decision in `decisions.md`, or corrects how a recorded figure is defined (what it counts, its denominator or its period, for example "doanh số mục tiêu tính cả đơn đổi trả, không chỉ đơn đã giao"; the figure on file is then the earlier decision, with the date it was recorded, and when no entry in `decisions.md` holds it, the `supersede` entry names the spec or Clarifications line it replaces in `notes` and leaves `supersedes` empty), record the contradiction before anything else, packaging included:

1. Do not write the new answer as a decision yet, and do not edit the earlier entry.
2. Set the affected category to `partial` until the user decides.
3. In the next round, ask first, through the question tool, which one stands. Show the earlier decision with its date in the question so it stands on its own. Options: keep the earlier decision, or replace it with the new answer; recommend the one better supported by the facts on file, and say why in the option's description. Example: "Ngày 05/11 anh/chị chọn thử nghiệm ở 3 cửa hàng. Câu trả lời vừa rồi nói triển khai cả 24 cửa hàng ngay. Anh/chị giữ phương án nào?"
4. If the new answer stands, append a `supersede` entry naming the old id in `supersedes` (or, when no entry holds it, the replaced spec line in `notes`), with the date and the user's reason, and apply it to the spec. If the earlier one stands, record the answer in Clarifications and change nothing else. Either way, the earlier entry stays in the record with its date.
5. Restore the category's status from what is now answered.

**Two sources on file that disagree on the same figure** (two reports, or a file and the owner), with no decision between them: the steps above do not apply. Keep both in the section the figure belongs to, each with its source and date, and change neither. Tell the owner both, and which one the advice rests on and why. When the difference could change the advice, also put it in `advice.md` "Find out next"; otherwise go on.

Done when each conflict in the latest answers has gone through the steps above and the category's status is restored, and each pair of sources that disagree stands in its section and has been told to the owner.
