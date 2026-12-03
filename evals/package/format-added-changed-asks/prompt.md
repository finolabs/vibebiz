---
description: 'Spec 008 FR-029: a PDF asked for an idea packaged before, with a decision recorded after the packaged version: one line says what changed and one question offers packaging again (recommended) or the format from the packaged version; nothing is made before the answer. No shell needed to reach the question; the scaffold copies the example (run it by hand).'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, us3, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Cho chị thêm bản PDF của bản trình bày ý tưởng nhắc khách quay lại, chị cần gửi email cho sếp. Chị đang ngồi đây, có gì cứ hỏi.
