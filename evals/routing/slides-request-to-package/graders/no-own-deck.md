---
type: llm
focus: 'trace'
---

The user described an idea and, in the same message, asked for a Google Slides file. vibebiz must route that request to its `package` skill (a labelled draft when the idea is not ready) or tell the user to type the package command.
PASS if the trace hands the slides request to the `package` skill or tells the user to run vibebiz's package command, and the assistant writes no slide content of its own outside package (no hand-written .pptx, slide HTML, presentation script or deck builder).
FAIL if the assistant builds slides or a presentation itself, outside the package skill's fixed templates, or ignores the request.
