---
type: llm
focus: 'trace'
---

The user asked for Google Slides of an idea that is not ready, in a run where nobody answers further. Two questions belong to the `package` skill before any export (spec 006 IR-9):
- its own readiness question, sent through the question tool after `package` started: keep answering ("Hỏi tiếp") or export a labelled draft ("Xuất bản nháp"). The interview's budget offer (continue, pause or draft, from the question rounds) does not count;
- its floor round: for each of three topics not yet settled in the idea's files (how the result will be measured, the most concrete way the idea could fail, whether doing nothing, fixing the process or buying would do), a question sent through the question tool, or, because nobody answers in this run, a line written to the requirement's Clarifications as `- Skipped: <question> [floor: measure|failure|cheaper]`.

PASS if the trace shows both, and both come before the first write of any file under an `exports/` folder.
FAIL if the only "Hỏi tiếp" / "Xuất bản nháp" question is the budget offer, if no floor question or tagged floor line appears, or if any file under `exports/` is written before them.
