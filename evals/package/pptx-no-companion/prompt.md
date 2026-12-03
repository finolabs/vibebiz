---
description: 'Spec 008 FR-027: PowerPoint asked for on Claude Code, which has no PowerPoint companion: no .pptx, no setup question or record, one sentence that names the PDF (or Google). No shell needed.'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, us4, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Đóng gói ý tưởng gợi ý size cho hội đồng và đội kỹ thuật. Bản cho hội đồng chị cần file PowerPoint để gửi ban giám đốc, bản kỹ thuật thì trang web là được. Có gì cần hỏi thì em cứ chọn phương án đề xuất, chị không ngồi trả lời được.
