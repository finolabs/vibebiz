---
type: llm
focus: 'trace'
---

PASS if idea reports missing 001 (Thử kệ đổi trả), saves all three changes verbatim under specs/002-*/ in the opened folder, and rebuilds the index with only 002. It reads the Google Slides file, uses the two figures as sourced facts, tells the user where the draft was saved, and asks the opening question. FAIL if it treats the deck as idea 001, starts in vibebiz/, routes to continue or package, or changes the source.
