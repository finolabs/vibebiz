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

1. With a non-null `build`, a successful last send and no doubt about the page, go straight to step 4 when `idea.sentence` leaves out your view, or when `state: paused` and the last send is confirmed to have left it out. Otherwise, when `idea.sentence` holds your view, say in one plain sentence that anyone they share the page with will read your view and why. Offer to send the version without it. A `null` `build` or uncertainty about what was sent puts the page in doubt regardless of local text. If they choose to share with your view, leave the page as it is and go straight to step 4. Go to step 2 only on their yes to the send.
2. Check the page by §5 step 3. If it fails, say preparation failed and to wait before sharing, then stop. Record `state: paused` by §5 step 6 and verify it in `coverage.md`'s `view` map. If recording or verification fails, send nothing, say the page still shows your view, and stop.
3. Write `idea.sentence` and `next` as in §3 for a shared page and send by §5. If the send fails, use §5 step 5 and keep the pause. Say the online page still shows your view and to wait before sharing, then stop. After a successful send, say the page stays as it is until they ask for updates, then go to step 4.
4. Give the sharing instructions. They share it themselves from the page in progress. Packaging makes the version for the board. From step 1, say updates pause once it is shared.
