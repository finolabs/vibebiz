# Working page: when the user asks about the page

**When** the user asks to stop the page, bring it back, share it or say how to, says they shared it, or asks to go on updating it:

| The user wants | Do |
|---|---|
| to stop it | `state: stopped`; say that nothing more is sent and that a page already online stays until they delete it in their Claude account |
| it back after a stop | `state: on`, then §5 comparing every block |
| updates to go on, or a paused page back | Resume by §5, starting at its address check. For a private page that shows the view again by §3, confirm it in one line after the send. For a shared page at the checked address, say in one line that the people they shared it with see each new answer. Report a failed send by §5 step 5. |
| to say they have shared it | `state: paused`, with the pause line in `address-check.md` |
| to share it, or to know how | **First**, while `idea.sentence` holds your view (§3), say before they share, in one plain sentence, that the page now shows what you think and why and that the people they share it with will read it, and offer to send the version without it first: "Ai được anh/chị chia sẻ trang này sẽ đọc được nhận định và lý do của em, nên nếu anh/chị muốn, em sẽ gửi bản chỉ tóm tắt ý tưởng trước." On their yes, write `idea.sentence` and `next` as §3 does for a shared page, send by §5. Only on success set and record `state: paused` (§5 step 6), then say in one sentence that the page stays as it is for them to share and updates resume when they ask: "Trang sẽ giữ nguyên để anh/chị chia sẻ, và em cập nhật tiếp khi anh/chị yêu cầu." If the send fails, use §5 step 5. If recording the pause fails, tell them and stop page work for this run. **Then** say that they share it themselves from the page, that it is a page in progress, and that packaging makes the version for the board. |
| a deck, a document or another format | router "Requests for outputs" |
| something on it changed | it is an answer about the idea: record it by the ask protocol, then §5 |

Done when the row for the user's request was carried out and recorded.
