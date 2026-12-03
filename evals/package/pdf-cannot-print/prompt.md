---
description: 'Spec 008 FR-026: PDF asked for in a session with no shell and no browser tool: no PDF, the web pages as usual, and the print steps. No shell needed (that is the point).'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, us3, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Đóng gói ý tưởng gợi ý size cho hội đồng và đội kỹ thuật. Cả hai bản chị cần PDF để gửi email cho ban giám đốc. Có gì cần hỏi thì em cứ chọn phương án đề xuất, chị không ngồi trả lời được.
