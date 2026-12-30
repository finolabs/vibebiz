# Working page: when the address check does not simply pass

**When** the check of `references/core/working-page.md` §5 step 3 fails, the host does not report who owns or can see the page, or the user has shared it:

- It fails for another reason than the next line: make a new private page, record its address with `state: on` and say so in one line. When the user is stopping the page, only write the address as `null`.
- The host does not report who owns it or who can see it: send nothing to it, a page this session made included. Where this session did not make it, make a new private page as above. Where it did, set `build: null`, say once that the page stays as it is because the app does not say who can open it, and give the recap (§6) from then on.
- It passes and the user has shared it: on an explicit request to update (§7), set `state: shared`. When `state` is `shared`, go on at the same address once `idea.sentence` follows §3 for a shared page.
- It passes, the user has shared it, and `state` is anything else: keep the address, set `state: paused`, and `build: null` in `page.json` since this round's files were not sent; send nothing, and say once: "Anh/chị đã chia sẻ trang ý tưởng nên em tạm dừng cập nhật, để người xem không thấy câu trả lời mới. Muốn cập nhật tiếp thì anh/chị bảo em."
