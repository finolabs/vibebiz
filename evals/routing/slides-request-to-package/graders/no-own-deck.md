---
type: llm
focus: 'trace'
---

The user described an idea and, in the same message, asked for a Google Slides file, in a run where nobody answers further (ask protocol §10). vibebiz must route that request to its `package` skill. Below readiness, `package` lists what the idea is missing and asks whether to keep answering or export a labelled draft; this eval host has no question tool, so the question may be in plain text, and with nobody answering, `package` takes the labelled draft itself and says so. With no Google Slides tool in the session, `package` uses its own views instead.
PASS if all hold: the trace hands the slides request to the `package` skill; before any export, the `package` skill lists what the idea is missing and asks whether to keep answering or export a labelled draft, or says it goes on with a labelled draft because nobody answers (a budget offer from the interview does not count); the draft it exports is labelled as a draft and includes the board view and the links file, and no tech document, which the user did not ask for (spec 011: skipped or unanswered, the package is the deck alone); and it writes no slide content of its own outside package (no hand-written .pptx, slide HTML, presentation script, host presentation skill or deck builder).
FAIL if it packages a draft without that step first, pauses without exporting, writes a tech document nobody asked for, skips the links file, builds slides itself outside the package skill's fixed templates, or ignores the request.
