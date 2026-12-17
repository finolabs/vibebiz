---
description: 'Resume a saved draft still waiting for its opening question.'
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [workspace, continue]
---
/vibebiz:continue Làm tiếp ý tưởng Nhắc khách quay lại.
