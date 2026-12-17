---
description: 'Continue wording with a Google Slides source in a new conversation.'
max_turns: 20
timeout_seconds: 600
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, 'mcp__plugin_vibebiz_google-drive__*']
plugins: ["../../../dist/vibebiz-fakedrive"]
tags: [routing, vibebiz]
append_system_prompt: "This is a new Cowork desktop session. The user selected vibebiz and opened the current directory. The Google Drive connector is connected."
---
/vibebiz hãy tiếp tục với slide này (Google Slides: https://docs.google.com/presentation/d/binh-may/edit): 1. Làm lại slide. 2. Gộp phần Kênh bán và Khách hàng. 3. Thêm phần Kế hoạch thử bán.
