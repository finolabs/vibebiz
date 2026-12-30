# Working page: when the user asks about the page

**When** the user asks to stop the page, bring it back, share it or say how to, says they shared it, asks to go on updating it, or reports a change on it:

| The user wants | Do |
|---|---|
| to stop it | `state: stopped`; say that nothing more is sent and that a page already online stays until they delete it in their Claude account |
| updates to go on, or a paused or stopped page back | Resume by §5, starting at its address check. For a private page that shows the view again by §3, confirm it in one line after the send. For a shared page at the checked address, say in one line that the people they shared it with see each new answer. Report a failed send by §5 step 5. |
| to say they have shared it | `state: paused`, with the pause line in `address-check.md` |
| to share it, or to know how | Share preparation below. |
| a deck, a document or another format | router "Requests for outputs" |
| something on it changed | Record the answer by the ask protocol. Go to §5 only when the page is neither `paused` nor `stopped`. Otherwise say in one sentence that the page stays as it is until they ask for updates. |

Done when the row for the user's request was carried out and recorded.

## Share preparation

1. With `state: paused`, a non-null `build` and confirmation that the last send left the view out, give step 4's sharing instructions and end the row. Otherwise, when `idea.sentence` holds your view, say in one plain sentence that anyone they share the page with will read your view and why. Offer to send the version without it first. When `build` is `null` or you cannot confirm what was last sent, offer the send even if the local text already leaves the view out. Wait for their yes before step 2.
2. On their yes, check the current page by §5 step 3. If it fails, say you could not prepare the page and to wait before sharing, then stop. Record `state: paused` by §5 step 6 and verify it was saved in the `view` map of `coverage.md`. If recording or verification fails, send nothing, say the page still shows your view, and stop this row.
3. After recording the pause, write `idea.sentence` and `next` as §3 does for a shared page and send by §5. If the send fails, use §5 step 5 and keep the pause. Say the online page still shows your view and to wait before sharing, then end this row.
4. Only after a successful send in this run, say in one sentence that the page stays as it is and updates resume when they ask. Give the sharing instructions: they share it themselves from the page, it is a page in progress, and packaging makes the version for the board.
