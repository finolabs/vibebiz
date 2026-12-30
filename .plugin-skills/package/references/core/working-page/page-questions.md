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

It ends with the instructions of step 5 or with a **wait**: send nothing more, give no address, tell them to wait before sharing, and stop.

1. **What the page shows.** It is in doubt when `build` is `null` or it is uncertain what was sent, whatever the local text says. A page of several files is in doubt too, unless the `vibebiz-data` block of the page file you published last reads `null`: one assembled by hand earlier may hold your view there.
   - **Without your view**: `build` is non-null, the last send succeeded, `idea.sentence` leaves your view out and the page is not in doubt. Go to step 2 without asking.
   - **With your view, or in doubt**: say in one plain sentence that anyone they share the page with will read, or may read, your view and why, and offer to send the version without it. On their yes, the page needs the send. If they choose to share with your view, it is kept as it is. Go to step 2 in both cases; any other answer ends here.
2. **Check.** Check every page by §5 step 3. A page that fails only because the owner already shared it, its host and ownership confirmed, and that needs no send, goes on to step 3 too. On any other failure, say preparation failed: **wait**.
3. **Hold.** Take the first row that fits the page:

   | The page | Do | Then |
   |---|---|---|
   | it needs the send | record `state: paused` and verify it | step 4 |
   | `paused` or `stopped` | leave the state | step 5 |
   | already shared, with `state: shared` | leave the state | step 5 |
   | private or a local file, kept with your view | leave the state | step 5 |
   | any other | record `state: paused` and verify it | step 5 |

   Record the pause in `coverage.md`'s `view` map only, never `build` or `parts`, and verify it there. If recording or verification fails, say the page still shows your view, or, where it does not, that a later session could add it: **wait**.
4. **Send.** Send by §5 with the wording of §3 for a shared page in `idea.sentence` and `next`, which §5 step 2 writes after `build: null`. If the send fails, use §5 step 5, keep the pause and say the page still shows, or may show, your view: **wait**. After the send, record by §5 step 6. If the address or the pause cannot be recorded or verified, leave `build` as `null` and say what could not be saved and that an earlier address may still show your view: **wait**. If it landed at another address than before, say that the earlier address may still show your view and must not be shared. Go to step 5.
5. **Instructions.** Packaging makes the version for the board; this is the page in progress.
   - Hosted page: give the address now in `coverage.md`, the one just checked or sent, as the one to share. They share it themselves from that page. Then say, by its `state`:
     - `paused` or `stopped`: the page stays as it is until they ask for updates.
     - `shared`: the people they shared it with see each new answer.
     - `on`: updates pause once it is shared.
   - Local file: give them `view/index.html` to send as a copy, which later updates do not change.
