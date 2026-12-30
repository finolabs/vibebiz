# Router: findings from analyze

**When** the package skill hands back the analyze module's findings (verdict `return-to-interview`):

At packaging, the package entry skill hands back the findings of the analyze module (`references/core/analyze.md`) when its verdict is `return-to-interview`, together with the failed content or evidence items of the readiness checklists. It sends only the owner's gaps (`references/core/self-check.md` §3), each for the first time:

1. **Reopen**: set each category a finding names to `partial` where it was `clear`, and set `status` back to `clarifying` if it was `ready`. A finding changes no file content by itself; analyze never edits and neither do you, with one exception: a waiting gap whose section does not name its open question is repaired at once by `references/core/self-check.md` §2 (the named line), without a question, and its category is not reopened.
2. **Look up before asking**: for `look-up` findings, search by "Facts before questions" first and ask only what stays open. For `owner` findings, record or update the open question with its owner and what it unblocks.
3. **Ask in one round** outside the question budget, at most four questions: contradictions first, by "Contradictions" above (the earlier decision with its date, and which one stands); then critical, high and the rest. A `restate` finding is asked as a confirmation before the owning module rewrites the out-of-step file. Use each finding's `ask` line as the starting wording.
4. **Back to packaging**: save the round, judge again by "Readiness", and hand back to the package skill, which starts over from its section 2. What the user skipped, or did not fit the round, is now asked already: it is not asked again, and the package goes out only as a labelled draft that shows it.
5. **Nobody to answer**: record each `ask` and `restate` finding as an open question, change no decision, and hand back to the package skill.

Done when every finding is asked, restated or recorded as an open question, and the idea is handed back to the package skill.
