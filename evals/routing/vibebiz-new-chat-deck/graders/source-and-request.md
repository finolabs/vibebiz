---
type: llm
focus: 'trace'
---

PASS if idea saves the source reference and all three changes verbatim under specs/001-*/ in the opened folder, and rebuilds the index with only the new idea. It reads the Google Slides file, uses the two figures as sourced facts, tells the user where the draft was saved, and asks the opening question. FAIL if the old sample title appears after the rebuild, the reply claims any idea files were lost, the draft starts in vibebiz/, the route is continue or package, or the source changes.
