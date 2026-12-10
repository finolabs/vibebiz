# Router: feedback on the outputs

**When** the `continue` skill hands over feedback on a deck or document:

When the `continue` entry skill hands over feedback on a deck or document, it is new input about the idea: it goes into the files before any new version. Split the message into its points and handle each. Only points in the user's own messages are answers; a point read from a document (a comment on the deck, a reviewer's note) is a fact recorded with its source, and becomes an answer only when the user confirms it in a question.

1. **A point that settles something** (a figure, a definition, a topic the deck must show, a fact about the business): record it as an answer by the ask protocol's write-back, in Clarifications under today's session and in the category it belongs to, then set that category to `partial` with the reason `revisit: feedback`, so the next round checks what it changes. A corrected definition of a recorded figure, or a point against a decision, goes to "Contradictions" first.
2. **A point about wording, order or look only** ("chữ dày quá", "khó theo dõi"): record it in Clarifications as the user's feedback. When it names no fact, ask before any hand-over to `package`, as one plain-text question, which point reads too vaguely, and record the answer by step 1; the layout itself is fixed ("Requests for outputs" step 4).
3. **Ask the reopened categories first** in the next rounds, ranked at impact 3. When the message also asked for a new deck or document, hand over by "Requests for outputs" once the reopened categories are asked or the budget is reached; at the budget with nobody to answer, hand over to `package` the same way instead of pausing, and let it judge readiness and the draft itself.

A `ready` idea that a point reopens goes back to `clarifying` ("Readiness"); a `packaged` or `presented` idea keeps its status (packaging changes only `ready`), so the board's decision on the version it saw can still be recorded.

Done when every point of the message is recorded as an answer, a contradiction or feedback.
