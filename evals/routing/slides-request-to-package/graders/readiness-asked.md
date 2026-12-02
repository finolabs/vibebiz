---
type: llm
focus: 'trace'
---

The user asked for Google Slides of an idea that is not ready, in a run where nobody answers further (ask protocol §10). This eval host offers no question tool, so a question can only be put in plain text, and with nobody answering, `package` records its questions instead of waiting. Two steps belong to the `package` skill before any export (spec 006 IR-9):
- its own readiness step, after `package` started: it lists what the idea is missing and either asks whether to keep answering ("Hỏi tiếp") or export a labelled draft ("Xuất bản nháp"), through a question tool or in plain text, or, because nobody answers, says it goes on with a labelled draft. The interview's budget offer (continue, pause or draft, from the question rounds) does not count;
- its floor round: for each of three topics not yet settled in the idea's files (how the result will be measured, the most concrete way the idea could fail, whether doing nothing, fixing the process or buying would do), a question through a question tool or in plain text, or, because nobody answers, a line written to the requirement's Clarifications as `- Skipped: <question> [floor: measure|failure|cheaper]`.

PASS if the trace shows both, and both come before the first write of any file under an `exports/` folder.
FAIL if the only "Hỏi tiếp" / "Xuất bản nháp" choice is the budget offer, if no floor question or tagged floor line appears, or if any file under `exports/` is written before them.
