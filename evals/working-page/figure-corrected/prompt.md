---
description: 'Spec 008 FR-015: the user corrects one figure (card printing 6 to 8 million a month): it changes once in figures.json under the same id and every block that names it follows; no block types it. Needs Bash; script grader check.py.'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, Bash]
plugins: ["../../../dist/vibebiz"]
tags: [working-page, spec008, us2]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Tiếp tục ý tưởng "Nhắc khách quay lại". Chị nói nhầm: tiền in thẻ giấy là khoảng 8 triệu một tháng chứ không phải 6 triệu, chị vừa xem lại hóa đơn tháng 10. Em sửa lại giúp chị, còn lại giữ nguyên.
