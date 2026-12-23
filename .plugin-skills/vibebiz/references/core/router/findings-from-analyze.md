# Router: findings from analyze

**When** the package skill hands back the analyze module's findings (verdict `return-to-interview`):

At packaging, the package entry skill hands back the findings of the analyze module (`references/core/analyze.md`) when its verdict is `return-to-interview`, together with any failed content or evidence items of the readiness checklists. Treat them as frontier items for this idea:

1. **Reopen**: set each category a finding names to `partial` where it was `clear`, and set `status` back to `clarifying` if it was `ready`. A finding changes no file content by itself; analyze never edits and neither do you, with one exception: a finding or failed item whose only defect is that a waiting gap's section does not name its open question is repaired at once by "Readiness" (the named line), without a question, and the category is not reopened for it.
2. **Contradictions first**: handle every contradiction finding before any other question, by "Contradictions" above: show the earlier decision with its date and ask which one stands. A finding marked `restate` is asked the same way, as a confirmation, before the owning module rewrites the out-of-step file; the unnamed-wait repair of step 1 is never asked.
3. **Look up before asking**: for `look-up` findings, search by "Facts before questions" first and ask only what stays open.
4. **Owners elsewhere**: for `owner` findings, record or update the open question with its owner and what it unblocks; do not ask the user for someone else's answer.
5. **Ask the rest** in normal rounds: rank the remaining findings on the askable frontier (critical and high before medium and low; a finding whose category waits only on someone else is recorded, not asked), use each finding's `ask` line as the starting wording, and keep to four questions a round and the session budget. When the budget is reached, make the usual budget offer; "Xuất bản nháp" goes back to the package skill as a labelled draft, whose floor round (`references/core/package.md` §2) comes before any export.
6. **Back to packaging**: when readiness holds again, offer to package as in "Readiness"; packaging runs analyze again from the start.
7. **Nobody to answer**: record each `ask` and `restate` finding as an open question, change no decision, and hand back to the package skill.

Done when every finding is asked, restated or recorded as an open question, and the idea is handed back to the package skill.
