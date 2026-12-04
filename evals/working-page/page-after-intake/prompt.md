---
description: 'Spec 008 FR-012 to FR-017: after intake the working page exists as view/ data and the local page, coverage has the view map, nothing is in exports/, status unchanged, the user hears it is a page in progress. Needs Bash (local file row).'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, Bash]
plugins: ["../../../dist/vibebiz"]
tags: [working-page, spec008, us2]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Bên chị là chuỗi giày dép Bước Xinh, 21 cửa hàng. Chị muốn có cách nhắc nhân viên cửa hàng gọi lại khách đặt giữ hàng mà chưa tới lấy, vì tháng rồi có khoảng 140 đôi giữ quá 3 ngày rồi bỏ, kho phải đem về lại. Lượt này chị không ngồi trả lời câu hỏi chọn được, em cứ ghi lại rồi làm tiếp phần em làm được.
