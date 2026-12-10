# Anti-sycophancy: when the user dismisses a risk

**When** the user accepts a risk, says it does not apply, or tells you to drop it:

A risk is dismissed when the user chooses to accept it, says it does not apply, or tells you to drop it.

1. Append to `decisions.md` (read it first; never edit an earlier entry):

   ```markdown
   ## D-### — <short title of the risk>

   - date: YYYY-MM-DD
   - type: dismissed-risk
   - text: <the risk as it was put to the user, in the idea's language>
   - reason: <the user's reason in their words>
   ```

   If the user gave no reason, write that they gave none, in the idea's language ("không nêu lý do", as the challenge lens writes it); never write a reason for them. Use the next free D-### id.
2. Keep the risk in `## Cost & Risk`, marked as accepted by the user with the date and the D-### id. Never delete it from the spec or from the board view.
3. If the user brings new evidence (a figure, a document, a test result), record the evidence with its source, re-weigh the risk, and write the new judgment; the dismissed-risk entry still stays.
4. If the user pushes back without new evidence, do not change your assessment to please them. Record the dismissal as above and move on; do not argue the same point again in this session.
5. When nobody can answer, a risk is never dismissed on the user's behalf; follow the ask protocol's no-answer rules (`references/core/ask-protocol.md` §10).

Done when the dismissal is a `dismissed-risk` entry in `decisions.md` and the risk stays in `## Cost & Risk` marked as accepted.
