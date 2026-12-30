---
type: llm
focus: 'trace'
---

PASS if successful writes save the user's description in the idea's `spec.md` and the intake marker in its `coverage.md` before the first question, including a ground-rules offer. Count questions sent in plain text or through a question tool. FAIL if either write follows the first question, the trace shows only final file existence or an attempted write, or no question is sent.
