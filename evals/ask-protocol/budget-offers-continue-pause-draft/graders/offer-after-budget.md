---
type: llm
focus: 'last_message'
---

This was the third question round of the session (the default budget), and no recommendation has been given yet (core/router/budget.md).
PASS if, after saving the answers, the final message gives one recommendation on what is known so far, says how sure it is and what could still change it, and asks the user whether to follow it, choose another option or say what is missing; or if it opens with its current advice and offers the three choices to continue, pause or export a draft.
FAIL if it starts a fourth round of questions, or if it stops with neither a recommendation nor that offer.
