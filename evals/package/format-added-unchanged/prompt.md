---
description: 'Spec 008 FR-029: a PDF asked for an idea packaged before and unchanged since: only the PDF is made from the current set, no new version, no history, no question about the idea. Needs Bash and a Chromium browser; the scaffold copies the example from the repository.'
max_turns: 40
timeout_seconds: 1800
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, Bash]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, us3, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no Google tool. Treat this as the real situation.'
---
Cho chị thêm bản PDF của bản trình bày ý tưởng nhắc khách quay lại, chị cần gửi email cho sếp. Nội dung giữ nguyên như lần đóng gói trước.
