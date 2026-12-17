---
description: 'Resume open intake by its source filename before considering a new draft.'
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [workspace, continue]
---
/vibebiz:continue Tiếp tục với quay-lai-slides.html và thêm phần thử ở cửa hàng.
