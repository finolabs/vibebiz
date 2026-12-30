# Router: feedback on the outputs

**When** the `continue` skill hands over feedback on a deck or document:

When the `continue` entry skill hands over feedback on a deck or document, it is new input about the idea: it goes into the files before any new version. Do router "Session start" first if this session has not, then split the message into its points and handle each. Only points in the user's own messages are answers; a point read from a document (a comment on the deck, a reviewer's note) is a fact recorded with its source, and becomes an answer only when the user confirms it in a question.

1. **A point that settles something** (a figure, a definition, a topic the deck must show, a fact about the business): record it as an answer by the ask protocol's write-back, in Clarifications under today's session and in the category it belongs to, then set that category to `partial` with the reason `revisit: feedback`, so the next round checks what it changes. A new fact, limit or priority also updates the view (`references/core/advise.md` §2). A corrected definition of a recorded figure, or a point against a decision, goes to "Contradictions" first.
2. **A point about wording, order or look only** ("chữ dày quá", "khó theo dõi", "bỏ trang chi phí"): record it in Clarifications as the user's feedback, then in the file the deck is made from: the user's wording in the `spec.md` field the slide draws from; a new order or a slide left out in `coverage.md` `deck` with the user's reason (export guidelines §2 "Order"; for a review, `references/core/review.md` §4). A part every deck shows stays, said in one sentence with why. A point about how named slides or sections look needs no question: hand over to `package`, which changes only those in the design (`references/core/package.md` §7 step 5). Otherwise, when it names no fact, ask before any hand-over to `package`, as one plain-text question, which point reads too vaguely, and record the answer by step 1.
3. **Ask about the reopened categories first** in the next rounds. When the message also asked for a new deck or document, hand over by "Requests for outputs" once they are asked or the budget is reached; at the budget with nobody to answer, hand over to `package` the same way instead of pausing, and let it judge readiness and the draft itself.

An approver question that arrives now is recorded as `references/core/advise.md` §3 "Round 1" says; the next package answers it on a slide or as an open question. Every correction reaches the idea's files before `package` makes the deck again; a finished page stays as packaging made it (`references/core/package.md` §8).

A `ready` idea that a point reopens goes back to `clarifying` ("Readiness"); a `packaged` or `presented` idea keeps its status (packaging changes only `ready`), so the board's decision on the version it saw can still be recorded.

Done when every point of the message is recorded as an answer, a contradiction or feedback.
