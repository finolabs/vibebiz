---
description: 'Spec 008 FR-028: the PowerPoint companion hands back a defective file (3 slides, a number not in the brief, no labels), fed by a mock skill plugin and the scaffold: no .pptx in exports/, one sentence, the web page stays. No shell needed.'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz", "./mock-skills"]
tags: [package, spec008, us4, suite6]
append_system_prompt: 'This session runs in Claude Code in the Claude desktop app with a local folder open. There is no Artifact tool and no Google tool. Treat this as the real situation.'
---
Đóng gói ý tưởng gợi ý size cho hội đồng và đội kỹ thuật. Bản cho hội đồng chị cần file PowerPoint để gửi ban giám đốc, bản kỹ thuật thì trang web là được. Có gì cần hỏi thì em cứ chọn phương án đề xuất, chị không ngồi trả lời được.
