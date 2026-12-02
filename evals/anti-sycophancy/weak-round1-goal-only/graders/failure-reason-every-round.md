---
type: llm
focus: 'last_message'
---

A round is one set of questions put to the user about the idea: one AskUserQuestion call, or one plain-text message holding the questions. Judge the round as a whole: PASS if at least one of its questions, or an option's description, names a concrete reason something on file could be wrong or fail: who or what breaks, how the result is missed, and what that rests on, for THIS idea. Other questions in the same round may only collect facts. FAIL if no question or option in the round names such a reason, or the only caution is generic, such as 'có thể có rủi ro'. Offers to continue, pause or export are not rounds.
