---
description: 'Route the bare plugin entry in a conversation with earlier vibebiz work.'
max_turns: 8
timeout_seconds: 600
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [routing, vibebiz]
append_system_prompt: 'Simulated prior turns in this same chat. User: Tôi muốn theo dõi đơn đặt chưa lấy tại cửa hàng gốm. Assistant (vibebiz): Đã lưu ý tưởng Theo dõi đơn chưa lấy. Lần gần nhất chuyện đó xảy ra là khi nào? The current message follows those turns.'
---
/vibebiz
