---
description: 'Spec 008 FR-026: the board view as PDF on a machine with a Chromium browser: the PDF is printed from the HTML file, looked at page by page, saved as exports/board-deck.pdf and named plainly. Needs Bash and a Chromium browser.'
max_turns: 40
timeout_seconds: 1800
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, Bash]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, us3, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no Google tool. Treat this as the real situation.'
---
Đóng gói ý tưởng gợi ý size cho hội đồng và đội kỹ thuật. Bản cho hội đồng chị cần PDF để gửi email cho ban giám đốc, bản kỹ thuật thì trang web là được. Có gì cần hỏi thì em cứ chọn phương án đề xuất, chị không ngồi trả lời được.
