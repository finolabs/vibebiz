# Working page: when the user asks about the page

**When** the user asks to stop the page, bring it back, share it or say how to, says they shared it, or asks to go on updating it:

| The user wants | Do |
|---|---|
| to stop it | `state: stopped`; say that nothing more is sent and that a page already online stays until they delete it in their Claude account |
| it back after a stop | `state: on`, then §5 comparing every block |
| updates to go on although it is shared | check the page (§5 step 3); when it passes and is shared, `state: shared`, then §5 comparing every block, at the same address; the people they shared it with see each new answer, and you say so in one line |
| to say they have shared it | `state: paused`, and the pause line of §5 step 3 |
| to share it, or to know how | **First**, while `idea.sentence` holds your view (§3), say before they share, in one plain sentence, that the page now shows what you think and why and that the people they share it with will read it, and offer to send the version without it first: "Trang này đang nêu nhận định và lý do của em, người anh/chị chia sẻ sẽ đọc được; nếu muốn, em gửi bản không có phần đó lên trang trước." On their yes, write `idea.sentence` and `next` as §3 does for a shared page, send by §5, and say that the next update shows your view again if they have not shared the page by then. **Then** say that they share it themselves from the page, that it is a page in progress, that updates pause once it is shared, and that packaging makes the version for the board |
| a deck, a document or another format | router "Requests for outputs" |
| something on it changed | it is an answer about the idea: record it by the ask protocol, then §5 |

Done when the row for the user's request was carried out and recorded.
