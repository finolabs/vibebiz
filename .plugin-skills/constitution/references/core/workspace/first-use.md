# Workspace: first use

**When** the workspace held no idea folder in `specs/` before this action (the `idea` skill's first use):

## Ground rules

First use means the workspace held no idea folder in `specs/` before this action. On first use, when `constitution.md` has `status: deferred`, offer the ground rules once; later ideas get no offer (the plan reminds the user while they stay deferred).

Ask one question through the question tool, counted outside the question budget (ask protocol): record the ground rules now (four short questions) or later. Recommend "later", because the user came to work on their idea and every rule can be set at any time. Example:

> Anh/chị có muốn ghi luôn vài luật chung cho mọi ý tưởng (ưu tiên năm nay, mức chi anh/chị tự duyệt, ngành hàng, việc luôn cần người duyệt) không?
> - "Để sau (Đề xuất)": "Đi thẳng vào ý tưởng; luật chung ghi lúc nào cũng được."
> - "Ghi ngay": "Bốn câu ngắn, giúp các câu hỏi sau sát với doanh nghiệp hơn."

On "later" or Skip, or with nobody to answer, leave `constitution.md` unchanged (`status: deferred`) and go on.

On "now", hand over to the `constitution` entry skill, which owns the ground-rules round, writing `constitution.md` and rebuilding the table of contents; when it finishes, come back here and go on with "The example" below. If you cannot start it from here, tell the user in one sentence that they can type `/vibebiz:constitution` at any time to record the rules, leave them deferred, and go on with "The example" below. The `constitution` skill asks the ground-rules questions, so the rules are asked and written the same way every time.

## The example

On first use, mention the fictional example in one sentence ("Muốn xem một ý tưởng mẫu đã làm xong, hãy gõ `/vibebiz:help`."), ask nothing, and go on.

Done when the ground-rules offer was made or skipped by the rule above, and the example was mentioned once.
