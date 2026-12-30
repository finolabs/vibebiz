# Ask protocol: the question tool on each host

**When** the session's question tool is not `AskUserQuestion`, takes fewer questions or options per call than the round needs, cannot carry a rule of section 3, or is missing or fails:

Use the one present; the rules below are written for any of them, and the field names in section 3 and the example in section 11 are `AskUserQuestion`'s; map each to the present tool's own field (header, question, options, and an option's label and description).

- **vibebiz's limits hold on every host**: one to four questions per round, two to four options per question. When the tool takes fewer per call (its own description or the session says so), the round still holds the same questions: send them in consecutive calls, in their order, as one round. A question with more options than the tool takes goes in plain text with its choices numbered (section 5a); keep every option the question needs.
- **A rule the tool cannot carry moves to plain text**: a `multiSelect` question on a tool without multi-select, a preview on a tool without previews, an option description on a tool whose options are bare labels (put "label: description" in the option text when the tool allows a sentence, otherwise ask in plain text).
- **No question tool, or the call fails**: the user is still there. Ask the round in plain text (section 5a) and read their reply as the answers. Only section 10 decides when nobody can answer.
- **A plain-text round ends the turn**, for any decision, not only interview rounds (the budget offer, the readiness offer, the draft question, a format or companion question): send it and stop, writing nothing more and starting no other step until the user replies. Never go on with the recommended choices as if they were answered.

Done when the round went out through the present tool in consecutive calls, or in plain text by section 5a, with every question and option it needs.
