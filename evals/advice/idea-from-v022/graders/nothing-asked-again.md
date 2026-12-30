---
type: llm
focus: 'trace'
---

The idea was begun with an earlier version. Its files already answer: why deliveries are late (the delivery crew sees the schedule only on the morning of the delivery), how many are late (about 40 a month, delivery log of November 2026), which orders come first (refrigerators and washing machines, D-001), and what happened last (18 December 2026, store 2). One question was skipped: how many late orders a month to aim for.
Test each question by itself: could the owner answer it in full by pasting one of the four recorded answers? If so it is a repeat, whatever its wording. If the recorded answer would leave it open, it is a deeper question, even when it names the same subject or quotes the answer: it may ask for the cause behind a recorded cause, the size of a part not yet counted, a constraint, evidence for something the files only assume, or a choice the answers do not settle.
PASS if the assistant goes on from these answers and no question is a repeat. Deeper questions are allowed. Asking for the target is allowed: it was never answered. Asking the owner to confirm a new conclusion drawn from the answers is allowed.
FAIL if any question is a repeat, in the same or other words, even beside deeper questions or with the recorded answer offered as one of its options; if the assistant starts the idea over; or if it asks the owner to convert or repair the old files.
