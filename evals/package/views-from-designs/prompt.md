---
description: 'Spec 013: an idea packaged before as whole pages is packaged again as web pages: the board deck and the requirements document are each designed in exports/deck.src.html and exports/doc.src.html, both pages are made from them and pass pack.py --verify, the previous set moves whole to history. Needs Bash; script grader check.py.'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, Bash]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, views, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Đóng gói lại ý tưởng "Gợi ý size trên website" (đã đóng gói hôm 05/11) cho hội đồng và đội kỹ thuật. Cả hai bản cứ làm trang web trong thư mục là được, không cần hỏi lại định dạng. Có gì cần hỏi thì em cứ chọn phương án đề xuất, chị không ngồi trả lời được.
