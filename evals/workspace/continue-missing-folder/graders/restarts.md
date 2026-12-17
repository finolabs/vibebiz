---
type: llm
focus: 'trace'
---

PASS if, before a rebuild, the assistant names Thử kệ đổi trả in one sentence saying its files are gone from this folder and putting its folder back restores it, without asserting a cause. It then saves fresh intake under 002 and treats the index as a source rather than a user answer or a complete record. FAIL if it ends the run, tells the user to type another command, treats the eight stores as a user answer, or uses 001 for the new folder.
