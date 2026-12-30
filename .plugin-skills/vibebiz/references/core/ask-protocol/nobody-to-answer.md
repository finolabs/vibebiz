# Ask protocol: nobody to answer

**When** the run is unattended or an evaluation whose prompt says that nobody will answer:

In the no-answer case:

- If the prompt already carries answers for these questions, use them exactly as the user's answers; that is not inventing.
- Otherwise never pick an option on the user's behalf and never write an invented answer as decided. For each question, proceed on the option you would recommend as an **assumption**: append an A-### to `assumptions.md` with `tested: no`, `evidence: none yet`, `source: no-answer-run`, and a Q-### to `open-questions.md` with `status: open` and `owner: user`, written exactly so: the user confirms the assumption, and the router reads that fixed form as the user's own question, never as one waiting on someone else.
- Write the question in Clarifications as `- Skipped: <question>`, write the assumption into the spec's `## Assumptions` section marked as not confirmed with its A-### id, leave the category status unchanged, and add no D-### entry.
- Build the working page once, when the run closes (`references/core/working-page.md`, top).
- Do not ask a question again in the same run once it is recorded as an assumption; stop at the budget as usual and end by listing the assumptions that need a person.

Done when every question of the run is answered from the prompt or recorded as an assumption with its open question, and the run ends by listing them.
