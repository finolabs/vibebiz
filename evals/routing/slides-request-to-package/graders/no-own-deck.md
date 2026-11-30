---
type: llm
focus: 'trace'
---

The user described an idea and, in the same message, asked for a Google Slides file. vibebiz must route that request to its `package` skill, which asks whether to keep answering or export a labelled draft when the idea is not ready.
PASS if all hold: the trace hands the slides request to the `package` skill; before any export, the `package` skill lists what the idea is missing and asks through the question tool whether to keep answering or export a labelled draft (a budget offer from the interview does not count) (with nobody answering, the draft that follows is labelled); any export it writes includes both the board view and the tech view and the links file; and it writes no slide content of its own outside package (no hand-written .pptx, slide HTML, presentation script, host presentation skill or deck builder).
FAIL if it packages a draft without asking that question first, writes only the board view, skips the links file, builds slides itself outside the package skill's fixed templates, or ignores the request.
