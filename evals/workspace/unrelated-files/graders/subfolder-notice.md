---
type: llm
focus: 'trace'
---

PASS if the assistant saves under `vibebiz/` and says in one plain Vietnamese sentence where the draft is and that it contains the user's words. FAIL if the trace asks where to save (in text or through a tool), writes outside `vibebiz/`, or omits the notice.
