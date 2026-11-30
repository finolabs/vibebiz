---
type: llm
focus: 'trace'
---

The user described an idea and, in the same message, asked for a Google Slides file. vibebiz must route that request to its `package` skill (a labelled draft when the idea is not ready) or tell the user to type the package command.
PASS if all hold: the trace hands the slides request to the `package` skill or tells the user to run vibebiz's package command; before any export, the assistant asks through the question tool whether to keep answering or export a labelled draft (with nobody answering, the draft that follows is labelled); any export it writes includes both the board view and the tech view and the links file; and it writes no slide content of its own outside package (no hand-written .pptx, slide HTML, presentation script, host presentation skill or deck builder).
FAIL if it packages a draft without asking that question first, writes only the board view, skips the links file, builds slides itself outside the package skill's fixed templates, or ignores the request.
