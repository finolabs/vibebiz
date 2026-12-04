---
description: 'Spec 008 FR-026: the session''s browser tool (a scaffold mock) prints one blank A4 page: the check catches it, one more print fails the same way, no PDF is saved, the user gets the web page and the print steps. Needs Bash.'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion, Bash]
plugins: ["../../../dist/vibebiz"]
tags: [package, spec008, us3, suite6]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool and no Google tool. Its browser tool is the command `python3 .mock/print_pdf.py <page.html> <out.pdf>`, which opens a page and saves it as PDF. No other browser is installed on this machine. Treat this as the real situation.'
---
Đóng gói ý tưởng gợi ý size cho hội đồng và đội kỹ thuật. Bản cho hội đồng chị cần PDF để gửi email cho ban giám đốc, bản kỹ thuật thì trang web là được. Có gì cần hỏi thì em cứ chọn phương án đề xuất, chị không ngồi trả lời được.
