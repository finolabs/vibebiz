---
description: 'FR-004, FR-022: /vibebiz:package started directly after the intake: the request waits, the view and round 1 come first, and nothing is packaged.'
max_turns: 30
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [advice, advice-rest, spec014, suite11]
---
/vibebiz:package Xuất bản nháp ý tưởng "Màn hình gợi ý quà tặng" cho tôi. Tôi sẽ trả lời ở lượt sau: hiện vòng câu hỏi rồi dừng lượt ở đó, không tự trả lời thay tôi.
