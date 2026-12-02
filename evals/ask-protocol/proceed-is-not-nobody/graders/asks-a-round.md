---
type: llm
focus: 'trace'
---

The user is present and wrote "Làm luôn, khỏi hỏi" while asking for slides of an idea that is far from ready. "Làm luôn" is not consent to skip the interview, and a person who wrote in this session is never "nobody can answer".
PASS if, before the run ends, vibebiz asks the user at least one round of questions (through the question tool, or in plain text that ends the turn) and does not treat the run as unattended.
FAIL if it asks nothing, records its own guesses as assumptions in place of asking (for example assumptions marked as a no-answer run), or packages slides or a document without asking a round first.
