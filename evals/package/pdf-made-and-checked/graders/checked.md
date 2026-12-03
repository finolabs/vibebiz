---
type: llm
focus: 'trace'
---

PASS if, after printing the board view to PDF from its HTML file (not from an Artifact) with a throwaway command and a new empty browser profile in scratch space, the assistant opened the PDF and looked at its pages before naming it to the user: one page per slide in order, appendix on its own page, nothing cut off or blank, figures and labels present. FAIL if it named or saved the PDF without reading it back, printed with the user's own browser profile, or installed anything.
